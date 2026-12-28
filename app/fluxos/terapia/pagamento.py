"""Pagamento e dados (terapia, etapas 9 e 10). A cobrança passa sempre pelo Hamilton
(`docs/asaas.md`); o CPF nunca vai para log nem para o estado."""

import logging
from datetime import datetime, time, timedelta
from decimal import Decimal

from app.adaptadores.hamilton import api as hamilton
from app.fluxos.terapia import estado, faixas, horario, presencial, variante
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

FORMAS = {"Pix Automático": "pix_automatico", "Pix todo mês": "pix_mes", "Cartão": "cartao"}
TEXTO_DO_LINK = {"pix_mes": "pagamento.link_pix_mes", "cartao": "pagamento.link_cartao"}
# Quanto tempo parada, sem pagar, até a Sofia dizer o que falta.
ESPERA = timedelta(minutes=15)
TEXTO_DA_ESPERA = {"pagamento.forma": "pagamento.espera_forma",
                   "pagamento.dados_pagador": "pagamento.espera_cpf",
                   "pagamento.link": "pagamento.espera_link"}


def cpf_valido(cpf: str) -> bool:
    d = [int(c) for c in cpf if c.isdigit()]
    if len(d) != 11 or len(set(d)) == 1:
        return False
    for n in (9, 10):
        soma = sum(d[i] * (n + 1 - i) for i in range(n))
        if (soma * 10 % 11) % 10 != d[n]:
            return False
    return True


def clinica_e_faixa(t: dict) -> tuple[str, str]:
    if t.get("clinica") == "allos":
        return "allos", "cheia"
    return "escola", t.get("faixa") or "cheia"


def pagou(conversa) -> bool:
    """Pago, com o comprovante em conferência, ou o que o fluxo que usa a etapa conta como pago."""
    t = estado.de(conversa)
    pode = variante.de(conversa).pode_marcar(conversa)
    return bool((t.get("pagamento") or {}).get("confirmado") or t.get("comprovante_em_conferencia")
                if pode is None else pode)


async def agendar_lembrete(conversa) -> None:
    """Um só, pela regra das 23 horas; nas faixas, no máximo às 18h do dia em que a reserva vence.
    O que já passou (a última mensagem da pessoa é antiga) não sai."""
    t = estado.de(conversa)
    await nucleo.cancelar_agendamentos(conversa, "lembrete_pagamento")
    quando = nucleo.regra_das_23_horas(conversa.ultima_mensagem_pessoa or nucleo.agora())
    if t.get("reserva_ate"):
        limite = nucleo.no_dia(datetime.fromisoformat(t["reserva_ate"]).date(), time(18))
        quando = min(quando, limite)
    if quando > nucleo.agora():
        await nucleo.agendar(conversa, quando, "lembrete_pagamento", {"passo": t.get("passo")})


async def comecar(conversa) -> bool:
    """Depois de qualquer escolha que leva ao pagamento: a mensagem dele ou, para quem pediu
    presencial, o que vem antes. False quando a vez passa ao modelo (quem só pode começar mais
    adiante)."""
    t = estado.de(conversa)
    if not pagou(conversa) and await estado.desviar_para_depois(conversa):
        return False
    await nucleo.cancelar_agendamentos(conversa, "retomada_venda")
    if t.get("quer_presencial") or (t.get("condicoes") or {}).pop("presencial", None):
        # `condicoes`: de antes da decisão 40, quando o presencial era só um filtro dos horários.
        t["passo"] = conversa.pergunta_pendente = None
        await nucleo.mudar_etapa(conversa, "pagamento")
        await presencial.pedir(conversa)
    elif pagou(conversa) or presencial.esperando(t):
        await seguir(conversa)
    else:
        await cobrar(conversa)
    return True


