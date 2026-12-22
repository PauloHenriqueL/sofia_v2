"""Horário (terapia, etapa 11): a busca pela ordem da escolha, as rodadas, o horário reservado até
o pagamento (decisão 39), a marcação no Hamilton e os avisos ao terapeuta."""

import logging
from datetime import date, datetime, time, timedelta

from sqlalchemy import delete, select
from sqlalchemy.dialects.postgresql import insert

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.whatsapp.api import TERAPEUTA_NO_SIMULADOR, ErroWhatsApp
from app.db import sessao
from app.fluxos.terapia import avisos, estado, faixas, variante
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.fluxos.terapia.modelos import HorarioGuardado
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado",
        "domingo"]
PERIODOS = {"manha": (0, 12), "tarde": (12, 18), "noite": (18, 24)}
RODADAS = 3


def curto(dia: int) -> str:
    return DIAS[dia].split("-")[0].capitalize()


def hora(texto: str) -> str:
    h, m = texto.split(":")[:2]
    return f"{int(h)}h" + ("" if m == "00" else m)


def primeira_data(dia: int, inicio: date | None) -> date:
    """A próxima data no dia da semana, a partir de amanhã ou da data de começo."""
    base = max(nucleo.agora().date() + timedelta(days=1), inicio or date.min)
    return base + timedelta(days=(dia - base.weekday()) % 7)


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


async def buscar(conversa, dias: list[int], periodos: list[str], depois_das: str | None,
                 termina_ate: str | None) -> list[dict]:
    t = estado.de(conversa)
    teste = nucleo.valor("terapeuta_teste")
    perfis = {p.terapeuta_id: p for p in await hamilton.perfis_terapeutas()
              if p.aceita_paciente_novo and _cumpre(p, t)
              and (p.terapeuta_id == teste) == nucleo.numero_de_teste(conversa.telefone)}
    depois_das = _minutos(depois_das, "depois_das")
    termina_ate = _minutos(termina_ate, "termina_ate")
    if termina_ate == 0:
        termina_ate = 24 * 60
    vistos = {(o["dia"], o["hora"]) for o in t.get("oferecidos", [])}
    de_outros = await guardados_de_outros(conversa)
    candidatos = []
    for ht in await hamilton.horarios_livres():
        perfil = perfis.get(ht.terapeuta_id)
        for h in (ht.horarios if perfil else []):
            if _no_pedido(h, dias, periodos, depois_das, termina_ate) \
                    and (h.dia_semana, h.hora_inicio) not in vistos \
                    and (ht.terapeuta_id, h.dia_semana, h.hora_inicio) not in de_outros:
                candidatos.append((_ordem(perfil, t), h, perfil))
    candidatos.sort(key=lambda c: c[0])
    nomes = {c.terapeuta_id: c.terapeuta.nome for c in await hamilton.contatos_equipe()}
    opcoes = []
    for _, h, perfil in candidatos:
        if (h.dia_semana, h.hora_inicio) in {(o["dia"], o["hora"]) for o in opcoes}:
            continue
        opcoes.append(opcao(perfil, h.dia_semana, h.hora_inicio, t) | {
            "nome_e_sobrenome": nome_e_sobrenome(
                nomes.get(perfil.terapeuta_id) or perfil.primeiro_nome)})
        if len(opcoes) == 3:
            break
    return opcoes


def opcao(perfil, dia: int, hora_inicio: str, t: dict) -> dict:
    return {"dia": dia, "hora": hora_inicio, "terapeuta": perfil.terapeuta_id,
            "nome": perfil.primeiro_nome, "genero": perfil.homem_mulher,
            "data": primeira_data(dia, estado.comeca_a_partir_de(t)).isoformat()}


def botao(o: dict) -> str:
    return f"{curto(o['dia'])}, {hora(o['hora'])}"


def nome_e_sobrenome(nome: str) -> str:
    """O nome e o primeiro sobrenome ("Ana Souza", "Ana de Souza")."""
    partes = nome.split()
    fim = 3 if len(partes) > 2 and partes[1].lower() in ("de", "da", "do", "das", "dos") else 2
    return " ".join(partes[:fim])


