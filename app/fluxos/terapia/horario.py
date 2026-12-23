"""Horário (terapia, etapa 11): a busca pela ordem da escolha, as rodadas, a marcação no
Hamilton e o aviso ao terapeuta."""

import logging
from datetime import date, time, timedelta

import holidays

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.whatsapp.api import (COORDENADORA_NO_SIMULADOR, TERAPEUTA_NO_SIMULADOR,
                                           ErroWhatsApp, simulado)
from app.fluxos.terapia import avisos, estado, faixas, variante
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado",
        "domingo"]
PERIODOS = {"manha": (0, 12), "tarde": (12, 18), "noite": (18, 24)}
RODADAS = 3
# Por que o horário que a pessoa escolheu não foi reservado (`ocupado`).
OCUPADO = "acabou de ser ocupado"
NAO_VALE = "é de uma lista anterior, que não vale mais,"
LISTA_ENVIADA = {"instrucao": "a lista com os botões já foi enviada: não repita os horários nem "
                              "diga mais nada"}
NADA_ALEM_DA_LISTA = {"instrucao": (
    "a lista que acabou de sair vale, e não há outro horário além dela. Se a pessoa pediu também "
    "dias que não estão na lista, diga em meia frase que neles não achou; se não, não diga nada")}
FERIADOS = holidays.country_holidays("BR")  # só os nacionais, sem os pontos facultativos


def curto(dia: int) -> str:
    return DIAS[dia].split("-")[0].capitalize()


def hora(texto: str) -> str:
    h, m = texto.split(":")[:2]
    return f"{int(h)}h" + ("" if m == "00" else m)


def primeira_data(dia: int, inicio: date | None) -> date:
    """A próxima data no dia da semana, a partir de amanhã ou da data de começo; feriado
    nacional passa para a semana seguinte."""
    base = max(nucleo.agora().date() + timedelta(days=1), inicio or date.min)
    data = base + timedelta(days=(dia - base.weekday()) % 7)
    while data in FERIADOS:
        data += timedelta(days=7)
    return data


def quando_por_extenso(d: date) -> str:
    """"nesta quarta, dia 16" nesta semana; "na quarta, dia 23" depois."""
    masculino = d.weekday() >= 5
    perto = (d - nucleo.agora().date()).days < 7
    artigo = ("neste" if masculino else "nesta") if perto else ("no" if masculino else "na")
    return f"{artigo} {DIAS[d.weekday()].split('-')[0]}, dia {d.day}"


def _condicao(t: dict, tipo: str) -> dict | None:
    return (t.get("condicoes") or {}).get(tipo)


def _cumpre(perfil, t: dict) -> bool:
    """Restrições fortes, clínica e faixa."""
    genero = _condicao(t, "genero")
    if genero and genero.get("obrigatorio") and perfil.homem_mulher != genero["valor"]:
        return False
    if t.get("clinica") == "allos" and not perfil.atende_clinica_allos:
        return False
    if t.get("faixa") in estado.FAIXAS and not faixas.da_faixa(perfil, t["faixa"]):
        return False
    return perfil.terapeuta_id not in t.get("excluir_terapeutas", [])


def _ordem(perfil, t: dict) -> tuple:
    """Clínica (na clínica-escola, quem não atende na Clínica Allos primeiro), preferências,
    disponibilidade (Prioridade antes, Poucos horários por último)."""
    preferencias = 0
    for tipo, campo in (("genero", "homem_mulher"), ("abordagem", "abordagem")):
        c = _condicao(t, tipo)
        if c and not c.get("obrigatorio") and str(c["valor"]).lower() in \
                str(getattr(perfil, campo)).lower():
            preferencias -= 1
    clinica = perfil.atende_clinica_allos if t.get("clinica") != "allos" else False
    return (clinica, preferencias, not perfil.prioridade, perfil.poucos_horarios,
            perfil.casos_atuais)


def _minutos(texto: str | None, campo: str) -> int | None:
    """"HH:MM" em minutos do dia; fora do formato, o filtro é ignorado."""
    if not texto:
        return None
    try:
        h = time.fromisoformat(texto)
    except ValueError:
        log.warning("registrar_disponibilidade: %s fora do formato, filtro ignorado", campo)
        return None
    return h.hour * 60 + h.minute


