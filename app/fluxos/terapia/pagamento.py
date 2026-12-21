"""Pagamento e dados (terapia, etapas 9 e 10). A cobrança passa sempre pelo Hamilton
(`docs/asaas.md`); o CPF nunca vai para log; no estado, só do pagamento até a pessoa confirmar o resumo dos dados."""

import logging
from datetime import datetime, time, timedelta
from decimal import Decimal

from app.adaptadores.hamilton import api as hamilton
from app.fluxos.terapia import estado, faixas, horario
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

FORMAS = {"Pix Automático": "pix_automatico", "Pix todo mês": "pix_mes", "Cartão": "cartao"}
TEXTO_DO_LINK = {"pix_mes": "pagamento.link_pix_mes", "cartao": "pagamento.link_cartao"}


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
    """A mensagem do pagamento, depois de qualquer escolha que leva a ele. False quando a vez
    passa ao modelo (quem só pode começar mais adiante)."""
    t = estado.de(conversa)
    idade = estado.idade_paciente(t)
    if idade is not None and idade < 11:
        await nucleo.chamar_coordenadora(conversa, "menor_11", marcadores={"idade": idade})
        return True
    if await estado.desviar_para_depois(conversa):
        return False
    t["passo"] = "pagamento.forma"
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "retomada_venda")
    await nucleo.mudar_etapa(conversa, "pagamento")
    await enviar_texto_fixo(conversa, "pagamento.valor", {"valor": estado.valor_da_escolha(t)})
    if t.get("reserva_ate") and t.get("faixa"):
        dia = "amanhã" if t["reserva_ate"][:10] > nucleo.agora().date().isoformat() else "hoje"
        await enviar_texto_fixo(conversa, "pagamento.reserva_faixa", {"amanhã | hoje": dia})
    await enviar_texto_fixo(conversa, "pagamento.forma")
    await agendar_lembrete(conversa)
    return True


async def escolher_forma(conversa, botao: str) -> None:
    t = estado.de(conversa)
    t["pagamento"] = {**t.get("pagamento", {}), "forma": FORMAS[botao]}
    t["passo"] = "pagamento.dados_pagador"
    estado.salvar(conversa)
    nome = t.get("pagador_nome") or (conversa.nome if conversa.nome and " " in conversa.nome
                                     else None)
    await enviar_texto_fixo(conversa, "pagamento.dados_pagador" if nome
                            else "pagamento.dados_pagador_sobrenome" if conversa.nome
                            else "pagamento.dados_pagador_sem_nome")


def _cpf_por_extenso(cpf: str) -> str:
    d = "".join(c for c in cpf if c.isdigit())
    return f"{d[:3]}.{d[3:6]}.{d[6:9]}-{d[9:]}"


def esquecer_cpf(conversa) -> None:
    """O CPF sai do estado quando a pessoa confirma o resumo dos dados (A18: ele fica no Hamilton
    e no Asaas; na Sofia, só pelo tempo de conferir)."""
    t = estado.de(conversa)
    if t.pop("cpf_resumo", None):
        estado.salvar(conversa)


async def registrar_pagador(conversa, nome_completo: str | None, cpf: str) -> dict:
    """Gera a mensalidade no Hamilton e entrega o link (ou o Pix Automático: copia e cola e QR)."""
    t = estado.de(conversa)
    forma = (t.get("pagamento") or {}).get("forma")
    if not forma:
        return {"erro": "a forma de pagar ainda não foi escolhida"}
    nome = (nome_completo or "").strip() or t.get("pagador_nome") or conversa.nome or ""
    if " " not in nome:
        return {"erro": "falta o nome completo de quem vai pagar"}
    if not cpf_valido(cpf):
        return {"erro": "CPF inválido: peça para conferir os números"}
    if t.get("faixa") and not await faixas.reserva_valida(conversa.id):
        return {"erro": "a reserva da faixa venceu", "instrucao": "não diga nada: o sistema "
                "confere a vaga de novo"}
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
    t["pagador_nome"] = nome
    quem_escreve = estado.primeiro_nome(conversa).casefold()
    if estado.para_si(t) and quem_escreve and nome.split(" ")[0].casefold() == quem_escreve:
        # Quem paga é quem faz a terapia: os dados aproveitam o nome completo do pagamento, e o
        # resumo dos dados confere o CPF por extenso (esquecido quando ela confirma o resumo).
        t["pagador_e_paciente"] = True
        t["cpf_resumo"] = _cpf_por_extenso(cpf)
    else:
        t.pop("pagador_e_paciente", None)
        t.pop("cpf_resumo", None)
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