def linha(o: dict) -> str:
    # Uma lista de antes da decisão 39 não guardou o nome com o sobrenome.
    return f"{botao(o)}, com {o.get('nome_e_sobrenome') or o['nome']}, a partir de " \
           f"{date.fromisoformat(o['data']).strftime('%d/%m')}"


async def perguntar_disponibilidade(conversa) -> None:
    """Na troca de terapeuta, `horario.disponibilidade`; na venda, `horario.dias`."""
    nome = "horario.disponibilidade" if estado.de(conversa).get("troca") else "horario.dias"
    await perguntar_dias(conversa, nome if estado.para_si(estado.de(conversa))
                         else f"{nome}_outra_pessoa")


async def perguntar_dias(conversa, nome: str, marcadores: dict | None = None) -> None:
    estado.de(conversa)["passo"] = "horario.disponibilidade"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "horario")
    await enviar_texto_fixo(conversa, nome, marcadores)


async def mandar_lista(conversa, opcoes: list[dict]) -> None:
    t = estado.de(conversa)
    t["opcoes"], t["passo"] = opcoes, "horario.lista"
    t.setdefault("oferecidos", []).extend(opcoes)
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "horario.lista", {"linhas": [linha(o) for o in opcoes]},
                            opcoes=[botao(o) for o in opcoes])


async def reenviar_lista(conversa) -> None:
    """Depois de `horario.lembrete_lista`: a mesma lista, sem o horário que foi ocupado."""
    t = estado.de(conversa)
    vagos = await livres(conversa)
    opcoes = [o for o in t.get("opcoes", []) if vaga(o) in vagos]
    t["oferecidos"] = [o for o in t.get("oferecidos", []) if o not in t.get("opcoes", [])]
    if opcoes:
        await mandar_lista(conversa, opcoes)


async def registrar_disponibilidade(conversa, dias: list[int], periodos: list[str], texto: str,
                                    depois_das: str | None, termina_ate: str | None) -> dict:
    """Cada chamada é uma rodada; com 3 sem nada que sirva, a coordenadora."""
    t = estado.de(conversa)
    t["disponibilidade"] = texto
    t["buscas"] = t.get("buscas", 0) + 1
    estado.salvar(conversa)
    if t["buscas"] > RODADAS:
        return await chamar_coordenadora(conversa)
    opcoes = await buscar(conversa, dias, periodos, depois_das, termina_ate)
    if not opcoes:
        if t["buscas"] >= RODADAS:
            return await chamar_coordenadora(conversa)
        return {"horarios": 0, "instrucao": "Não há horário livre nesses dias e períodos: diga "
                "isso em uma frase e pergunte outros dias ou períodos."}
    await mandar_lista(conversa, opcoes)
    return {"horarios": len(opcoes), "instrucao": "a lista com os botões já foi enviada: não "
            "repita os horários nem diga mais nada"}


async def chamar_coordenadora(conversa) -> dict:
    await enviar_texto_fixo(conversa, "horario.coordenadora")
    await nucleo.chamar_coordenadora(conversa, "horario.coordenadora")
    return {"coordenadora": True}


# ---------------------------------------------------------------- reservado até o pagamento

def vaga(o: dict) -> tuple[int, int, str]:
    return o["terapeuta"], o["dia"], o["hora"]


async def guardados_de_outros(conversa) -> set[tuple[int, int, str]]:
    async with sessao() as s:
        linhas = await s.execute(select(HorarioGuardado.terapeuta, HorarioGuardado.dia,
                                        HorarioGuardado.hora).where(
            HorarioGuardado.conversa_id != conversa.id, HorarioGuardado.ate > nucleo.agora()))
        return {tuple(linha) for linha in linhas}


async def livres(conversa) -> set[tuple[int, int, str]]:
    """Os horários livres no Hamilton que nenhuma outra conversa tem reservados."""
    return {(ht.terapeuta_id, h.dia_semana, h.hora_inicio)
            for ht in await hamilton.horarios_livres() for h in ht.horarios} \
        - await guardados_de_outros(conversa)