def _no_pedido(h, dias: list[int], periodos: list[str], depois_das: int | None,
               termina_ate: int | None) -> bool:
    """`termina_ate` em minutos do dia; a sessão dura uma hora (a das 23h termina às 24h)."""
    inicio = _minutos(h.hora_inicio, "hora_inicio")
    return (not dias or h.dia_semana in dias) and \
        (not periodos or any(a * 60 <= inicio < b * 60
                             for a, b in (PERIODOS[p] for p in periodos))) \
        and (depois_das is None or inicio >= depois_das) \
        and (termina_ate is None or inicio + 60 <= termina_ate)


async def _perfis(conversa) -> dict:
    """Quem pode atender esta pessoa, pelo id."""
    t = estado.de(conversa)
    teste = nucleo.valor("terapeuta_teste")
    return {p.terapeuta_id: p for p in await hamilton.perfis_terapeutas()
            if p.aceita_paciente_novo and _cumpre(p, t)
            and (p.terapeuta_id == teste) == nucleo.numero_de_teste(conversa.telefone)}


async def buscar(conversa, dias: list[int], periodos: list[str], depois_das: str | None,
                 termina_ate: str | None) -> list[dict]:
    t = estado.de(conversa)
    perfis = await _perfis(conversa)
    depois_das = _minutos(depois_das, "depois_das")
    termina_ate = _minutos(termina_ate, "termina_ate")
    if termina_ate == 0:
        termina_ate = 24 * 60
    vistos = {(o["dia"], o["hora"]) for o in t.get("oferecidos", [])}
    candidatos = []
    for ht in await hamilton.horarios_livres():
        perfil = perfis.get(ht.terapeuta_id)
        for h in (ht.horarios if perfil else []):
            if _no_pedido(h, dias, periodos, depois_das, termina_ate) and (h.dia_semana, h.hora_inicio) not in vistos:
                candidatos.append((_ordem(perfil, t), h, perfil))
    candidatos.sort(key=lambda c: c[0])
    opcoes = []
    for _, h, perfil in candidatos:
        if (h.dia_semana, h.hora_inicio) in {(o["dia"], o["hora"]) for o in opcoes}:
            continue
        opcoes.append(opcao(perfil, h.dia_semana, h.hora_inicio, t))
        if len(opcoes) == 3:
            break
    return opcoes


def opcao(perfil, dia: int, hora_inicio: str, t: dict) -> dict:
    return {"dia": dia, "hora": hora_inicio, "terapeuta": perfil.terapeuta_id,
            "nome": perfil.primeiro_nome, "genero": perfil.homem_mulher,
            "data": primeira_data(dia, estado.comeca_a_partir_de(t)).isoformat()}


def botao(o: dict) -> str:
    return f"{curto(o['dia'])}, {hora(o['hora'])}"


def e_horario(rotulo: str) -> bool:
    """O botão é de uma lista de horários, a de agora ou uma anterior."""
    return rotulo.partition(",")[0] in map(curto, range(7))


def linha(o: dict) -> str:
    return f"{botao(o)}, a partir de {date.fromisoformat(o['data']).strftime('%d/%m')}"


async def perguntar_disponibilidade(conversa) -> None:
    t = estado.de(conversa)
    t["passo"] = "horario.disponibilidade"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "horario")
    await enviar_texto_fixo(conversa, "horario.disponibilidade" if estado.para_si(t)
                            else "horario.disponibilidade_outra_pessoa")


async def oferecer(conversa) -> None:
    """Pago e com os dados completos: a lista, se a pessoa já disse os dias; sem os dias, ou sem
    horário livre neles, a pergunta."""
    t = estado.de(conversa)
    if t.get("busca"):
        t["oferecidos"] = [o for o in t.get("oferecidos", []) if o not in t.get("opcoes", [])]
        try:
            opcoes = await buscar(conversa, **t["busca"])
        except hamilton.ErroHamilton as erro:  # a confirmação do pagamento não pode se perder
            log.warning("conversa %s: horários não buscados (%s)", conversa.id, erro.status)
            opcoes = []
        if opcoes:
            await nucleo.mudar_etapa(conversa, "horario")
            await mandar_lista(conversa, opcoes)
            return
    await perguntar_disponibilidade(conversa)


