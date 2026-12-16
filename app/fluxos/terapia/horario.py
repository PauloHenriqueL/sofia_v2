"""Horário (terapia, etapa 11): a busca pela ordem da escolha, as rodadas, a marcação no
Hamilton e o aviso ao terapeuta."""

import logging
from datetime import date, time, timedelta

from app.adaptadores.hamilton import api as hamilton
from app.fluxos.terapia import avisos, estado, faixas
from app.fluxos.terapia.estado import enviar_texto_fixo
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


def numero_de_teste(conversa) -> bool:
    digitos = "".join(c for c in conversa.telefone if c.isdigit())
    return any(digitos.endswith("".join(c for c in str(n) if c.isdigit()))
               for n in nucleo.valor("numeros_teste"))


def _condicao(t: dict, tipo: str) -> dict | None:
    return (t.get("condicoes") or {}).get(tipo)


def _cumpre(perfil, t: dict) -> bool:
    """Restrições fortes, clínica e faixa."""
    genero = _condicao(t, "genero")
    if genero and genero.get("obrigatorio") and perfil.homem_mulher != genero["valor"]:
        return False
    presencial = _condicao(t, "presencial")
    if presencial and presencial.get("obrigatorio") and not perfil.atende_presencial:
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
              and (p.terapeuta_id == teste) == numero_de_teste(conversa)}
    presencial = _condicao(t, "presencial")
    modalidade = "presencial" if presencial and presencial.get("obrigatorio") else None
    depois_das = _minutos(depois_das, "depois_das")
    termina_ate = _minutos(termina_ate, "termina_ate")
    if termina_ate == 0:
        termina_ate = 24 * 60
    vistos = {(o["dia"], o["hora"]) for o in t.get("oferecidos", [])}
    candidatos = []
    for ht in await hamilton.horarios_livres(modalidade=modalidade):
        perfil = perfis.get(ht.terapeuta_id)
        for h in (ht.horarios if perfil else []):
            if _no_pedido(h, dias, periodos, depois_das, termina_ate) and (h.dia_semana, h.hora_inicio) not in vistos:
                candidatos.append((_ordem(perfil, t), h, perfil))
    candidatos.sort(key=lambda c: c[0])
    opcoes = []
    for _, h, perfil in candidatos:
        if (h.dia_semana, h.hora_inicio) in {(o["dia"], o["hora"]) for o in opcoes}:
            continue
        d = primeira_data(h.dia_semana, estado.comeca_a_partir_de(t))
        opcoes.append({"dia": h.dia_semana, "hora": h.hora_inicio, "terapeuta": perfil.terapeuta_id,
                       "nome": perfil.primeiro_nome, "genero": perfil.homem_mulher,
                       "data": d.isoformat()})
        if len(opcoes) == 3:
            break
    return opcoes


def botao(o: dict) -> str:
    return f"{curto(o['dia'])}, {hora(o['hora'])}"


def linha(o: dict) -> str:
    return f"{botao(o)}, a partir de {date.fromisoformat(o['data']).strftime('%d/%m')}"


async def perguntar_disponibilidade(conversa) -> None:
    t = estado.de(conversa)
    t["passo"] = "horario.disponibilidade"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "horario")
    await enviar_texto_fixo(conversa, "horario.disponibilidade" if estado.para_si(t)
                            else "horario.disponibilidade_outra_pessoa")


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
    livres = {(h.dia_semana, h.hora_inicio, ht.terapeuta_id)
              for ht in await hamilton.horarios_livres() for h in ht.horarios}
    opcoes = [o for o in t.get("opcoes", []) if (o["dia"], o["hora"], o["terapeuta"]) in livres]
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


# ---------------------------------------------------------------- marcação

def pronomes(genero: str) -> dict:
    f = genero == "F"
    return {"ela": "ela" if f else "ele", "dela": "dela" if f else "dele"}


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
        extra = {"responsavel_nome": conversa.nome or conversa.nome_perfil,
                 "responsavel_telefone": conversa.telefone}
    t["paciente_id"] = await hamilton.cadastrar_paciente(
        t["pagamento"]["mensalidade"], d["nome_completo"], telefone,
        paciente=t.get("paciente_id"), **extra)
    estado.salvar(conversa)
    return t["paciente_id"]


async def escolher(conversa, rotulo: str) -> dict:
    t = estado.de(conversa)
    o = next((o for o in t.get("opcoes", []) if botao(o) == rotulo), None)
    if o is None:
        return {"erro": "esse horário não está na lista"}
    pago = (t.get("pagamento") or {}).get("confirmado") and not t.get("troca")
    if not pago and not t.get("comprovante_em_conferencia") and not t.get("troca"):
        return {"erro": "o pagamento ainda não foi confirmado"}
    try:
        paciente_id = t["paciente_id"] if t.get("troca") else await cadastrar(conversa)
        marcacao = await hamilton.marcar(paciente_id, o["terapeuta"], o["dia"], o["hora"],
                                         date.fromisoformat(o["data"]))
    except hamilton.Conflito:
        t["opcoes"] = [x for x in t["opcoes"] if x is not o]
        estado.salvar(conversa)
        return {"erro": "esse horário acabou de ser ocupado", "instrucao": "diga isso em uma "
                "frase e peça para escolher outro da lista, ou outros dias"}
    t["horario"] = {**o, "data": marcacao.dat_primeira_sessao.isoformat()}
    t["passo"] = None
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    await nucleo.mudar_etapa(conversa, "marcado", {"terapeuta": o["terapeuta"]})
    await avisar_reservado(conversa, o, marcacao.dat_primeira_sessao)
    await avisar_terapeuta(conversa, o, marcacao.dat_primeira_sessao, bool(pago))
    await agendar_confirmacao(conversa, o, marcacao.dat_primeira_sessao)
    return {"marcado": True}