async def guardar(conversa, o: dict) -> dict:
    """Reserva o horário só na Sofia até o fim do dia seguinte (nas faixas, a vaga também), no
    lugar do que a conversa tinha, e pergunta ao terapeuta se ele pode atender."""
    t = estado.de(conversa)
    anterior = t.get("guardado")
    if anterior and vaga(anterior) == vaga(o):
        return {"guardado": True}
    ate = nucleo.no_dia(nucleo.agora().date() + timedelta(days=1), time(23, 59))
    async with sessao() as s:
        await s.execute(delete(HorarioGuardado).where(
            (HorarioGuardado.conversa_id == conversa.id) | (HorarioGuardado.ate <= nucleo.agora())))
        # Duas conversas ao mesmo tempo: a segunda espera a primeira e não insere nada.
        if await s.scalar(insert(HorarioGuardado).values(
                conversa_id=conversa.id, terapeuta=o["terapeuta"], dia=o["dia"], hora=o["hora"],
                ate=ate).on_conflict_do_nothing().returning(HorarioGuardado.id)) is None:
            return ocupado(t, o)
        await s.commit()
    if anterior:
        await avisar_liberado(conversa, anterior)
    await esquecer_vencido(conversa)
    t["guardado"] = {**o, "ate": ate.isoformat()}
    if t.get("faixa") in estado.FAIXAS:
        t["reserva_ate"] = t["guardado"]["ate"]
        await faixas.entrar(conversa.id, t["faixa"], "reserva", ate)
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "horario_vence")
    await nucleo.agendar(conversa, ate, "horario_vence", {})
    await enviar_texto_fixo(conversa, "horario.guardado_outro_adulto" if chama_o_paciente(t)
                            else "horario.guardado", marcadores(t, o))
    await pedir_confirmacao(conversa, o)
    return {"guardado": True}


async def guardar_de_novo(conversa) -> bool:
    """Quem volta depois do prazo sem ter pago. False: já foi ocupado."""
    t = estado.de(conversa)
    o = {**t["guardado_vencido"]}
    if vaga(o) in await livres(conversa):
        o["data"] = primeira_data(o["dia"], estado.comeca_a_partir_de(t)).isoformat()
        if "erro" not in await guardar(conversa, o):
            return True
    await esquecer_vencido(conversa)
    recomecar_busca(t, o)
    return False


async def soltar(conversa, avisar: bool = True) -> None:
    """O horário reservado volta para todos; `avisar`: o terapeuta fica sabendo."""
    t = estado.de(conversa)
    o = t.pop("guardado", None)
    estado.salvar(conversa)
    await apagar_guardado(conversa.id)
    await nucleo.cancelar_agendamentos(conversa, "horario_vence")
    if o and avisar:
        await avisar_liberado(conversa, o)
    else:
        await avisos.fechar(aviso_do_guardado(conversa))


async def apagar_guardado(conversa_id: int) -> None:
    async with sessao() as s:
        await s.execute(delete(HorarioGuardado).where(HorarioGuardado.conversa_id == conversa_id))
        await s.commit()


def pendencia_do_vencido(conversa, o: dict) -> str:
    return f"horario_sem_pagamento:{conversa.id}:{o['ate']}"


async def esquecer_vencido(conversa) -> None:
    """A pessoa pagou, voltou ou escolheu outro: a pendência de quem não pagou no prazo fecha."""
    if o := estado.de(conversa).pop("guardado_vencido", None):
        estado.salvar(conversa)
        await nucleo.fechar_pendencia(pendencia_do_vencido(conversa, o))


def mesma_vaga(o: dict | None, outra: list) -> bool:
    return bool(o) and list(vaga(o)) == list(outra)


def recomecar_busca(t: dict, perdido: dict | None = None) -> None:
    """As rodadas recomeçam; o horário perdido não é oferecido de novo."""
    t.pop("buscas", None)
    t["oferecidos"] = [perdido] if perdido else []
    t["opcoes"] = [o for o in t.get("opcoes", []) if perdido and vaga(o) != vaga(perdido)]