async def mandar_lista(conversa, opcoes: list[dict]) -> None:
    t = estado.de(conversa)
    t["opcoes"], t["passo"] = opcoes, "horario.lista"
    t["lista_de"] = [str(conversa.ultima_mensagem_pessoa), t.get("busca"), _alem_dos_dias(t)]
    t.setdefault("oferecidos", []).extend(opcoes)
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "horario.lista", {"linhas": [linha(o) for o in opcoes]},
                            opcoes=[botao(o) for o in opcoes])


def derrubar_lista(conversa) -> bool:
    """A lista que não cumpre o gênero obrigatório ou a data de começo ditos depois dela: os
    horários deixam de valer e podem ser oferecidos de novo."""
    t = estado.de(conversa)
    opcoes = t.get("opcoes", [])
    genero, inicio = _condicao(t, "genero") or {}, estado.comeca_a_partir_de(t) or date.min
    if t.get("horario") and not t.get("troca") or not any(
            genero.get("obrigatorio") and o["genero"] != genero["valor"]
            or date.fromisoformat(o["data"]) < inicio for o in opcoes):
        return False
    t["oferecidos"] = [o for o in t.get("oferecidos", []) if o not in opcoes]
    del t["opcoes"]
    estado.salvar(conversa)
    return True


async def reenviar_lista(conversa) -> None:
    """Depois de `horario.lembrete_lista`: a mesma lista, sem o horário que foi ocupado."""
    t = estado.de(conversa)
    livres = {(h.dia_semana, h.hora_inicio, ht.terapeuta_id)
              for ht in await hamilton.horarios_livres() for h in ht.horarios}
    opcoes = [o for o in t.get("opcoes", []) if (o["dia"], o["hora"], o["terapeuta"]) in livres]
    t["oferecidos"] = [o for o in t.get("oferecidos", []) if o not in t.get("opcoes", [])]
    if opcoes:
        await mandar_lista(conversa, opcoes)


def _alem_dos_dias(t: dict) -> list:
    """O que ela já pediu, fora os dias: se muda, a lista enviada não vale mais."""
    return [dict(t.get("condicoes") or {}), t.get("comeca_a_partir_de")]


def anotar_disponibilidade(conversa, args: dict) -> None:
    t = estado.de(conversa)
    t["disponibilidade"] = args["texto"]
    t["busca"] = {"dias": args.get("dias") or [], "periodos": args.get("periodos") or [],
                  "depois_das": args.get("depois_das"), "termina_ate": args.get("termina_ate")}
    estado.salvar(conversa)


async def procurar(conversa) -> dict:
    """Cada chamada é uma rodada; com 3 sem nada que sirva, a coordenadora. Se já saiu uma lista que
    vale, em resposta a esta mesma mensagem (ao completar os dados), a repetida não conta."""
    t = estado.de(conversa)
    mensagem, busca, pedido = t.get("lista_de") or (None, None, None)
    ja_saiu = mensagem == str(conversa.ultima_mensagem_pessoa) and pedido == _alem_dos_dias(t)
    if ja_saiu and busca == t["busca"]:
        return LISTA_ENVIADA
    t["buscas"] = t.get("buscas", 0) + 1
    estado.salvar(conversa)
    if t["buscas"] > RODADAS:
        return await chamar_coordenadora(conversa)
    opcoes = await buscar(conversa, **t["busca"])
    if not opcoes and ja_saiu:
        return NADA_ALEM_DA_LISTA
    if not opcoes:
        if t["buscas"] >= RODADAS:
            return await chamar_coordenadora(conversa)
        return {"horarios": 0, "instrucao": "Não há horário livre nesses dias e períodos: diga "
                "isso em uma frase e pergunte outros dias ou períodos."}
    await mandar_lista(conversa, opcoes)
    return {"horarios": len(opcoes), **LISTA_ENVIADA}