async def cobrar(conversa) -> None:
    t = estado.de(conversa)
    t["passo"] = "pagamento.forma"
    t.pop("avisada_da_espera", None)
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "pagamento")
    await enviar_texto_fixo(conversa, "pagamento.valor_com_horario" if presencial.de(t).get("escolhido")
                            else "pagamento.valor", {"valor": estado.valor_da_escolha(t)})
    if t.get("reserva_ate") and t.get("faixa"):
        dia = "amanhã" if t["reserva_ate"][:10] > nucleo.agora().date().isoformat() else "hoje"
        await enviar_texto_fixo(conversa, "pagamento.reserva_faixa", {"amanhã | hoje": dia})
    await enviar_texto_fixo(conversa, "pagamento.forma")
    await agendar_lembrete(conversa)
    await nucleo.cancelar_agendamentos(conversa, "espera_pagamento")
    await nucleo.agendar(conversa, nucleo.agora() + ESPERA, "espera_pagamento", {})


async def espera(conversa) -> None:
    """15 minutos parada, sem pagar: uma vez por cobrança. Se ela escreveu nesse meio-tempo, o
    relógio recomeça."""
    t = estado.de(conversa)
    if (conversa.etapa != "pagamento" or t.get("passo") not in TEXTO_DA_ESPERA or pagou(conversa)
            or t.get("avisada_da_espera") or conversa.com_coordenadora or conversa.retomada_em
            or nucleo.esperando_resposta(conversa)
            or conversa.nao_vai_seguir or not estado.janela_aberta(conversa)):
        return
    fim = conversa.ultima_mensagem_pessoa + ESPERA
    if (t.get("pagamento") or {}).get("sem_resposta"):  # pode ter caído: espera a próxima conferência
        fim = max(fim, nucleo.agora() + timedelta(minutes=1))
    if fim > nucleo.agora():
        await nucleo.agendar(conversa, fim, "espera_pagamento", {})
        return
    t["avisada_da_espera"] = True
    estado.salvar(conversa)
    await dizer_o_que_falta(conversa)


async def dizer_o_que_falta(conversa) -> None:
    """O Pix Automático não tem link: a versão dele, seguida do copia-e-cola."""
    t = estado.de(conversa)
    nome, cobranca = TEXTO_DA_ESPERA[t["passo"]], t.get("pagamento") or {}
    if t["passo"] == "pagamento.link" and cobranca["forma"] == "pix_automatico":
        await enviar_texto_fixo(conversa, f"{nome}_pix_automatico")
        await nucleo.enviar_conteudo(conversa, texto=cobranca["link"])
    else:
        await enviar_texto_fixo(conversa, nome, {"link": cobranca.get("link")})


async def escolher_forma(conversa, botao: str) -> None:
    t = estado.de(conversa)
    t["pagamento"] = {**t.get("pagamento", {}), "forma": FORMAS[botao]}
    t["passo"] = "pagamento.dados_pagador"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "pagamento.dados_pagador" if " " in nome_do_pagador(conversa)
                            else "pagamento.dados_pagador_nome_completo" if estado.para_si(t)
                            else "pagamento.dados_pagador_sem_nome")


def nome_do_pagador(conversa) -> str:
    t = estado.de(conversa)
    return t.get("pagador_nome") or conversa.nome or ""