async def escolher_valor(conversa, clinica: str, faixa: str | None) -> None:
    """A clínica e a faixa. Quando mudam, cai o que era da escolha anterior: o horário reservado,
    a busca, o link e a conferência da vaga."""
    t = estado.de(conversa)
    if (t.get("clinica"), t.get("faixa")) != (clinica, faixa):
        await soltar(conversa)
        await esquecer_vencido(conversa)
        recomecar_busca(t)
        t.get("pagamento", {}).pop("link", None)
        await nucleo.cancelar_agendamentos(conversa, "verificar_faixa")
    t["clinica"], t["faixa"] = clinica, faixa
    estado.salvar(conversa)


# ---------------------------------------------------------------- marcação

def chama_o_paciente(t: dict) -> bool:
    """A terapia é para outro adulto, e o terapeuta chama o paciente."""
    return not estado.para_si(t) and not estado.menor(t) and t.get("quem_chama") == "paciente"


def marcador_do_terapeuta(o: dict) -> str:
    return f"{'a' if o['genero'] == 'F' else 'o'} {o['nome']}"


def hora_ao_terapeuta(o: dict) -> str:
    return hora(o["hora"]) + (", presencial, na sede" if o.get("presencial") else "")


def marcadores(t: dict, o: dict) -> dict:
    """O horário e quem atende, como os textos do horário e do pagamento os dizem."""
    f = o["genero"] == "F"
    duas = f and (t.get("dados") or {}).get("genero") == "F"
    return {"a Ana": marcador_do_terapeuta(o), "A Ana": f"{'A' if f else 'O'} {o['nome']}",
            "quarta-feira": DIAS[o["dia"]], "15h": hora(o["hora"]),
            "nesta quarta, dia 16": quando_por_extenso(date.fromisoformat(o["data"])),
            "ela": "ela" if f else "ele", "dela": "dela" if f else "dele",
            "os dois": "as duas" if duas else "os dois"}


def responsavel(conversa) -> str | None:
    """O responsável pelo menor (de antes da decisão 39, quem escreve)."""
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


def ocupado(t: dict, o: dict) -> dict:
    t["opcoes"] = [x for x in t.get("opcoes", []) if vaga(x) != vaga(o)]
    return {"erro": "esse horário acabou de ser ocupado", "instrucao": "diga isso em uma "
            "frase e peça para escolher outro da lista, ou outros dias"}


async def ficar_com(conversa, o: dict) -> dict:
    """Já pago (ou com o comprovante em conferência, ou na troca), marca no Hamilton; antes do
    pagamento, reserva até ele cair."""
    t = estado.de(conversa)
    v = variante.de(conversa)
    pode = v.pode_marcar(conversa)
    pago = (t.get("pagamento") or {}).get("confirmado") if pode is None else pode
    pago = pago and not t.get("troca")
    reserva = not pago and not t.get("comprovante_em_conferencia") and not t.get("troca")
    if reserva and pode is not None:
        return {"erro": "o pagamento ainda não foi confirmado"}
    if (resultado := await v.marcar(conversa, o)) is not None:
        return resultado
    if vaga(o) not in await livres(conversa):
        return ocupado(t, o)
    if reserva:
        return await guardar(conversa, o)
    return await marcar(conversa, o, bool(pago))


async def marcar_guardado(conversa, pago: bool) -> None:
    """O horário reservado, ou o que passou do prazo e ainda está livre, vai para o Hamilton. Se a
    primeira data já passou, vale a próxima."""
    t = estado.de(conversa)
    o = t.get("guardado") or t.get("guardado_vencido")
    if o is None:
        return
    if nucleo.no_dia(date.fromisoformat(o["data"]),
                     time.fromisoformat(o["hora"])) <= nucleo.agora():
        o["data"] = primeira_data(o["dia"], estado.comeca_a_partir_de(t)).isoformat()
    if t.get("guardado") or vaga(o) in await livres(conversa):
        await marcar(conversa, o, pago, guardado=True)
    if not t.get("horario"):
        recomecar_busca(t, o)
    await soltar(conversa, avisar=False)
    await esquecer_vencido(conversa)