async def chamar_coordenadora(conversa) -> dict:
    await enviar_texto_fixo(conversa, "horario.coordenadora")
    await nucleo.chamar_coordenadora(conversa, "horario.coordenadora")
    return {"coordenadora": True}


# ---------------------------------------------------------------- marcação

def pronomes(genero: str) -> dict:
    f = genero == "F"
    return {"ela": "ela" if f else "ele", "dela": "dela" if f else "dele"}


def responsavel(conversa) -> str | None:
    """O responsável pelo menor (de antes da decisão 40, quem escreve)."""
    return (estado.de(conversa).get("dados") or {}).get("responsavel_nome") or conversa.nome \
        or conversa.nome_perfil


async def cadastrar(conversa) -> int:
    """A ficha no Hamilton depois do pagamento (repetir é seguro)."""
    t = estado.de(conversa)
    d = t["dados"]
    if estado.para_si(t) or t.get("quem_chama") == "paciente":
        telefone = d.get("whatsapp_paciente") or conversa.telefone
        extra = {} if estado.para_si(t) else {"contato_apoio": conversa.telefone}
    else:
        telefone, extra = conversa.telefone, {}
    if estado.menor(t):
        extra = {"responsavel_nome": responsavel(conversa),
                 "responsavel_telefone": None if estado.para_si(t) else conversa.telefone}
    t["paciente_id"] = await hamilton.cadastrar_paciente(
        t["pagamento"]["mensalidade"], d["nome_completo"], telefone,
        paciente=t.get("paciente_id"), **extra)
    estado.salvar(conversa)
    return t["paciente_id"]


async def escolher(conversa, rotulo: str) -> dict:
    t = estado.de(conversa)
    o = next((o for o in t.get("opcoes", []) if botao(o) == rotulo), None) \
        or await _de_lista_anterior(conversa, rotulo)
    if o is None:
        _anotar(conversa, rotulo, NAO_VALE)
        return {"erro": "esse horário não está na lista"}
    resultado = await marcar(conversa, o)
    if resultado.get("ocupado"):
        anotar_ocupado(conversa, o)
    return resultado


async def _de_lista_anterior(conversa, rotulo: str) -> dict | None:
    """A pessoa ainda vê os botões das listas anteriores. O horário vale, com a data de agora, se
    quem atende continua servindo ao que ela disse depois."""
    t = estado.de(conversa)
    o = next((o for o in reversed(t.get("oferecidos", [])) if botao(o) == rotulo), None)
    perfil = (await _perfis(conversa)).get(o["terapeuta"]) if o else None
    return opcao(perfil, o["dia"], o["hora"], t) if perfil else None


def anotar_ocupado(conversa, o: dict) -> None:
    o["ocupado"] = True
    _anotar(conversa, botao(o), OCUPADO, bool(o.get("presencial")))


def _anotar(conversa, rotulo: str, motivo: str, presencial: bool = False) -> None:
    estado.de(conversa)["ocupado"] = {"horario": rotulo, "motivo": motivo, "presencial": presencial,
                                      "resposta_a": str(conversa.ultima_mensagem_pessoa)}
    estado.salvar(conversa)


def ocupado(conversa) -> str | None:
    """O horário que a pessoa acabou de escolher e não deu para reservar: o que o modelo precisa
    dizer nesta vez. Com a próxima mensagem dela, a nota não vale mais."""
    t = estado.de(conversa)
    nota = t.get("ocupado")
    if not nota or nota["resposta_a"] != str(conversa.ultima_mensagem_pessoa):
        return None
    aviso = f"O horário que ela escolheu ({nota['horario']}) {nota.get('motivo', OCUPADO)} e NÃO " \
        "foi reservado: diga isso em uma frase e "
    if nota["presencial"]:
        return aviso + "pergunte em que outros dias e horários daria para ir até a sede"
    livres = ", ".join(botao(o) for o in t.get("opcoes", []) if not o.get("ocupado"))
    return aviso + (f"peça para escolher outro da lista ({livres}) ou dizer outros dias" if livres
                    else "pergunte outros dias e períodos")