async def olhar_pagamento(conversa, seguir) -> None:
    """Enquanto há mensalidade gerada e não paga (nem em conferência, que tem a sua), o código
    confere de minuto em minuto na primeira hora e depois a cada 15 minutos, até passar um dia,
    em qualquer etapa da terapia; fora dela (a conversa foi para outro fluxo), para."""
    t = estado.de(conversa)
    cobranca = t.get("pagamento") or {}
    if conversa.fluxo != "terapia" or not cobranca.get("mensalidade") or \
            cobranca.get("confirmado") or t.get("comprovante_em_conferencia"):
        return
    if await pago(conversa):
        await confirmar(conversa, seguir)
        return
    inicio = t.setdefault("pagamento", {}).setdefault("olhando_desde", nucleo.agora().isoformat())
    decorrido = nucleo.agora() - datetime.fromisoformat(inicio)
    estado.salvar(conversa)
    if decorrido < timedelta(days=1):
        passo = timedelta(minutes=1 if decorrido < timedelta(hours=1) else 15)
        await nucleo.agendar(conversa, nucleo.agora() + passo, "olhar_pagamento", {})


async def confirmar(conversa, seguir) -> None:
    """O pagamento caiu: a reserva da faixa sai, e a venda segue para os dados. Com a janela
    fechada, o aviso vai pelo modelo `pagamento_recebido`; sem ele aprovado (decisão 17), a
    coordenadora é avisada na hora, porque a pessoa pagou e não tem como saber."""
    t = estado.de(conversa)
    t["pagamento"]["confirmado"] = True
    t["passo"] = None
    estado.salvar(conversa)
    await faixas.sair(conversa.id)
    await nucleo.cancelar_agendamentos(conversa, "lembrete_pagamento")
    await nucleo.registrar_evento(conversa, "pagamento", {"forma": t["pagamento"]["forma"]})
    if t.get("comprovante_em_conferencia"):
        return
    if estado.janela_aberta(conversa):
        await seguir(conversa)
        return
    t["passo"] = "pagamento.recebido"
    estado.salvar(conversa)
    if not await nucleo.enviar_modelo_meta(conversa.telefone, "pagamento_recebido",
                                           [estado.primeiro_nome(conversa)]):
        await nucleo.chamar_coordenadora(conversa, "pagou_e_nao_terminou")
        return
    await agendar_sem_resposta(conversa)


async def conferir_pagamento(conversa, seguir, ja_paciente: bool = False) -> dict:
    """A pessoa diz que pagou: caiu, segue; não caiu, `comprovante.em_conferencia`, a venda
    segue para os dados, e o código confere de novo em 15 minutos."""
    t = estado.de(conversa)
    if not (t.get("pagamento") or {}).get("mensalidade"):
        return {"pago": False, "erro": "ainda não há pagamento gerado nesta conversa"}
    if await pago(conversa):
        await confirmar(conversa, seguir)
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


async def reconferir(conversa) -> None:
    t = estado.de(conversa)
    if (t.get("pagamento") or {}).get("confirmado"):
        return
    if await pago(conversa):
        t["pagamento"]["confirmado"] = True
        estado.salvar(conversa)
        await faixas.sair(conversa.id)
        return
    await nucleo.chamar_coordenadora(conversa, "pagamento_nao_aparece")


# ---------------------------------------------------------------- dados

