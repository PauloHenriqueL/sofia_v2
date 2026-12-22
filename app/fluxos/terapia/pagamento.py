"""Pagamento e dados (terapia, etapas 9 e 10). A cobrança passa sempre pelo Hamilton
(`docs/asaas.md`); o CPF nunca vai para log nem para o estado. Os dados e o horário vêm antes do
pagamento (decisão 39)."""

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
# Quanto tempo parada, com o horário reservado, até a Sofia falar do prazo e do que falta.
ESPERA = timedelta(minutes=15)
TEXTO_DA_ESPERA = {"pagamento.forma": "pagamento.espera_forma",
                   "pagamento.dados_pagador": "pagamento.espera_cpf",
                   "pagamento.link": "pagamento.espera_link"}
LEMBRETES = {"dados.abertura": "dados.lembrete", "dados.resumo": "dados.lembrete",
             "dados.responsavel": "dados.lembrete",
             "dados.quem_chama": "dados.lembrete", "dados.whatsapp_paciente": "dados.lembrete",
             "horario.disponibilidade": "horario.lembrete_disponibilidade",
             "horario.lista": "horario.lembrete_lista"}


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


def amanha_ou_hoje(ate: str) -> dict:
    """O dia em que a reserva vence, dito hoje."""
    return {"amanhã | hoje": "amanhã" if ate[:10] > nucleo.agora().date().isoformat() else "hoje"}


async def agendar_lembrete(conversa) -> None:
    """Um só, pela regra das 23 horas, no máximo às 18h do dia em que a reserva vence.
    O que já passou (a última mensagem da pessoa é antiga) não sai."""
    t = estado.de(conversa)
    await nucleo.cancelar_agendamentos(conversa, "lembrete_pagamento")
    quando = nucleo.regra_das_23_horas(conversa.ultima_mensagem_pessoa or nucleo.agora())
    if t.get("guardado"):
        limite = nucleo.no_dia(datetime.fromisoformat(t["guardado"]["ate"]).date(), time(18))
        quando = min(quando, limite)
    if quando > nucleo.agora():
        await nucleo.agendar(conversa, quando, "lembrete_pagamento", {})


async def comecar(conversa) -> bool:
    """Depois da escolha, o que ainda falta: os dados, o horário e o pagamento, nesta ordem. False
    quando a vez passa ao modelo (quem só pode começar mais adiante)."""
    t = estado.de(conversa)
    if not pagou(conversa) and await estado.desviar_para_depois(conversa):
        return False
    await nucleo.cancelar_agendamentos(conversa, "retomada_venda")
    if not t.get("dados_conferidos"):
        await pedir_dados(conversa)
    elif t.get("quer_presencial"):
        t["passo"] = conversa.pergunta_pendente = None
        await presencial.pedir(conversa)
    elif presencial.esperando(t):
        await presencial.entrar_na_fila(conversa)
    elif t.get("guardado") or t.get("guardado_vencido"):
        if t.get("guardado") or await horario.guardar_de_novo(conversa):
            await cobrar(conversa)
        else:
            await escolher_outro(conversa, "horario.preenchido")
    else:
        await horario.perguntar_disponibilidade(conversa)
        await agendar_sem_resposta(conversa)
    return True


async def escolher_outro(conversa, nome: str, marcadores: dict | None = None) -> None:
    """O horário se perdeu: a pessoa diz outros dias. Os do presencial vão à coordenadora."""
    if presencial.esperando(estado.de(conversa)):
        await presencial.voltar_a_fila(conversa, nome, marcadores)
        return
    await horario.perguntar_dias(conversa, nome, marcadores)
    await agendar_sem_resposta(conversa)


async def cobrar(conversa) -> None:
    """A mensagem do pagamento, logo depois da reserva do horário. Quem já tem o link recebe só
    ele, de novo."""
    t = estado.de(conversa)
    t["passo"] = "pagamento.link" if (t.get("pagamento") or {}).get("link") else "pagamento.forma"
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "pagou_e_parou")
    await nucleo.mudar_etapa(conversa, "pagamento")
    if t["passo"] == "pagamento.link":
        await falar_do_prazo(conversa)
        await olhar_daqui_a_pouco(conversa)
    else:
        await enviar_texto_fixo(conversa, "pagamento.valor", {"valor": estado.valor_da_escolha(t)})
        await enviar_texto_fixo(conversa, "pagamento.forma")
        await nucleo.cancelar_agendamentos(conversa, "espera_pagamento")
        await nucleo.agendar(conversa, nucleo.agora() + ESPERA, "espera_pagamento", {})
    await agendar_lembrete(conversa)