async def registrar_pagador(conversa, nome_completo: str | None, cpf: str,
                            outra_pessoa_paga: bool = False) -> dict:
    """Gera a mensalidade no Hamilton e entrega o link (ou o Pix Automático: copia e cola e QR)."""
    t = estado.de(conversa)
    forma = (t.get("pagamento") or {}).get("forma")
    if not forma:
        return {"erro": "a forma de pagar ainda não foi escolhida"}
    anotado = t.get("pagador_nome") if t.get("outra_pessoa_paga") else None
    nome = (nome_completo or "").strip() or anotado or (
        "" if outra_pessoa_paga else nome_do_pagador(conversa))
    outra_pessoa_paga = outra_pessoa_paga or nome == anotado
    if " " not in nome:
        return {"erro": "falta o nome completo de quem vai pagar"}
    if not cpf_valido(cpf):
        return {"erro": "CPF inválido: peça para conferir os números"}
    clinica, faixa = clinica_e_faixa(t)
    try:
        entrega = await hamilton.criar_mensalidade(
            str(conversa.id), nome, cpf, forma, clinica, faixa,
            Decimal(estado.valor_da_escolha(t)))
    except hamilton.DadoInvalido as e:
        log.warning("conversa %s: mensalidade recusada (%s)", conversa.id, list(e.erros))
        return {"erro": "o Hamilton recusou os dados: peça para conferir o nome e o CPF"}
    except (hamilton.FalhaAsaas, hamilton.ForaDoAr):
        await nucleo.chamar_coordenadora(conversa, "outro", "o pagamento não pôde ser gerado")
        return {"erro": "não deu para gerar o pagamento agora; a coordenadora foi chamada"}
    t["pagador_nome"], t["outra_pessoa_paga"] = nome, outra_pessoa_paga
    quem_escreve = (conversa.nome or nome).split(" ")[0].casefold()
    if estado.para_si(t) and not outra_pessoa_paga \
            and nome.split(" ")[0].casefold() == quem_escreve:
        # Quem paga é quem faz a terapia: os dados aproveitam o nome completo do pagamento.
        t["pagador_e_paciente"] = True
        conversa.nome = nome[:120]
    else:
        t.pop("pagador_e_paciente", None)
    t["pagamento"] = {"mensalidade": entrega.mensalidade, "forma": forma,
                      "link": entrega.link or entrega.pix_copia_e_cola}
    t["passo"] = "pagamento.link"
    estado.salvar(conversa)
    await entregar(conversa, entrega)
    await agendar_lembrete(conversa)
    await nucleo.cancelar_agendamentos(conversa, "olhar_pagamento")
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(minutes=1), "olhar_pagamento", {})
    return {"enviado": True, "instrucao": "o pagamento já foi enviado: não peça mais nada "
            "e não diga mais nada"}


async def entregar(conversa, entrega) -> None:
    """O link da forma; no Pix Automático, o QR, o copia-e-cola numa bolha só e o texto sem o
    link (A19, D-012)."""
    if entrega.forma == "pix_automatico":
        if entrega.pix_imagem:
            await nucleo.enviar_conteudo(conversa, imagem=entrega.pix_imagem)
        await nucleo.enviar_conteudo(conversa, texto=entrega.pix_copia_e_cola)
        await enviar_texto_fixo(conversa, "pagamento.link_pix_automatico_sem_link")
    else:
        await enviar_texto_fixo(conversa, TEXTO_DO_LINK[entrega.forma], {"link": entrega.link})


async def lembrete(conversa, dados: dict) -> None:
    t = estado.de(conversa)
    if (t.get("passo") != dados.get("passo") or conversa.com_coordenadora or conversa.retomada_em
            or nucleo.esperando_resposta(conversa)
            or conversa.nao_vai_seguir or not estado.janela_aberta(conversa)):
        return
    valor = {"valor": estado.valor_da_escolha(t)}
    if t["passo"] == "pagamento.forma":
        await enviar_texto_fixo(conversa, "pagamento.lembrete_forma", valor)
    elif t["passo"] == "pagamento.link" and t["pagamento"]["forma"] == "pix_automatico":
        await enviar_texto_fixo(conversa, "pagamento.lembrete_link_pix_automatico")
        await nucleo.enviar_conteudo(conversa, texto=t["pagamento"]["link"])
    elif t["passo"] == "pagamento.link":
        await enviar_texto_fixo(conversa, "pagamento.lembrete_link",
                                {"link": t["pagamento"]["link"]})


async def pago(conversa) -> bool:
    mensalidade = (estado.de(conversa).get("pagamento") or {}).get("mensalidade")
    return bool(mensalidade) and (await hamilton.situacao_mensalidade(mensalidade)).pago