async def marcar(conversa, o: dict, pago: bool, guardado: bool = False) -> dict:
    t = estado.de(conversa)
    try:
        paciente_id = t["paciente_id"] if t.get("troca") else await cadastrar(conversa)
        marcacao = await hamilton.marcar(paciente_id, o["terapeuta"], o["dia"], o["hora"],
                                         date.fromisoformat(o["data"]))
    except hamilton.Conflito:
        return ocupado(t, o)
    t["horario"] = {**o, "data": marcacao.dat_primeira_sessao.isoformat()}
    t["passo"] = None
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    await nucleo.mudar_etapa(conversa, "marcado", {"terapeuta": o["terapeuta"]})
    if not guardado:
        await enviar_texto_fixo(conversa, "horario.reservado_outro_adulto" if chama_o_paciente(t)
                                else "horario.reservado", marcadores(t, t["horario"]))
    await avisar_terapeuta(conversa, o, marcacao.dat_primeira_sessao, pago, guardado)
    await agendar_confirmacao(conversa, o, marcacao.dat_primeira_sessao)
    return {"marcado": True}


async def avisar_confirmado(conversa) -> None:
    """À pessoa, depois do pagamento do horário reservado. Em conferência, nada diz que ele caiu."""
    t = estado.de(conversa)
    outro = chama_o_paciente(t)
    if t["pagamento"].get("confirmado"):
        nome = "horario.confirmado_outro_adulto" if outro else "horario.confirmado"
    else:
        nome = "horario.reservado_outro_adulto" if outro else "horario.confirmado_em_conferencia"
    await enviar_texto_fixo(conversa, nome, marcadores(t, t["horario"]))


async def contatos_do_terapeuta(terapeuta_id: int):
    """Os da terapeuta de teste (e os de quem a supervisiona) são o número dela no simulador: um
    teste nunca chega a um WhatsApp de verdade."""
    contatos = next((c for c in await hamilton.contatos_equipe()
                     if c.terapeuta_id == terapeuta_id), None)
    if contatos and terapeuta_id == nucleo.valor("terapeuta_teste"):
        for pessoa in filter(None, (contatos.terapeuta, contatos.supervisor)):
            pessoa.whatsapp = f"+{TERAPEUTA_NO_SIMULADOR}"
    return contatos


def quem_chamar(conversa) -> tuple[str, str]:
    """Quem o terapeuta chama, e em que número. O menor que escreve por si é chamado ele mesmo."""
    t = estado.de(conversa)
    d = t.get("dados") or {}
    nome = conversa.nome or conversa.nome_perfil
    if estado.para_si(t) or chama_o_paciente(t):
        paciente = d.get("nome_completo") or nome or "Paciente"
        return paciente.split(" ")[0], d.get("whatsapp_paciente") or conversa.telefone
    if estado.menor(t):
        return f"{conversa.nome or responsavel(conversa)}, responsável por {estado.paciente(t)}", \
            conversa.telefone
    return f"{nome}, que fez a marcação" if nome else "quem fez a marcação", conversa.telefone


async def mandar_ao_terapeuta(whatsapp: str, nome: str, variaveis: list[str]) -> bool | None:
    """O texto pelo modelo da Meta. None: a Meta recusou, o que não desfaz reserva nem pagamento."""
    try:
        return await nucleo.enviar_modelo_meta(whatsapp, nucleo.texto(nome).modelo_meta, variaveis)
    except ErroWhatsApp as erro:
        log.warning("%s não saiu para o terapeuta (código %s)", nome, erro.codigo)
        return None


async def terapeuta_sem_aviso(conversa, o: dict) -> None:
    """A coordenadora é avisada, e a conversa segue com a Sofia."""
    await nucleo.chamar_coordenadora(conversa, "paciente_novo_sem_resposta", marcadores={
        "terapeuta": marcador_do_terapeuta(o), "terapeuta_id": o["terapeuta"]})


def aviso_do_guardado(conversa) -> str:
    return f"confirmar_horario:{conversa.id}"


