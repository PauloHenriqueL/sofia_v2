"""Atendimento presencial, na sede (decisão 40): a Sofia manda os textos, junta os dias que a pessoa
pode e abre a pendência; quem acha o terapeuta é a coordenadora, no painel. No estado,
`presencial` guarda onde a pessoa estava (`antes`), os `dias`, a pendência aberta (`pendencia`) e o
horário que a coordenadora achou (`achado`)."""

from app.adaptadores.hamilton import api as hamilton
from app.fluxos.terapia import estado, horario
from app.nucleo import api as nucleo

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
    """Disse os dias da sede e ainda não ficou com um horário de lá."""
    return bool(de(t).get("dias")) and not any(
        (t.get(k) or {}).get("presencial") for k in ("guardado", "guardado_vencido"))


def botoes(t: dict) -> list[str]:
    passo = t.get("passo") or ""
    dela = nucleo.texto(passo).botoes or [] if passo.startswith("presencial.") else []
    return [*dela, "Começar online"]


async def dizer(conversa, nome: str, marcadores: dict | None = None,
                passo: str | None = None) -> None:
    """Com a janela fechada, sai o `inicio_contato_allos`, e o texto vai na resposta dela."""
    estado.de(conversa)["passo"] = passo or nome
    estado.salvar(conversa)
    if estado.janela_aberta(conversa):
        await estado.enviar_texto_fixo(conversa, nome, marcadores)
        return
    await nucleo.enviar_modelo_meta(conversa.telefone, "inicio_contato_allos",
                                    [estado.primeiro_nome(conversa)])
    nucleo.mandar_ao_responder(conversa, nome, estado.marcadores(conversa, marcadores))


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
    de(t)["dias"] = dias
    if conversa.etapa in DEPOIS_DA_CLINICA or de(t).get("pendencia"):
        return None
    t["passo"] = (de(t).get("antes") or {}).get("passo")
    estado.salvar(conversa)
    return {"registrado": True, "instrucao": "os dias da sede ficaram anotados para a hora do "
            "horário: agora volte à pergunta em que ela estava, sem falar mais do presencial"}


async def entrar_na_fila(conversa) -> None:
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    await nucleo.mudar_etapa(conversa, "horario")
    de(estado.de(conversa)).pop("antes", None)
    await abrir_pendencia(conversa)
    await dizer(conversa, "presencial.na_fila")


async def voltar_a_fila(conversa, nome: str, marcadores: dict | None = None) -> None:
    """O horário da sede se perdeu: a coordenadora procura outro, e os dias que a pessoa disser vão
    para ela."""
    await nucleo.mudar_etapa(conversa, "horario")
    await abrir_pendencia(conversa)
    await dizer(conversa, nome, marcadores, passo=COMO_FUNCIONA)


async def abrir_pendencia(conversa) -> None:
    """Uma por vez: os dias novos entram numa pendência nova."""
    t = estado.de(conversa)
    p = de(t)
    await fechar_pendencia(conversa, "Trocada por outra, com o que a pessoa disse depois.")
    p.pop("achado", None)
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
    """O pedido sai, com o horário da sede reservado, se houver. Devolve onde a pessoa estava."""
    t = estado.de(conversa)
    await fechar_pendencia(conversa, "A pessoa seguiu no online.")
    if (t.get("guardado") or {}).get("presencial"):
        await horario.soltar(conversa)
    if (t.get("guardado_vencido") or {}).get("presencial"):
        await horario.esquecer_vencido(conversa)
    antes = (t.pop("presencial", None) or {}).get("antes") or {}
    t["passo"] = antes.get("passo")
    estado.salvar(conversa)
    return antes


# ---------------------------------------------------------------- a coordenadora, no painel

async def horarios(conversa) -> list[tuple[str, str]]:
    """Os horários livres, cada um com o valor e o rótulo ("Ana Souza · quarta, 15h"). A conversa
    de teste só vê a terapeuta de teste, e a de verdade nunca a vê."""
    teste = nucleo.numero_de_teste(conversa.telefone)
    nomes = {c.terapeuta_id: horario.nome_e_sobrenome(c.terapeuta.nome)
             for c in await hamilton.contatos_equipe()}
    vagas = sorted((nomes[v[0]], v) for v in await horario.livres(conversa)
                   if v[0] in nomes and (v[0] == nucleo.valor("terapeuta_teste")) == teste)
    return [("|".join(map(str, v)),
             f"{nome} · {horario.curto(v[1]).lower()}, {horario.hora(v[2])}") for nome, v in vagas]


async def responder(conversa, chave: str, vaga: str | None, usuario: str) -> None:
    """"Enviar" (a `vaga` escolhida) ou "Não achei". `ValueError`: o que a coordenadora precisa
    ler, sem nada mudar. O horário só fica preso no [Serve]."""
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
    await dizer(conversa, ACHAMOS, horario.marcadores(t, p["achado"]))
    await fechar_pendencia(conversa, f"Enviado: {rotulo}.", usuario)