async def olhar_pagamento(conversa) -> None:
    """Enquanto há mensalidade gerada e não paga (nem em conferência, que tem a sua), o código
    confere de minuto em minuto na primeira hora e depois a cada 15 minutos, até passar um dia,
    em qualquer etapa da terapia; fora dela (a conversa foi para outro fluxo), para. Com o
    Hamilton fora do ar, conta como não paga, e a próxima tenta de novo."""
    t = estado.de(conversa)
    cobranca = t.get("pagamento") or {}
    if conversa.fluxo != "terapia" or not cobranca.get("mensalidade") or \
            cobranca.get("confirmado") or t.get("comprovante_em_conferencia"):
        return
    try:
        caiu = await pago(conversa)
        cobranca.pop("sem_resposta", None)
    except hamilton.ErroHamilton as erro:
        log.warning("conversa %s: pagamento não conferido (%s)", conversa.id, erro.status)
        caiu, cobranca["sem_resposta"] = False, True
    if caiu:
        await confirmar(conversa)
        return
    inicio = t.setdefault("pagamento", {}).setdefault("olhando_desde", nucleo.agora().isoformat())
    decorrido = nucleo.agora() - datetime.fromisoformat(inicio)
    estado.salvar(conversa)
    if decorrido < timedelta(days=1):
        passo = timedelta(minutes=1 if decorrido < timedelta(hours=1) else 15)
        await nucleo.agendar(conversa, nucleo.agora() + passo, "olhar_pagamento", {})


async def confirmar(conversa) -> None:
    """O pagamento caiu: a reserva da faixa sai, e a venda segue para os dados. Com a janela
    fechada, o aviso vai pelo modelo `pagamento_recebido`; sem ele aprovado (decisão 17), a
    coordenadora é avisada na hora, porque a pessoa pagou e não tem como saber."""
    t = estado.de(conversa)
    t["pagamento"]["confirmado"] = True
    estado.salvar(conversa)
    await faixas.sair(conversa.id)
    for tipo in ("lembrete_pagamento", "espera_pagamento"):
        await nucleo.cancelar_agendamentos(conversa, tipo)
    await nucleo.registrar_evento(conversa, "pagamento", {"forma": t["pagamento"]["forma"]})
    if t.get("comprovante_em_conferencia"):
        return
    t["passo"] = None
    estado.salvar(conversa)
    if estado.janela_aberta(conversa) or (
            presencial.de(t).get("escolhido") and dados_completos(t)):
        await seguir(conversa, recebido=True)
        return
    t["passo"] = "pagamento.recebido"
    estado.salvar(conversa)
    if not await nucleo.enviar_modelo_meta(conversa.telefone, "pagamento_recebido",
                                           [estado.primeiro_nome(conversa)]):
        await nucleo.chamar_coordenadora(conversa, "pagou_e_nao_terminou")
        return
    await agendar_sem_resposta(conversa)


async def conferir_pagamento(conversa, ja_paciente: bool = False) -> dict:
    """A pessoa diz que pagou: caiu, segue; não caiu, `comprovante.em_conferencia`, a venda
    segue para os dados, e o código confere de novo em 15 minutos."""
    t = estado.de(conversa)
    if not (t.get("pagamento") or {}).get("mensalidade"):
        return {"pago": False, "erro": "ainda não há pagamento gerado nesta conversa"}
    if t["pagamento"].get("confirmado"):
        return {"pago": True}
    if await pago(conversa):
        await confirmar(conversa)
        return {"pago": True}
    t["comprovante_em_conferencia"] = True
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "comprovante.em_conferencia_paciente" if ja_paciente
                            else "comprovante.em_conferencia")
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(
        minutes=nucleo.valor("reconferencia_pagamento_minutos")), "reconferir_pagamento", {})
    if not ja_paciente:
        await seguir(conversa)
    return {"pago": False}