async def pedir_confirmacao(conversa, o: dict) -> None:
    """`equipe.confirmar_horario`: o terapeuta pode atender? Sem WhatsApp no Hamilton, o caso é
    tratado no aviso de paciente novo."""
    t = estado.de(conversa)
    contatos = await contatos_do_terapeuta(o["terapeuta"])
    if contatos is None or not contatos.terapeuta.whatsapp:
        return
    paciente = estado.paciente(t)
    variaveis = [contatos.terapeuta.nome.split(" ")[0],
                 f"{paciente}, {estado.idade_paciente(t)} anos"
                 + (" (menor de idade)" if estado.menor(t) else ""),
                 DIAS[o["dia"]], hora_ao_terapeuta(o),
                 quando_por_extenso(date.fromisoformat(o["data"]))]
    enviado = await mandar_ao_terapeuta(contatos.terapeuta.whatsapp, "equipe.confirmar_horario",
                                        variaveis)
    if enviado is None:
        await terapeuta_sem_aviso(conversa, o)
    if not enviado:
        return
    quem, telefone = quem_chamar(conversa)
    await avisos.guardar(tipo="confirmar_horario", papel="terapeuta", conversa_id=conversa.id,
                         telefone=avisos.digitos(contatos.terapeuta.whatsapp),
                         chave=aviso_do_guardado(conversa),
                         dados={"paciente_nome": paciente, "quem": quem, "telefone": telefone,
                                "vaga": vaga(o), "variaveis": variaveis})


async def avisar_liberado(conversa, o: dict) -> None:
    """`equipe.horario_liberado`: a pessoa não pagou no prazo ou escolheu outro horário."""
    await avisos.fechar(aviso_do_guardado(conversa))
    contatos = await contatos_do_terapeuta(o["terapeuta"])
    if contatos and contatos.terapeuta.whatsapp:
        await mandar_ao_terapeuta(
            contatos.terapeuta.whatsapp, "equipe.horario_liberado",
            [contatos.terapeuta.nome.split(" ")[0], estado.paciente(estado.de(conversa)),
             DIAS[o["dia"]], hora_ao_terapeuta(o)])


async def avisar_terapeuta(conversa, o: dict, primeira: date, pago: bool,
                           guardado: bool = False) -> None:
    """O aviso de paciente novo, a pendência de 24 horas e o aviso que lê o toque do terapeuta.
    `guardado`: quem reservou antes de pagar tem texto próprio, quando a Meta já o aprovou."""
    t = estado.de(conversa)
    contatos = await contatos_do_terapeuta(o["terapeuta"])
    if contatos is None or not contatos.terapeuta.whatsapp:
        await nucleo.chamar_coordenadora(conversa, "outro", "o terapeuta do horário escolhido "
                                         "não tem WhatsApp válido no Hamilton")
        return
    nome_paciente = (t.get("dados") or {}).get("nome_completo") or conversa.nome \
        or conversa.nome_perfil or "Paciente"
    quem, telefone = quem_chamar(conversa)
    whatsapp, primeira_sessao = contatos.terapeuta.whatsapp, quando_por_extenso(primeira)
    inicio = [contatos.terapeuta.nome.split(" ")[0], nome_paciente, DIAS[o["dia"]],
              hora_ao_terapeuta(o)]
    # O texto diz quem chamar duas vezes, e a Meta não aceita repetir a variável.
    variaveis = [*inicio, quem, telefone, primeira_sessao, quem]
    enviado = guardado and await mandar_ao_terapeuta(
        whatsapp, "equipe.pode_chamar" if pago else "equipe.pode_chamar_em_conferencia", variaveis)
    if not enviado:
        variaveis = [*inicio, primeira_sessao, quem, telefone]
        enviado = await mandar_ao_terapeuta(
            whatsapp, "equipe.paciente_novo" if pago else "equipe.paciente_novo_sem_pagamento",
            variaveis)
    if enviado is None:
        await terapeuta_sem_aviso(conversa, o)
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
                                "vaga": vaga(o), "variaveis": variaveis})
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(
        hours=nucleo.valor("paciente_novo_horas")), "paciente_novo_sem_resposta", {"chave": chave})


async def agendar_confirmacao(conversa, o: dict, primeira: date) -> None:
    """A confirmação da primeira sessão sai 2 horas depois do horário dela."""
    inicio = nucleo.no_dia(primeira, time.fromisoformat(o["hora"]))
    await nucleo.cancelar_agendamentos(conversa, "confirmar_sessao")
    await nucleo.agendar(conversa, inicio + timedelta(
        hours=nucleo.valor("confirmacao_depois_da_sessao_horas")), "confirmar_sessao",
        {"nivel": "terapeuta", "quando": inicio.isoformat()})