async def marcar(conversa, o: dict) -> dict:
    """O horário da lista ou o que a coordenadora achou na sede."""
    t = estado.de(conversa)
    v = variante.de(conversa)
    pode = v.pode_marcar(conversa)
    pago = (t.get("pagamento") or {}).get("confirmado") if pode is None else pode
    pago = pago and not t.get("troca")
    if not pago and not t.get("comprovante_em_conferencia") and not t.get("troca"):
        return {"erro": "o pagamento ainda não foi confirmado"}
    if (resultado := await v.marcar(conversa, o)) is not None:
        return resultado
    primeira = date.fromisoformat(o["data"])
    try:
        if not t.get("troca"):
            await cadastrar(conversa)
        if not t.get("troca") or not nucleo.numero_de_teste(conversa.telefone):
            primeira = (await hamilton.marcar(t["paciente_id"], o["terapeuta"], o["dia"], o["hora"],
                                              primeira)).dat_primeira_sessao
    except hamilton.Conflito:
        return {"erro": "esse horário acabou de ser ocupado", "ocupado": True}
    t["horario"] = {**o, "data": primeira.isoformat()}
    t["passo"] = None
    t.pop("troca", None)
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    await nucleo.mudar_etapa(conversa, "marcado", {"terapeuta": o["terapeuta"]})
    await avisar_reservado(conversa, o, primeira)
    await avisar_terapeuta(conversa, o, primeira, bool(pago))
    await agendar_confirmacao(conversa, o, primeira)
    return {"marcado": True}


def marcadores(o: dict) -> dict:
    return {"a Ana": f"{'a' if o['genero'] == 'F' else 'o'} {o['nome']}",
            "quarta-feira": DIAS[o["dia"]], "15h": hora(o["hora"])}


def hora_e_lugar(o: dict) -> str:
    return hora(o["hora"]) + (", presencial, na sede" if o.get("presencial") else "")


async def avisar_reservado(conversa, o: dict, primeira: date) -> None:
    t = estado.de(conversa)
    marc = {**marcadores(o), "15h": hora_e_lugar(o),
            "nesta quarta, dia 16": quando_por_extenso(primeira), **pronomes(o["genero"])}
    if not estado.para_si(t) and not estado.menor(t) and t.get("quem_chama") == "paciente":
        duas = o["genero"] == "F" and (t.get("dados") or {}).get("genero") == "F"
        marc["os dois"] = "as duas" if duas else "os dois"
        await estado.falar_ou_chamar(conversa, "horario.reservado_outro_adulto", marc)
    else:
        await estado.falar_ou_chamar(conversa, "horario.reservado", marc)


async def contatos_do_terapeuta(conversa, terapeuta_id: int):
    """Na conversa do simulador, ou com a terapeuta de teste, os dela (e os de quem a supervisiona)
    são o número dela no simulador, e os da coordenação, o da coordenadora: um teste nunca chega a
    um WhatsApp de verdade."""
    contatos = next((c for c in await hamilton.contatos_equipe()
                     if c.terapeuta_id == terapeuta_id), None)
    if contatos and (simulado(conversa.telefone)
                     or terapeuta_id == nucleo.valor("terapeuta_teste")):
        for pessoa in filter(None, (contatos.terapeuta, contatos.supervisor)):
            pessoa.whatsapp = f"+{TERAPEUTA_NO_SIMULADOR}"
        for pessoa in contatos.coordenacao:
            pessoa.whatsapp = f"+{COORDENADORA_NO_SIMULADOR}"
    return contatos


def quem_chamar(conversa) -> tuple[str, str]:
    """Quem o terapeuta chama, e em que número. O menor que escreve por si é chamado ele mesmo."""
    t = estado.de(conversa)
    d = t.get("dados") or {}
    nome = conversa.nome or conversa.nome_perfil
    if estado.para_si(t) or not estado.menor(t) and t.get("quem_chama") == "paciente":
        paciente = d.get("nome_completo") or nome or "Paciente"
        return paciente.split(" ")[0], d.get("whatsapp_paciente") or conversa.telefone
    if estado.menor(t):
        return f"{conversa.nome or responsavel(conversa)}, responsável por {estado.paciente(t)}", \
            conversa.telefone
    return f"{nome}, que fez a marcação" if nome else "quem fez a marcação", conversa.telefone