def parada_no_pagamento(conversa) -> bool:
    """Com o horário reservado e sem pagar, e a Sofia pode escrever."""
    t = estado.de(conversa)
    return bool(t.get("guardado") and conversa.etapa == "pagamento"
                and t.get("passo") in TEXTO_DA_ESPERA and not conversa.com_coordenadora
                and not conversa.retomada_em and not conversa.nao_vai_seguir
                and estado.janela_aberta(conversa))


async def espera(conversa) -> None:
    """15 minutos parada depois da reserva, sem pagar: uma vez por reserva. Se ela escreveu nesse
    meio-tempo, o relógio recomeça."""
    if not parada_no_pagamento(conversa) or \
            estado.de(conversa)["guardado"].get("falou_do_prazo"):
        return
    fim = conversa.ultima_mensagem_pessoa + ESPERA
    if fim > nucleo.agora():
        await nucleo.agendar(conversa, fim, "espera_pagamento", {})
        return
    await falar_do_prazo(conversa)


async def falar_do_prazo(conversa) -> None:
    t = estado.de(conversa)
    t["guardado"]["falou_do_prazo"] = True
    estado.salvar(conversa)
    await mandar_com_o_link(conversa, TEXTO_DA_ESPERA[t["passo"]])


async def mandar_com_o_link(conversa, nome: str) -> None:
    """Um texto sobre o horário reservado, com o link quando ele já existe. O Pix Automático não
    tem link: a versão dele, seguida do copia-e-cola."""
    t = estado.de(conversa)
    o, cobranca = t["guardado"], t.get("pagamento") or {}
    marc = {**horario.marcadores(t, o), **amanha_ou_hoje(o["ate"]),
            "link": cobranca.get("link")}
    pix = t["passo"] == "pagamento.link" and cobranca["forma"] == "pix_automatico"
    await enviar_texto_fixo(conversa, f"{nome}_pix_automatico" if pix else nome, marc)
    if pix:
        await nucleo.enviar_conteudo(conversa, texto=cobranca["link"])


async def escolher_forma(conversa, botao: str) -> None:
    t = estado.de(conversa)
    t["pagamento"] = {**t.get("pagamento", {}), "forma": FORMAS[botao], "link": None}
    t["passo"] = "pagamento.dados_pagador"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "pagamento.dados_pagador" if " " in nome_do_pagador(conversa)
                            else "pagamento.dados_pagador_sobrenome" if nome_do_pagador(conversa)
                            else "pagamento.dados_pagador_sem_nome")


def nome_do_pagador(conversa) -> str:
    """Quem já pagou antes ou, quando a terapia é para si, quem escreve. Pelo menor e por outra
    pessoa, o nome de quem vai pagar é perguntado."""
    t = estado.de(conversa)
    proprio = conversa.nome if estado.para_si(t) and not estado.menor(t) else None
    return t.get("pagador_nome") or proprio or ""


async def registrar_pagador(conversa, nome_completo: str | None, cpf: str) -> dict:
    """Gera a mensalidade no Hamilton e entrega o link (ou o Pix Automático: copia e cola e QR)."""
    t = estado.de(conversa)
    forma = (t.get("pagamento") or {}).get("forma")
    if not forma:
        return {"erro": "a forma de pagar ainda não foi escolhida"}
    nome = (nome_completo or "").strip() or nome_do_pagador(conversa)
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
        # Quem paga é quem faz a terapia: os dados aproveitam o nome completo do pagamento.
        t["pagador_e_paciente"] = True
        if " " not in (t.get("dados") or {}).get("nome_completo", " "):
            t["dados"]["nome_completo"] = conversa.nome = nome
    else:
        t.pop("pagador_e_paciente", None)
    t["pagamento"] = {"mensalidade": entrega.mensalidade, "forma": forma,
                      "link": entrega.link or entrega.pix_copia_e_cola}
    t["passo"] = "pagamento.link"
    estado.salvar(conversa)
    await entregar(conversa, entrega)
    await agendar_lembrete(conversa)
    await olhar_daqui_a_pouco(conversa)
    return {"enviado": True, "instrucao": "o pagamento já foi enviado: não peça mais nada "
            "e não diga mais nada"}