async def avisar_reservado(conversa, o: dict, primeira: date) -> None:
    t = estado.de(conversa)
    artigo = "a" if o["genero"] == "F" else "o"
    marc = {"a Ana": f"{artigo} {o['nome']}", "quarta-feira": DIAS[o["dia"]],
            "15h": hora(o["hora"]), "nesta quarta, dia 16": quando_por_extenso(primeira),
            **pronomes(o["genero"])}
    if not estado.para_si(t) and not estado.menor(t) and t.get("quem_chama") == "paciente":
        duas = o["genero"] == "F" and (t.get("dados") or {}).get("genero") == "F"
        marc["os dois"] = "as duas" if duas else "os dois"
        await enviar_texto_fixo(conversa, "horario.reservado_outro_adulto", marc)
    else:
        await enviar_texto_fixo(conversa, "horario.reservado", marc)


async def contatos_do_terapeuta(terapeuta_id: int):
    return next((c for c in await hamilton.contatos_equipe() if c.terapeuta_id == terapeuta_id),
                None)


async def avisar_terapeuta(conversa, o: dict, primeira: date, pago: bool) -> None:
    """`equipe.paciente_novo` pelo modelo da Meta, a pendência de 24 horas e o aviso que lê o
    toque do terapeuta."""
    t = estado.de(conversa)
    contatos = await contatos_do_terapeuta(o["terapeuta"])
    if contatos is None or not contatos.terapeuta.whatsapp:
        await nucleo.chamar_coordenadora(conversa, "outro", "o terapeuta do horário escolhido "
                                         "não tem WhatsApp válido no Hamilton")
        return
    d = t.get("dados") or {}
    nome_paciente = d.get("nome_completo") or conversa.nome or conversa.nome_perfil or "Paciente"
    if estado.menor(t):
        quem, telefone = f"{conversa.nome or conversa.nome_perfil}, responsável por " \
                         f"{nome_paciente.split(' ')[0]}", conversa.telefone
    elif not estado.para_si(t) and t.get("quem_chama") != "paciente":
        quem, telefone = f"{conversa.nome or conversa.nome_perfil}, que fez a marcação", \
            conversa.telefone
    else:
        quem = nome_paciente.split(" ")[0]
        telefone = d.get("whatsapp_paciente") or conversa.telefone
    nome_texto = "equipe.paciente_novo" if pago else "equipe.paciente_novo_sem_pagamento"
    variaveis = [contatos.terapeuta.nome.split(" ")[0], nome_paciente, DIAS[o["dia"]],
                 hora(o["hora"]), quando_por_extenso(primeira), quem, telefone]
    await nucleo.enviar_modelo_meta(contatos.terapeuta.whatsapp, nucleo.texto(nome_texto).modelo_meta,
                                    variaveis)
    chave = f"paciente_novo:{t['paciente_id']}:{o['terapeuta']}"
    await nucleo.abrir_pendencia(conversa, chave, "terapeuta",
                                 nucleo.agora() + timedelta(hours=nucleo.valor("paciente_novo_horas")),
                                 {"tipo": "paciente_novo", "terapeuta": o["terapeuta"],
                                  "paciente": t["paciente_id"],
                                  "descricao": "avisar se vai chamar o paciente novo"})
    await avisos.guardar(tipo="paciente_novo", telefone=avisos.digitos(contatos.terapeuta.whatsapp),
                         papel="terapeuta", conversa_id=conversa.id, chave=chave,
                         dados={"terapeuta": o["terapeuta"], "paciente": t["paciente_id"],
                                "paciente_nome": nome_paciente.split(" ")[0]})
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(
        hours=nucleo.valor("paciente_novo_horas")), "paciente_novo_sem_resposta", {"chave": chave})


async def agendar_confirmacao(conversa, o: dict, primeira: date) -> None:
    """A confirmação da primeira sessão sai 2 horas depois do horário dela."""
    inicio = nucleo.no_dia(primeira, time.fromisoformat(o["hora"]))
    await nucleo.cancelar_agendamentos(conversa, "confirmar_sessao")
    await nucleo.agendar(conversa, inicio + timedelta(
        hours=nucleo.valor("confirmacao_depois_da_sessao_horas")), "confirmar_sessao",
        {"nivel": "terapeuta", "quando": inicio.isoformat()})