async def mandar_ao_terapeuta(whatsapp: str, nome: str, variaveis: list[str]) -> bool:
    """O texto pelo modelo da Meta. False: ela recusou, o que não desfaz a marcação."""
    try:
        await nucleo.enviar_modelo_meta(whatsapp, nucleo.texto(nome).modelo_meta, variaveis)
    except ErroWhatsApp as erro:
        log.warning("%s não saiu para o terapeuta (código %s)", nome, erro.codigo)
        return False
    return True


async def avisar_terapeuta(conversa, o: dict, primeira: date, pago: bool) -> None:
    """`equipe.paciente_novo` pelo modelo da Meta, a pendência de 24 horas e o aviso que lê o
    toque do terapeuta."""
    t = estado.de(conversa)
    contatos = await contatos_do_terapeuta(conversa, o["terapeuta"])
    if contatos is None or not contatos.terapeuta.whatsapp:
        await nucleo.chamar_coordenadora(conversa, "outro", "o terapeuta do horário escolhido "
                                         "não tem WhatsApp válido no Hamilton")
        return
    whatsapp = contatos.terapeuta.whatsapp
    nome_paciente = (t.get("dados") or {}).get("nome_completo") or conversa.nome \
        or conversa.nome_perfil or "Paciente"
    nome_texto = "equipe.paciente_novo" if pago else "equipe.paciente_novo_sem_pagamento"
    variaveis = [contatos.terapeuta.nome.split(" ")[0], nome_paciente, DIAS[o["dia"]],
                 hora_e_lugar(o), quando_por_extenso(primeira), *quem_chamar(conversa)]
    if not await mandar_ao_terapeuta(whatsapp, nome_texto, variaveis):
        await nucleo.chamar_coordenadora(conversa, "paciente_novo_sem_resposta", marcadores={
            "terapeuta": marcadores(o)["a Ana"], "paciente_id": t["paciente_id"],
            "terapeuta_id": o["terapeuta"]})
        return
    if estado.menor(t):
        await mandar_ao_terapeuta(whatsapp, "equipe.menor_de_idade", [
            nome_paciente, str(estado.idade_paciente(t)), responsavel(conversa)])
    chave = f"paciente_novo:{t['paciente_id']}:{o['terapeuta']}"
    await nucleo.abrir_pendencia(conversa, chave, "terapeuta",
                                 nucleo.agora() + timedelta(hours=nucleo.valor("paciente_novo_horas")),
                                 {"tipo": "paciente_novo", "terapeuta": o["terapeuta"],
                                  "paciente": t["paciente_id"],
                                  "descricao": "avisar se vai chamar o paciente novo"})
    await avisos.guardar(tipo="paciente_novo", telefone=avisos.digitos(whatsapp),
                         papel="terapeuta", conversa_id=conversa.id, chave=chave,
                         dados={"terapeuta": o["terapeuta"], "paciente": t["paciente_id"],
                                "paciente_nome": nome_paciente.split(" ")[0],
                                "variaveis": variaveis})
    if nucleo.numero_de_teste(conversa.telefone):  # a troca de teste volta à mesma terapeuta
        await nucleo.cancelar_agendamentos(conversa, "paciente_novo_sem_resposta")
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(
        hours=nucleo.valor("paciente_novo_horas")), "paciente_novo_sem_resposta", {"chave": chave})


async def agendar_confirmacao(conversa, o: dict, primeira: date) -> None:
    """A confirmação da primeira sessão sai 2 horas depois do horário dela."""
    inicio = nucleo.no_dia(primeira, time.fromisoformat(o["hora"]))
    await nucleo.cancelar_agendamentos(conversa, "confirmar_sessao")
    await nucleo.agendar(conversa, inicio + timedelta(
        hours=nucleo.valor("confirmacao_depois_da_sessao_horas")), "confirmar_sessao",
        {"nivel": "terapeuta", "quando": inicio.isoformat()})