async def olhar_daqui_a_pouco(conversa) -> None:
    estado.de(conversa)["pagamento"].pop("olhando_desde", None)
    await nucleo.cancelar_agendamentos(conversa, "olhar_pagamento")
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(minutes=1), "olhar_pagamento", {})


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


async def lembrete(conversa) -> None:
    """No dia seguinte: o link ou, para quem parou antes dele, a forma de pagar."""
    t = estado.de(conversa)
    if not parada_no_pagamento(conversa):
        return
    if t["passo"] == "pagamento.link":
        await mandar_com_o_link(conversa, "pagamento.lembrete_link")
        return
    t["passo"] = "pagamento.forma"
    estado.salvar(conversa)
    await mandar_com_o_link(conversa, "pagamento.lembrete_forma")


async def pago(conversa) -> bool:
    mensalidade = (estado.de(conversa).get("pagamento") or {}).get("mensalidade")
    return bool(mensalidade) and (await hamilton.situacao_mensalidade(mensalidade)).pago


async def confirmar_se_caiu(conversa, seguir) -> bool:
    """Com o Hamilton fora do ar, a próxima conferência tenta de novo."""
    try:
        if not await pago(conversa):
            return False
        await confirmar(conversa, seguir)
    except hamilton.ErroHamilton as erro:
        log.warning("conversa %s: pagamento não conferido (%s)", conversa.id, erro.status)
        return False
    return True


async def olhar_pagamento(conversa, seguir) -> None:
    """Confere a mensalidade gerada e não paga (a em conferência tem a sua) de minuto em minuto na
    primeira hora, a cada 15 minutos até a reserva do horário acabar e de hora em hora até uma
    semana. Fora da terapia, para."""
    t = estado.de(conversa)
    cobranca = t.get("pagamento") or {}
    if conversa.fluxo != "terapia" or not cobranca.get("mensalidade") or \
            cobranca.get("confirmado") or t.get("comprovante_em_conferencia"):
        return
    if await confirmar_se_caiu(conversa, seguir):
        return
    inicio = t.setdefault("pagamento", {}).setdefault("olhando_desde", nucleo.agora().isoformat())
    decorrido = nucleo.agora() - datetime.fromisoformat(inicio)
    estado.salvar(conversa)
    if decorrido < timedelta(days=7):
        passo = timedelta(minutes=1 if decorrido < timedelta(hours=1)
                          else 15 if decorrido < timedelta(days=2) else 60)
        await nucleo.agendar(conversa, nucleo.agora() + passo, "olhar_pagamento", {})


async def confirmar(conversa, seguir) -> None:
    """O horário reservado é marcado, a reserva da faixa sai, e a venda segue. Com a janela fechada,
    o aviso vai pelo modelo `pagamento_recebido_horario`; sem ele aprovado (decisão 17), a
    coordenadora é avisada, porque a pessoa pagou e não tem como saber."""
    t = estado.de(conversa)
    await marcar_reservado(conversa, True)
    t["pagamento"]["confirmado"] = True
    t["passo"] = None
    estado.salvar(conversa)
    await faixas.sair(conversa.id)
    for tipo in ("lembrete_pagamento", "espera_pagamento"):
        await nucleo.cancelar_agendamentos(conversa, tipo)
    await nucleo.registrar_evento(conversa, "pagamento", {"forma": t["pagamento"]["forma"]})
    if t.get("comprovante_em_conferencia"):
        return
    if estado.janela_aberta(conversa):
        await seguir(conversa)
        return
    t["passo"] = "pagamento.recebido"
    estado.salvar(conversa)
    if not await nucleo.enviar_modelo_meta(conversa.telefone, "pagamento_recebido_horario",
                                           [estado.primeiro_nome(conversa)]):
        await nucleo.chamar_coordenadora(conversa, "pagou_e_nao_terminou")
        return
    if not t.get("horario"):
        await agendar_sem_resposta(conversa)