async def seguir(conversa, recebido: bool = False) -> None:
    """Depois do pagamento (ou do comprovante): os dados que faltam e o horário. Quem pediu
    presencial passa por aqui também antes de pagar, até o pedido chegar à coordenadora."""
    t = estado.de(conversa)
    if t.get("horario"):
        return
    presencial.de(t).pop("antes", None)
    if not dados_completos(t):
        await pedir_dados(conversa, recebido)
    elif presencial.de(t).get("escolhido"):
        await presencial.marcar(conversa)
    elif presencial.esperando(t):
        await presencial.entrar_na_fila(conversa)
    else:
        await horario.oferecer(conversa)
        await agendar_sem_resposta(conversa)


async def reconferir(conversa) -> None:
    t = estado.de(conversa)
    if (t.get("pagamento") or {}).get("confirmado"):
        return
    try:
        caiu = await pago(conversa)
    except hamilton.ErroHamilton:
        caiu = False  # sem resposta do Hamilton, a coordenadora confere
    if caiu:
        t["pagamento"]["confirmado"] = True
        estado.salvar(conversa)
        await faixas.sair(conversa.id)
        return
    await nucleo.chamar_coordenadora(conversa, "pagamento_nao_aparece")


# ---------------------------------------------------------------- dados

ANOTADO = {"registrado": True, "instrucao": "confirme em meia frase e retome a pergunta que estava "
           "pendente, sem repetir o texto pronto"}


def falta_o_nome(t: dict) -> bool:
    """Uma palavra só não é nome completo, a não ser que a pessoa tenha respondido assim duas
    vezes ao pedido dele (`so_um_nome`)."""
    d = t.get("dados") or {}
    palavras = (d.get("nome_completo") or "").split()
    return not palavras or len(palavras) == 1 and len(d.get("so_um_nome", [])) < 2


def aproveitar_nome(conversa) -> None:
    """O nome completo que a conversa já tem não é pedido de novo: o do pagamento ou o de quem
    escreve, para si; o que a identificação registrou, para outra pessoa."""
    t = estado.de(conversa)
    if not falta_o_nome(t):
        return
    conhecidos = [t.get("pagador_nome") if t.get("pagador_e_paciente") else None, conversa.nome] \
        if estado.para_si(t) else [(t.get("paciente") or {}).get("nome")]
    if nome := next((n for n in conhecidos if n and " " in n), None):
        t.setdefault("dados", {})["nome_completo"] = nome
        estado.salvar(conversa)


def faltam_dados(conversa) -> bool:
    """Pago, sem horário e com dados por pedir: nem lista nem marcação. Na troca, a ficha já
    existe."""
    t = estado.de(conversa)
    if t.get("troca") or t.get("horario") or not pagou(conversa):
        return False
    aproveitar_nome(conversa)
    return not dados_completos(t)


async def voltar_aos_dados(conversa) -> None:
    """Com os dados completos, a lista sai de novo, no lugar da pergunta de antes (`volta`)."""
    estado.de(conversa).pop("volta", None)
    await pedir_dados(conversa)


async def guardar_os_dias(conversa) -> dict:
    """Os dias vieram antes dos dados: ficam anotados, e a conversa volta à pergunta dos dados."""
    t = estado.de(conversa)
    if (t.get("passo") or "").startswith("dados."):
        t.pop("volta", None)
        return {**ANOTADO, "horarios": "a lista sai sozinha quando os dados estiverem completos"}
    await voltar_aos_dados(conversa)
    return {"registrado": True}


def dados_completos(t: dict) -> bool:
    d = t.get("dados") or {}
    if falta_o_nome(t) or estado.idade_paciente(t) is None:
        return False
    if estado.menor(t):
        return bool(d.get("responsavel_nome"))
    return estado.para_si(t) or t.get("quem_chama") == "quem_marcou" \
        or bool(t.get("quem_chama") and d.get("whatsapp_paciente"))


# O que falta: o pedido e o que também diz que o pagamento caiu.
PEDIDO_DOS_DADOS = {
    "nome_e_idade": ("dados.abertura_nome_e_idade", "dados.pago_nome_e_idade"),
    "so_nome": ("dados.abertura_so_nome", "dados.pago_nome"),
    "idade": ("dados.abertura", "dados.pago_idade"),
    "so_nome_dela": ("dados.abertura_outra_pessoa_so_nome", "dados.pago_outra_pessoa_so_nome")}