async def pedir_dados(conversa) -> None:
    """Etapa 10: a confirmação do pagamento é dita uma vez, aqui; depois, só o que falta."""
    t = estado.de(conversa)
    await nucleo.mudar_etapa(conversa, "dados")
    dados = t.setdefault("dados", {})
    if estado.para_si(t):
        nome_completo = dados.get("nome_completo") or (t.get("pagador_nome")
                                                       if t.get("pagador_e_paciente") else None)
        if nome_completo or (conversa.nome and " " in conversa.nome):
            dados.setdefault("nome_completo", nome_completo or conversa.nome)
            if estado.idade_paciente(t) is not None:
                dados.setdefault("idade", estado.idade_paciente(t))
                await mandar_resumo(conversa)
                await agendar_sem_resposta(conversa)
                return
            nome = "dados.abertura"
        elif estado.idade_paciente(t) is not None:
            nome = "dados.abertura_so_nome"
        else:
            nome = "dados.abertura_nome_e_idade"
    else:
        nome = "dados.abertura_outra_pessoa_so_nome" if estado.idade_paciente(t) is not None \
            else "dados.abertura_outra_pessoa"
    t["passo"] = "dados.abertura"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, nome)
    await agendar_sem_resposta(conversa)


async def registrar_dados(conversa, args: dict) -> dict:
    t = estado.de(conversa)
    dados = t.setdefault("dados", {})
    for campo in ("nome_completo", "idade", "genero", "whatsapp_paciente"):
        if args.get(campo) not in (None, ""):
            dados[campo] = args[campo]
    estado.salvar(conversa)
    if estado.para_si(t) and estado.menor(t):
        return {"registrado": True, "instrucao": "É menor de idade procurando para si: peça que o "
                "responsável entre em contato e chame a coordenadora (motivo outro). Não siga."}
    if not dados.get("nome_completo") or estado.idade_paciente(t) is None:
        return {"registrado": True, "falta": "nome completo e idade"}
    if not estado.para_si(t) and not estado.menor(t) and not t.get("quem_chama"):
        await perguntar_quem_chama(conversa)
        return {"registrado": True}
    if t.get("quem_chama") == "paciente" and not dados.get("whatsapp_paciente"):
        t["passo"] = "dados.whatsapp_paciente"
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "dados.whatsapp_paciente")
        return {"registrado": True}
    await mandar_resumo(conversa)
    return {"registrado": True}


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
    await registrar_dados(conversa, {})


async def mandar_resumo(conversa) -> None:
    t = estado.de(conversa)
    d = t["dados"]
    # A idade pode ter vindo na identificação (fica em `paciente`) e não ser repetida nos dados.
    marc = {"nome completo": d["nome_completo"], "idade": estado.idade_paciente(t)}
    if estado.para_si(t) and t.get("cpf_resumo"):
        nome = "dados.resumo_com_cpf"
        marc["cpf"] = t["cpf_resumo"]
    elif estado.para_si(t):
        nome = "dados.resumo"
    elif t.get("quem_chama") == "paciente":
        nome = "dados.resumo_outra_pessoa_chama_paciente"
        marc |= {"primeiro nome": d["nome_completo"].split(" ")[0],
                 "WhatsApp do paciente": d["whatsapp_paciente"]}
    else:
        nome = "dados.resumo_outra_pessoa_fala_com_quem_marcou"
    t["passo"] = "dados.resumo"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, nome, marc)


async def agendar_sem_resposta(conversa) -> None:
    """Pagou e não terminou: um lembrete pela regra das 23 horas; 24 horas depois dele (ou do
    `pagamento_recebido`, ou de agora, quando a hora do lembrete já passou), pendência da
    coordenadora."""
    t = estado.de(conversa)
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    lembrete = nucleo.regra_das_23_horas(conversa.ultima_mensagem_pessoa or nucleo.agora())
    if t.get("passo") == "pagamento.recebido" or lembrete <= nucleo.agora():
        await nucleo.agendar(conversa, nucleo.agora() + timedelta(hours=24), "pagou_e_parou",
                             {"passo": t.get("passo"), "fase": "coordenadora"})
        return
    await nucleo.agendar(conversa, lembrete, "pagou_e_parou",
                         {"passo": t.get("passo"), "fase": "lembrete"})


async def pagou_e_parou(conversa, dados: dict) -> None:
    t = estado.de(conversa)
    if t.get("passo") != dados["passo"] or conversa.com_coordenadora:
        return
    if dados["fase"] == "coordenadora":
        await nucleo.chamar_coordenadora(conversa, "pagou_e_nao_terminou")
        return
    if estado.janela_aberta(conversa):
        para_si = estado.para_si(t)
        nome = {"dados.abertura": "dados.lembrete", "dados.resumo": "dados.lembrete",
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
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(hours=24), "pagou_e_parou",
                         {"passo": t.get("passo"), "fase": "coordenadora"})