async def marcar_reservado(conversa, pago: bool) -> None:
    await horario.marcar_guardado(conversa, pago)
    if estado.de(conversa).get("horario"):
        await presencial.fechar_pendencia(conversa, "O horário reservado foi marcado.")


async def conferir_pagamento(conversa, seguir, ja_paciente: bool = False) -> dict:
    """A pessoa diz que pagou: caiu, segue; não caiu, `comprovante.em_conferencia`, a venda
    segue, e o código confere de novo em 15 minutos."""
    t = estado.de(conversa)
    if not (t.get("pagamento") or {}).get("mensalidade"):
        return {"pago": False, "erro": "ainda não há pagamento gerado nesta conversa"}
    if t["pagamento"].get("confirmado"):
        return {"pago": True}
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
        await marcar_reservado(conversa, False)
        await seguir(conversa)
    return {"pago": False}


async def seguir(conversa) -> None:
    """Depois do pagamento (ou do comprovante): a confirmação do horário marcado; se ele se perdeu,
    a escolha de outro; sem os dados, eles."""
    t = estado.de(conversa)
    if t.get("horario"):
        await horario.avisar_confirmado(conversa)
    elif presencial.de(t).get("pendencia"):
        return
    elif t.get("dados_conferidos"):
        await escolher_outro(conversa, "horario.preenchido_pago"
                             if t["pagamento"].get("confirmado") else "horario.preenchido")
    else:
        await pedir_dados(conversa)


async def venceu(conversa) -> None:
    """O prazo do horário reservado acabou sem pagamento: ele volta para todos, com a vaga da
    faixa, o terapeuta fica sabendo, e abre a pendência no painel. À pessoa, nada."""
    t = estado.de(conversa)
    o = t.get("guardado")
    if not o or datetime.fromisoformat(o["ate"]) > nucleo.agora() \
            or await confirmar_se_caiu(conversa, seguir):
        return
    await horario.soltar(conversa)
    await faixas.sair(conversa.id)
    t["guardado_vencido"] = o
    estado.salvar(conversa)
    await nucleo.abrir_pendencia(conversa, horario.pendencia_do_vencido(conversa, o),
                                 "coordenacao", None, {
                                     "tipo": "horario_sem_pagamento",
                                     "descricao": f"{estado.primeiro_nome(conversa)} escolheu "
                                     f"{horario.botao(o).lower()}, com {o['nome']}, e não pagou no "
                                     "prazo"})


async def terapeuta_nao_pode(conversa, vaga: list) -> bool:
    """[Não posso atender] antes do pagamento: a pessoa escolhe outro horário, e o link dela
    continua valendo. Com a janela fechada, a coordenadora. True: o pagamento já marcou o horário."""
    t = estado.de(conversa)
    o = t.get("guardado")
    if not horario.mesma_vaga(o, vaga):
        return horario.mesma_vaga(t.get("horario"), vaga)
    await horario.soltar(conversa, avisar=False)
    horario.recomecar_busca(t, o)
    if await confirmar_se_caiu(conversa, seguir):
        return False
    if not o.get("presencial") and not estado.janela_aberta(conversa):
        await nucleo.chamar_coordenadora(conversa, "equipe.nao_posso_atender")
        return False
    await escolher_outro(conversa, "horario.terapeuta_nao_pode", horario.marcadores(t, o))
    return False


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
    """Etapa 10: só o que falta, depois da escolha da clínica e antes do horário."""
    t = estado.de(conversa)
    await nucleo.mudar_etapa(conversa, "dados")
    dados = t.setdefault("dados", {})
    if estado.para_si(t):
        nome_completo = dados.get("nome_completo") or (t.get("pagador_nome")
                                                       if t.get("pagador_e_paciente") else None)
        if nome_completo or (conversa.nome and " " in conversa.nome):
            dados.setdefault("nome_completo", nome_completo or conversa.nome)
    idade = estado.idade_paciente(t)
    if dados.get("nome_completo") and idade is not None:
        dados.setdefault("idade", idade)
        await pedir_o_resto(conversa)
        await agendar_sem_resposta(conversa)
        return
    if dados.get("nome_completo"):
        nome = "dados.abertura" if estado.para_si(t) else "dados.abertura_outra_pessoa"
    elif idade is not None:
        nome = "dados.abertura_so_nome" if estado.para_si(t) \
            else "dados.abertura_outra_pessoa_so_nome"
    else:
        nome = "dados.nome_e_idade"
    t["passo"] = "dados.abertura"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, nome)
    await agendar_sem_resposta(conversa)


