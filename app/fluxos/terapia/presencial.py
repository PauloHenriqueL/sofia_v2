"""Atendimento presencial, na sede (decisão 40): a Sofia manda os textos, junta os dias que a pessoa
pode e abre a pendência; quem acha o terapeuta é a coordenadora, no painel. No estado,
`presencial` guarda onde a pessoa estava (`antes`), os `dias`, a pendência aberta (`pendencia`), o
horário que a coordenadora achou (`achado`) e o que a pessoa aceitou e ainda não pagou
(`escolhido`), que não fica reservado."""

import logging

from app.adaptadores.hamilton import api as hamilton
from app.fluxos.terapia import estado, horario
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

PRIMEIRO_PEDIDO = "presencial.primeiro_pedido"
COMO_FUNCIONA = "presencial.como_funciona"
ACHAMOS = "presencial.achamos"
# Os passos em que os dias que a pessoa diz são para a sede.
ESPERA_DIAS = {COMO_FUNCIONA, ACHAMOS}
ONLINE = ("Pode ser online", "Começar online", "Prefiro online")
CLINICAS = {"allos": "Clínica Allos", "escola": "Clínica-escola"}
DEPOIS_DA_CLINICA = ("dados", "horario", "pagamento")
JA_FOI = {"feito": True, "instrucao": "o texto já foi enviado: não diga mais nada"}


def de(t: dict) -> dict:
    return t.get("presencial") or {}


def esperando(t: dict) -> bool:
    """Disse os dias da sede e ainda não aceitou um horário de lá."""
    return bool(de(t).get("dias")) and not de(t).get("escolhido")


def botoes(t: dict) -> list[str]:
    passo = t.get("passo") or ""
    dela = nucleo.texto(passo).botoes or [] if passo.startswith("presencial.") else []
    return [*dela, "Começar online"]


async def dizer(conversa, nome: str, marcadores: dict | None = None,
                passo: str | None = None) -> None:
    estado.de(conversa)["passo"] = passo or nome
    estado.salvar(conversa)
    await estado.falar_ou_chamar(conversa, nome, marcadores)


async def pedir(conversa) -> dict:
    """A pergunta "pode ser online?" sai uma vez só, e conta como o estudo do online usado."""
    t = estado.de(conversa)
    t.pop("quer_presencial", None)
    if de(t).get("dias"):
        return {"instrucao": "o pedido dela já está anotado, com os dias: diga isso em uma frase, "
                "sem dizer se há horário nem quando"}
    t["presencial"] = {"antes": {"passo": t.get("passo"), "pergunta": conversa.pergunta_pendente}}
    usados = t.setdefault("argumentos_usados", [])
    if "online_funciona" in usados:
        await dizer(conversa, COMO_FUNCIONA)
    else:
        usados.append("online_funciona")
        await dizer(conversa, PRIMEIRO_PEDIDO)
    return JA_FOI


async def registrar(conversa, dias: str | None) -> dict | None:
    """O pedido ou, depois da pergunta, os dias em que ela pode ir à sede. None: com os dias, a
    venda segue para o que falta, e a pendência abre no fim."""
    t = estado.de(conversa)
    if not dias or t.get("passo") not in ESPERA_DIAS and not de(t).get("dias"):
        if t.get("passo") != PRIMEIRO_PEDIDO:
            return await pedir(conversa)
        await dizer(conversa, COMO_FUNCIONA)
        return JA_FOI
    await refazer(conversa)
    de(t)["dias"] = dias
    if conversa.etapa in DEPOIS_DA_CLINICA:
        return None
    t["passo"] = (de(t).get("antes") or {}).get("passo")
    estado.salvar(conversa)
    return {"registrado": True, "instrucao": "os dias da sede ficaram anotados para a hora do "
            "horário: agora volte à pergunta em que ela estava, sem falar mais do presencial "
            "nem perguntar de novo se pode ser online"}


async def refazer(conversa) -> None:
    """Outros dias ou outra clínica: o que a coordenadora achou não vale mais, e ela procura de
    novo."""
    p = de(estado.de(conversa))
    p.pop("achado", None)
    p.pop("escolhido", None)
    await fechar_pendencia(conversa, "Trocada por outra, com o que a pessoa disse depois.")


async def entrar_na_fila(conversa) -> None:
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    await nucleo.mudar_etapa(conversa, "horario")
    p = de(estado.de(conversa))
    if p.get("achado"):  # a coordenadora já respondeu: falta a pessoa dizer se serve
        await dizer(conversa, ACHAMOS, horario.marcadores(p["achado"]))
        return
    if p.get("pendencia") and (estado.de(conversa).get("pagamento") or {}).get("confirmado"):
        await dizer(conversa, "presencial.pago_na_fila")
        return
    if not p.get("pendencia"):
        await abrir_pendencia(conversa)
    await dizer(conversa, "presencial.na_fila")


async def aceitar(conversa) -> bool:
    """[Serve]: a escolha fica anotada, sem reservar nada, até o pagamento. False: alguém já ocupou
    o horário (`horario_ocupado`)."""
    p = de(estado.de(conversa))
    o = p.pop("achado")  # um segundo toque não vale
    if f"{o['terapeuta']}|{o['dia']}|{o['hora']}" not in dict(await horarios(conversa)):
        await horario_ocupado(conversa, o)
        return False
    p["escolhido"] = o
    estado.salvar(conversa)
    return True