async def pedir_dados(conversa, recebido: bool = False) -> None:
    """Etapa 10: só o que falta. `recebido`: a confirmação do pagamento é dita uma vez, aqui."""
    t = estado.de(conversa)
    await nucleo.mudar_etapa(conversa, "dados")
    aproveitar_nome(conversa)
    sem_nome, sem_idade = falta_o_nome(t), estado.idade_paciente(t) is None
    if not sem_nome and not sem_idade:
        await pedir_o_resto(conversa)
        return
    if estado.para_si(t):
        falta = "nome_e_idade" if sem_nome and sem_idade else "so_nome" if sem_nome else "idade"
        nome = PEDIDO_DOS_DADOS[falta][recebido]
    elif not sem_idade:
        nome = PEDIDO_DOS_DADOS["so_nome_dela"][recebido]
    else:
        nome = "dados.pago_outra_pessoa" if recebido and sem_nome else "dados.abertura_outra_pessoa"
    t["passo"] = "dados.abertura"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, nome)
    await agendar_sem_resposta(conversa)


async def registrar_dados(conversa, args: dict) -> dict:
    """Ditos antes da hora (a venda ainda está no pagamento) ou corrigidos depois de completos, os
    dados só ficam anotados: a pergunta pendente continua. O primeiro nome sozinho não apaga o nome
    completo que a conversa já tem."""
    t = estado.de(conversa)
    dados = t.setdefault("dados", {})
    args = dict(args)
    ja_completos = dados_completos(t) and t.get("passo") != "dados.resumo"
    if args.get("para_quem"):
        t["para_quem"] = args["para_quem"]
        if not estado.para_si(t) and conversa.nome == dados.get("nome_completo"):
            conversa.nome = None  # o nome dado era o do paciente, não o de quem escreve
    if args.get("nome_completo") and not pagou(conversa) and (
            args.get("outra_pessoa_paga")
            or not estado.para_si(t) and t.get("passo") == "pagamento.dados_pagador"):
        t["pagador_nome"], t["outra_pessoa_paga"] = args.pop("nome_completo"), True
    if len((args.get("nome_completo") or "").split()) == 1:
        # a idade nova na mesma chamada: a pessoa respondeu à idade, e o modelo só repetiu o nome
        if t.get("passo") == "dados.abertura" and \
                args.get("idade") in (None, estado.idade_paciente(t)):
            respostas = dados.setdefault("so_um_nome", [])
            if (esta := str(conversa.ultima_mensagem_pessoa)) not in respostas:
                respostas.append(esta)
        aproveitar_nome(conversa)
        completo = (dados.get("nome_completo") or "").split()
        if len(completo) > 1 and completo[0].lower() == args["nome_completo"].strip().lower():
            args.pop("nome_completo")
    for campo in ("nome_completo", "idade", "genero", "whatsapp_paciente", "responsavel_nome"):
        if args.get(campo) not in (None, ""):
            dados[campo] = args[campo]
    if estado.para_si(t) and dados.get("nome_completo"):
        conversa.nome = dados["nome_completo"][:120]
    estado.salvar(conversa)
    if not pagou(conversa) and not presencial.esperando(t):
        return ANOTADO
    falta = ["o nome completo (com sobrenome; se a pessoa disser que é só esse, registre de novo o "
             "mesmo nome)"] if falta_o_nome(t) else []
    if estado.idade_paciente(t) is None:
        falta.append("a idade")
    if falta:
        return {"registrado": True, "falta": " e ".join(falta) + " de quem vai fazer a terapia"}
    if dados_completos(t) and (ja_completos or "volta" in t):
        t["passo"] = t.pop("volta", t.get("passo"))
        return ANOTADO
    if ja_completos:
        t["volta"] = t.get("passo")
    await pedir_o_resto(conversa)
    return {"registrado": True}