async def registrar_dados(conversa, args: dict) -> dict:
    t = estado.de(conversa)
    dados = t.setdefault("dados", {})
    if args.get("para_quem"):
        t["para_quem"] = args["para_quem"]
        if not estado.para_si(t) and conversa.nome == dados.get("nome_completo"):
            conversa.nome = None  # o nome dado era o do paciente, não o de quem escreve
    for campo in ("nome_completo", "idade", "genero", "whatsapp_paciente", "responsavel_nome"):
        if args.get(campo) not in (None, ""):
            dados[campo] = args[campo]
    if estado.para_si(t) and dados.get("nome_completo"):
        conversa.nome = dados["nome_completo"][:120]
    estado.salvar(conversa)
    falta = [f for f, valor in (("nome completo", dados.get("nome_completo")),
                                ("idade", estado.idade_paciente(t))) if not valor]
    if falta:
        return {"registrado": True, "falta": " e ".join(falta)}
    await pedir_o_resto(conversa)
    if not t.get("horario"):
        await agendar_sem_resposta(conversa)
    return {"registrado": True}


async def pedir_o_resto(conversa) -> None:
    """Com o nome e a idade: o responsável pelo menor, quem o terapeuta chama, e o resumo."""
    t = estado.de(conversa)
    dados = t["dados"]
    if estado.menor(t) and not dados.get("responsavel_nome"):
        t["passo"] = "dados.responsavel"
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "dados.responsavel" if estado.para_si(t)
                                else "dados.responsavel_outra_pessoa")
        return
    if not estado.para_si(t) and not estado.menor(t) and not t.get("quem_chama"):
        await perguntar_quem_chama(conversa)
        return
    if t.get("quem_chama") == "paciente" and not dados.get("whatsapp_paciente"):
        t["passo"] = "dados.whatsapp_paciente"
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "dados.whatsapp_paciente")
        return
    await mandar_resumo(conversa)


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
    if estado.para_si(t):
        nome = "dados.resumo"
    elif t.get("quem_chama") == "paciente":
        nome = "dados.resumo_outra_pessoa_chama_paciente"
        marc |= {"primeiro nome": d["nome_completo"].split(" ")[0],
                 "WhatsApp do paciente": d["whatsapp_paciente"]}
    else:
        nome = "dados.resumo_outra_pessoa_fala_com_quem_marcou"
    t["passo"] = "dados.resumo"
    estado.salvar(conversa)
    if not await enviar_texto_fixo(conversa, nome, marc):
        # O fluxo que usa a etapa não confere os dados num resumo: segue para o horário.
        await horario.perguntar_disponibilidade(conversa)
        await agendar_sem_resposta(conversa)


async def agendar_sem_resposta(conversa) -> None:
    """Parou nos dados ou no horário: um lembrete pela regra das 23 horas. De quem já pagou, 24
    horas depois dele (ou do `pagamento_recebido_horario`, ou de agora, quando a hora do lembrete já
    passou), pendência da coordenadora."""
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
    if not pagou(conversa) and (conversa.retomada_em or conversa.nao_vai_seguir
                                or conversa.etapa not in ("dados", "horario")):
        return
    if dados["fase"] == "coordenadora":
        motivo, marcadores = variante.de(conversa).motivo_parou(conversa)
        await nucleo.chamar_coordenadora(conversa, motivo, marcadores=marcadores)
        return
    if estado.janela_aberta(conversa):
        para_si = estado.para_si(t)
        nome = LEMBRETES.get(t.get("passo"))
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