async def horario_ocupado(conversa, o: dict) -> None:
    """O horário que ela aceitou foi ocupado: o pedido volta à coordenadora, e a pergunta passa a
    ser em que outros dias dá. Com o pagamento confirmado, há texto pronto; sem ele, quem diz é o
    modelo, pela nota de `horario.ocupado`."""
    t = estado.de(conversa)
    await refazer(conversa)
    await nucleo.mudar_etapa(conversa, "horario")
    await abrir_pendencia(conversa)
    if (t.get("pagamento") or {}).get("confirmado"):
        await dizer(conversa, "horario.preenchido_pago", passo=COMO_FUNCIONA)
    else:
        t["passo"] = COMO_FUNCIONA
        horario.anotar_ocupado(conversa, o)


async def marcar(conversa) -> None:
    """Pago (ou com o comprovante em conferência), o horário que ela aceitou vai para o Hamilton.
    Se alguém o ocupou, `horario_ocupado`."""
    t = estado.de(conversa)
    o = de(t)["escolhido"]
    o["data"] = horario.primeira_data(o["dia"], estado.comeca_a_partir_de(t)).isoformat()
    try:
        resultado = await horario.marcar(conversa, o)
    except hamilton.ErroHamilton as erro:
        log.warning("conversa %s: horário da sede não marcado (%s)", conversa.id, erro.status)
        await nucleo.chamar_coordenadora(conversa, "pagou_e_nao_terminou")
        return
    if "erro" in resultado:
        await horario_ocupado(conversa, o)
        return
    await fechar_pendencia(conversa, "O horário na sede foi marcado.")
    t.pop("presencial")
    estado.salvar(conversa)


async def abrir_pendencia(conversa) -> None:
    t = estado.de(conversa)
    p = de(t)
    nome = (t.get("dados") or {}).get("nome_completo") or estado.primeiro_nome(conversa)
    clinica = CLINICAS.get(t.get("clinica"), "") + (f", R$ {t['faixa']}" if t.get("faixa") else "")
    p["pendencia"] = f"presencial:{conversa.id}:{nucleo.agora():%Y%m%d%H%M%S%f}"
    estado.salvar(conversa)
    await nucleo.abrir_pendencia(conversa, p["pendencia"], "coordenacao", None, {
        "tipo": "presencial", "clinica": clinica, "dias": p["dias"],
        "descricao": f"{nome}, {estado.idade_paciente(t)} anos, quer presencial"})


async def fechar_pendencia(conversa, resolucao: str, usuario: str | None = None) -> None:
    if chave := de(estado.de(conversa)).pop("pendencia", None):
        estado.salvar(conversa)
        await nucleo.fechar_pendencia(chave, resolucao, usuario)


async def seguir_online(conversa) -> dict:
    """O pedido sai. Devolve onde a pessoa estava."""
    t = estado.de(conversa)
    await fechar_pendencia(conversa, "A pessoa seguiu no online.")
    antes = (t.pop("presencial", None) or {}).get("antes") or {}
    t["passo"] = antes.get("passo")
    estado.salvar(conversa)
    return antes


# ---------------------------------------------------------------- a coordenadora, no painel

async def horarios(conversa) -> list[tuple[str, str]]:
    """Os horários livres, cada um com o valor e o rótulo ("Ana Souza · quarta, 15h"). A conversa
    de teste só vê a terapeuta de teste, e a de verdade nunca a vê."""
    teste = nucleo.numero_de_teste(conversa.telefone)
    nomes = {c.terapeuta_id: c.terapeuta.nome for c in await hamilton.contatos_equipe()
             if (c.terapeuta_id == nucleo.valor("terapeuta_teste")) == teste}
    vagas = sorted((nomes[ht.terapeuta_id], h.dia_semana, h.hora_inicio, ht.terapeuta_id)
                   for ht in await hamilton.horarios_livres() if ht.terapeuta_id in nomes
                   for h in ht.horarios)
    return [(f"{terapeuta}|{dia}|{hora}",
             f"{nome} · {horario.curto(dia).lower()}, {horario.hora(hora)}")
            for nome, dia, hora, terapeuta in vagas]


async def responder(conversa, chave: str, vaga: str | None, usuario: str) -> None:
    """"Enviar" (a `vaga` escolhida) ou "Não achei". `ValueError`: o que a coordenadora precisa
    ler, sem nada mudar. O horário só é marcado depois do pagamento."""
    t = estado.de(conversa)
    p = de(t)
    if p.get("pendencia") != chave:
        raise ValueError("Esse pedido já foi respondido ou a pessoa seguiu no online.")
    if conversa.fluxo != "terapia":
        if vaga is None:
            await fechar_pendencia(conversa, "A pessoa não está mais na terapia.", usuario)
            return
        raise ValueError("A pessoa não está mais na terapia. Toque em Não achei para fechar o "
                         "pedido: ela não recebe nada.")
    if conversa.com_coordenadora:
        raise ValueError("A conversa está com a coordenação: devolva à Sofia antes de responder.")
    if vaga is None:
        await dizer(conversa, "presencial.nao_achamos")
        await fechar_pendencia(conversa, "Não achou horário na sede.", usuario)
        return
    rotulo = dict(await horarios(conversa)).get(vaga)
    if rotulo is None:
        raise ValueError("Esse horário acabou de ser ocupado. Escolha outro.")
    terapeuta, dia, hora = vaga.split("|")
    perfil = next(x for x in await hamilton.perfis_terapeutas() if x.terapeuta_id == int(terapeuta))
    p["achado"] = horario.opcao(perfil, int(dia), hora, t) | {"presencial": True}
    await dizer(conversa, ACHAMOS, horario.marcadores(p["achado"]))
    await fechar_pendencia(conversa, f"Enviado: {rotulo}.", usuario)