async def pedir_o_resto(conversa) -> None:
    """Com o nome e a idade: o responsável pelo menor ou quem o terapeuta chama; com tudo, a venda
    segue."""
    t = estado.de(conversa)
    if dados_completos(t):
        t.pop("volta", None)
        await seguir(conversa)
        return
    if estado.menor(t):
        t["passo"] = "dados.responsavel"
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "dados.responsavel" if estado.para_si(t)
                                else "dados.responsavel_outra_pessoa")
    elif not t.get("quem_chama"):
        await perguntar_quem_chama(conversa)
    else:
        t["passo"] = "dados.whatsapp_paciente"
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "dados.whatsapp_paciente")
    if not t.get("horario"):
        await agendar_sem_resposta(conversa)


async def perguntar_quem_chama(conversa) -> None:
    t = estado.de(conversa)
    t["passo"] = "dados.quem_chama"
    estado.salvar(conversa)
    primeiro = estado.paciente(t)
    if len(f"Chamar {primeiro}") > 20:
        await enviar_texto_fixo(conversa, "dados.quem_chama_chamar_direto")
    else:
        await enviar_texto_fixo(conversa, "dados.quem_chama", {"paciente": primeiro})


async def escolher_quem_chama(conversa, botao: str) -> None:
    t = estado.de(conversa)
    t["quem_chama"] = "quem_marcou" if botao == "Falar comigo" else "paciente"
    estado.salvar(conversa)
    await pedir_o_resto(conversa)


async def agendar_sem_resposta(conversa) -> None:
    """Pagou e não terminou: um lembrete pela regra das 23 horas; 24 horas depois dele (ou do
    `pagamento_recebido`, ou de agora, quando a hora do lembrete já passou), pendência da
    coordenadora."""
    t = estado.de(conversa)
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    lembrete = nucleo.regra_das_23_horas(conversa.ultima_mensagem_pessoa or nucleo.agora())
    if t.get("passo") == "pagamento.recebido" or lembrete <= nucleo.agora():
        await agendar_pendencia(conversa)
        return
    await nucleo.agendar(conversa, lembrete, "pagou_e_parou",
                         {"passo": t.get("passo"), "fase": "lembrete"})


async def agendar_pendencia(conversa) -> None:
    if pagou(conversa):
        await nucleo.agendar(conversa, nucleo.agora() + timedelta(hours=24), "pagou_e_parou",
                             {"passo": estado.de(conversa).get("passo"), "fase": "coordenadora"})


async def pagou_e_parou(conversa, dados: dict) -> None:
    t = estado.de(conversa)
    if t.get("passo") != dados["passo"] or conversa.com_coordenadora:
        return
    if dados["fase"] == "coordenadora":
        motivo, marcadores = variante.de(conversa).motivo_parou(conversa)
        await nucleo.chamar_coordenadora(conversa, motivo, marcadores=marcadores)
        return
    # quem espera a coordenadora recebe, na mesma hora, o lembrete geral
    if estado.janela_aberta(conversa) and not nucleo.esperando_resposta(conversa):
        para_si = estado.para_si(t)
        nome = {"dados.abertura": "dados.lembrete", "dados.responsavel": "dados.lembrete",
                "dados.quem_chama": "dados.lembrete", "dados.whatsapp_paciente": "dados.lembrete",
                "horario.disponibilidade": "horario.lembrete_disponibilidade",
                "horario.lista": "horario.lembrete_lista"}.get(t.get("passo"))
        if nome:
            pendente = conversa.pergunta_pendente
            await enviar_texto_fixo(conversa, nome if para_si or nome == "horario.lembrete_lista"
                                    else f"{nome}_outra_pessoa")
            if nome == "horario.lembrete_lista":
                await horario.reenviar_lista(conversa)
            elif nome == "dados.lembrete" and pendente:
                conversa.pergunta_pendente = pendente
                await nucleo.repetir_pergunta(conversa)
    await agendar_pendencia(conversa)
