"""Os contatos de acompanhamento (`acompanhamento.md`, seções 3 e 4; A34–A36): depois da primeira
sessão e aos 60 dias, sem o lembrete dos 60 dias (A34). Enquanto o modelo
`sessenta_dias_acompanhamento` não está aprovado, o contato dos 60 dias com a janela fechada não
sai (decisão 17); a tarefa diária o manda quando o modelo for aprovado."""

import logging
from datetime import datetime, time, timedelta

from sqlalchemy import select

from app.adaptadores.hamilton import api as hamilton
from app.db import sessao
from app.fluxos.terapia import estado, resultados, variante
from app.fluxos.terapia.estado import enviar_com_frase, enviar_texto_fixo
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)
MODELO_SESSENTA = "sessenta_dias_acompanhamento"
# Os textos que saem por `perguntar` e pela regra das duas vezes: assim entram na conferência.
nucleo.usar_textos(
    "sessenta.comecou", "sessenta.continuou", "sessenta.fechamento_comecar",
    "sessenta.fechamento_comecar_sem_frase", "sessenta.fechamento_voltar",
    "sessenta.fechamento_voltar_sem_frase", "sessenta.indicacao", "sessenta.mais_importante",
    "sessenta.motivo_saida", "sessenta.nota_antes", "sessenta.nota_nova", "sessenta.nota_problema",
    "sessenta.o_que_foi")
EM_ATENDIMENTO = {"ATIVO", "PAUSADO", "AGUARDANDO_INICIO"}
# O que recomeça depois de um fechamento dos 60 dias (O que o código garante).
DA_VENDA = ("objecoes", "argumentos_usados", "pitch_feito", "ultimo_argumento_em", "pelo_botao",
            "desvio_feito", "botoes_de", "lembrete_da_etapa", "retomada_1_feita")
BOTOES = {"pos.paciente": ["Tudo certo", "Teve, sim"],
          "pos.continuar": ["Quero continuar", "Quero trocar"],
          "sessenta.continuou": ["Continuei", "Não continuei"],
          "sessenta.comecou": ["Comecei", "Não comecei"],
          "sessenta.mais_importante": ["Foi aquilo", "Outra coisa"],
          "sessenta.motivo_saida": ["Prefiro não dizer"]}
# A pergunta que o fluxo que usa a etapa põe antes do `pos_sessao.continuar` (`variante`).
PERGUNTA_A_MAIS = "pos.a_mais"
NOTAS = {"sessenta.nota_geral": "nota_geral_depois", "sessenta.nota_problema": "nota_problema_depois", "sessenta.nota_nova": "nova_nota_agora",
         "sessenta.nota_antes": "nova_nota_antes"}
# Como a tabela de resultados chama a situação e as notas do que passou a ser o mais importante.
SITUACOES = {"A": "em_atendimento", "B": "parou", "C": "nao_comecou"}
COLUNAS = {"nova_nota_agora": "outro_problema_depois", "nova_nota_antes": "outro_problema_antes"}


def botoes(conversa) -> list[str]:
    """Os do passo; aos 60 dias, também [Prefiro não], que encerra (`prompts/acompanhamento.md`)."""
    t = estado.de(conversa)
    if t.get("passo") == "sessenta.indicacao":
        do_passo = t.get("indicacoes_recebidas", []) + ["Outro lugar"]
    elif t.get("passo") == PERGUNTA_A_MAIS:
        do_passo = list(nucleo.texto(t["pergunta_a_mais"]).lista or [])
    else:
        do_passo = BOTOES.get(t.get("passo"), [])
    return do_passo + (["Prefiro não"] if conversa.etapa == "sessenta" else [])


async def perguntar(conversa, nome: str, opcoes: list[str] | None = None) -> None:
    t = estado.de(conversa)
    t["passo"] = nome
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, nome, opcoes=opcoes)


# ---------------------------------------------------------------- depois da primeira sessão

async def comecar_pos_sessao(conversa) -> None:
    """`pos_primeira_sessao`, uma vez só; não sai quando a terapia é de outro adulto."""
    t = estado.de(conversa)
    if t.get("pos_sessao") or not (estado.para_si(t) or estado.menor(t)):
        return
    t["pos_sessao"] = {"data": nucleo.agora().date().isoformat()}
    t["passo"] = "pos.paciente"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "pos_sessao")
    if estado.janela_aberta(conversa):
        await enviar_texto_fixo(conversa, "pos_sessao.paciente")
    else:
        nome = variante.de(conversa).principal(conversa, "pos_sessao.paciente")
        await nucleo.enviar_modelo_meta(conversa.telefone,
                                        nucleo.texto(nome).modelo_meta or "pos_primeira_sessao",
                                        [estado.primeiro_nome(conversa)])


async def perguntar_continuar(conversa) -> None:
    """Antes, uma vez, a pergunta a mais do fluxo que usa a etapa (com a lista de 1 a 10)."""
    t = estado.de(conversa)
    a_mais = variante.de(conversa).pergunta_antes_de_continuar(conversa)
    if a_mais and not t.get("pergunta_a_mais"):
        t["pergunta_a_mais"] = a_mais
        t["passo"] = PERGUNTA_A_MAIS
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, a_mais)
        return
    t["passo"] = "pos.continuar"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "pos_sessao.continuar",
                            {"terapeuta": (t.get("horario") or {}).get("nome", "")})


async def resposta_a_mais(conversa, nota: int) -> dict:
    """A resposta à pergunta a mais: o fluxo que a fez guarda, e segue o `pos_sessao.continuar`."""
    t = estado.de(conversa)
    await variante.de(conversa).registrar_resposta(conversa, t["pergunta_a_mais"], nota)
    await resultados.anotar(conversa, nps=nota)
    await perguntar_continuar(conversa)
    return {"registrado": True}


async def tocou_pos_sessao(conversa, botao: str) -> bool:
    t = estado.de(conversa)
    pos = t.setdefault("pos_sessao", {})
    if t.get("passo") == PERGUNTA_A_MAIS and botao in botoes(conversa):
        await resposta_a_mais(conversa, int(botao))
        return True
    if botao == "Tudo certo":
        pos["problema_processo"] = "nao"
        await resultados.anotar(conversa, teve_problema=False)
        await perguntar_continuar(conversa)
        return True
    if botao == "Teve, sim":
        pos["problema_processo"] = "sim"
        await resultados.anotar(conversa, teve_problema=True)
        t["passo"] = "pos.o_que_aconteceu"
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "pos_sessao.o_que_aconteceu")
        return True
    if botao == "Quero continuar":
        pos["decisao_terapeuta"] = "continuar"
        await resultados.anotar(conversa, decisao_terapeuta="continuar")
        t["passo"] = None
        if pos.get("problema_processo") == "sim":
            await enviar_texto_fixo(conversa, "pos_sessao.fechamento_problema")
        elif not t.get("pedido_avaliacao"):
            t["pedido_avaliacao"] = True
            pos["pedido_google_enviado"] = True
            await enviar_texto_fixo(conversa, "pos_sessao.fechamento_google")
        estado.salvar(conversa)
        await nucleo.mudar_etapa(conversa, "em_terapia")
        return True
    if botao == "Quero trocar":
        pos["decisao_terapeuta"] = "trocar"
        await resultados.anotar(conversa, decisao_terapeuta="trocar")
        estado.salvar(conversa)
        return False
    return False


async def registrar_problema(conversa, descricao: str, atrapalha: bool) -> dict:
    t = estado.de(conversa)
    t.setdefault("pos_sessao", {}).update({"problema_descricao": descricao,
                                           "problema_atrapalha_agora": atrapalha})
    estado.salvar(conversa)
    await resultados.anotar(conversa, teve_problema=True)
    await perguntar_continuar(conversa)
    return {"registrado": True}


# ---------------------------------------------------------------- aos 60 dias

async def agendar_sessenta(conversa, base: datetime) -> None:
    await nucleo.cancelar_agendamentos(conversa, "sessenta")
    dia = (base + timedelta(days=nucleo.valor("contato_sessenta_dias"))).date()
    await nucleo.agendar(conversa, nucleo.no_dia(dia, time(10)), "sessenta", {})


def esperando(conversa) -> bool:
    """Quem ainda espera para começar por um motivo que a Sofia conhece: o contato espera."""
    t = estado.de(conversa)
    pago = (t.get("pagamento") or {}).get("confirmado")
    return bool(conversa.retomada_em or t.get("passo", "") in ("faixas.fila", "faixas.vaga_aberta")
                or conversa.etapa == "fila" or (pago and not t.get("sessao_confirmada")))


async def situacao(t: dict) -> str:
    if not t.get("paciente_id"):
        return "C"
    v = await hamilton.vinculo(t["paciente_id"])
    if v.status_atendimento in EM_ATENDIMENTO and not v.houve_quebra:
        return "A"
    return "B" if v.primeira_sessao_realizada else "C"


async def sessenta(conversa) -> None:
    t = estado.de(conversa)
    if not t.get("aviso_60_dias") or t.get("sessenta") or conversa.com_coordenadora:
        return
    if esperando(conversa):
        t["sessenta_espera"] = True
        estado.salvar(conversa)
        return
    t["sessenta"] = {"situacao": await situacao(t), "data": nucleo.agora().date().isoformat()}
    await resultados.anotar(conversa, sessenta_em=nucleo.agora().date(),
                            terapeuta_sessenta=(t.get("horario") or {}).get("terapeuta"),
                            situacao=SITUACOES[t["sessenta"]["situacao"]], resposta_contato=None)
    janela = estado.janela_aberta(conversa)
    if not janela and not await nucleo.enviar_modelo_meta(conversa.telefone, MODELO_SESSENTA,
                                                          [estado.primeiro_nome(conversa)]):
        t["sessenta"]["resposta_contato"] = "nao_saiu"
        await resultados.anotar(conversa, resposta_contato="nao_saiu")
        estado.salvar(conversa)
        return
    t["passo"] = "sessenta.nota_geral"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "sessenta")
    if janela:
        await enviar_texto_fixo(conversa, "sessenta.abertura")


async def sessenta_que_nao_saiu() -> None:
    """Tarefa diária: com o modelo aprovado, o contato dos 60 dias que não tinha saído sai."""
    if MODELO_SESSENTA not in nucleo.valor("modelos_aprovados"):
        return
    resposta = nucleo.Conversa.estado["terapia"]["sessenta"]["resposta_contato"].astext
    async with sessao() as s:
        ids = (await s.scalars(select(nucleo.Conversa.id).where(resposta == "nao_saiu"))).all()
    for conversa_id in ids:
        try:
            async with estado.conversa_por_id(conversa_id) as conversa:
                t = estado.de(conversa)
                antes = t.pop("sessenta")
                await sessenta(conversa)
                if "sessenta" not in t and not t.get("sessenta_espera"):
                    t["sessenta"] = antes
                    estado.salvar(conversa)
        except Exception:
            log.exception("60 dias que não saíram: a conversa %s falhou", conversa_id)


async def depois_da_espera(conversa, base: datetime) -> None:
    """A primeira sessão aconteceu, ou a pessoa saiu da fila: o contato sai 60 dias depois."""
    t = estado.de(conversa)
    if t.pop("sessenta_espera", None):
        estado.salvar(conversa)
        await agendar_sessenta(conversa, base)


def comparacoes(t: dict) -> list[bool]:
    s = t["sessenta"]
    pares = [(t.get("nota_geral_antes"), s.get("nota_geral_depois"), True)]
    if s.get("mais_importante") == "outra":
        pares.append((s.get("nova_nota_antes"), s.get("nova_nota_agora"), False))
    else:
        pares.append((t.get("nota_problema_antes"), s.get("nota_problema_depois"), False))
    return [(depois > antes) if sobe else (depois < antes)
            for antes, depois, sobe in pares if antes is not None and depois is not None]


async def anotar_melhora(conversa) -> None:
    """Na tabela, quem não deu nota para comparar fica sem resposta, e não como quem não melhorou."""
    comparadas = comparacoes(estado.de(conversa))
    await resultados.anotar(conversa, melhorou=all(comparadas) if comparadas else None)


async def fechar(conversa) -> None:
    t = estado.de(conversa)
    s = t["sessenta"]
    melhorou = bool(comparacoes(t)) and all(comparacoes(t))
    s["melhorou"] = melhorou
    await anotar_melhora(conversa)
    situacao_ = s["situacao"]
    if situacao_ == "A" and melhorou and not t.get("pedido_avaliacao"):
        t["pedido_avaliacao"] = True
        s["pedido_final"] = "avaliacao"
        await enviar_texto_fixo(conversa, "sessenta.fechamento_avaliacao")
    elif situacao_ == "A" and melhorou:
        s["pedido_final"] = "indicacao"
        await enviar_texto_fixo(conversa, "sessenta.fechamento_indicacao")
    elif situacao_ == "A":
        await enviar_texto_fixo(conversa, "sessenta.fechamento_troca")
    elif s.get("terapia_fora") == "sim":
        await enviar_texto_fixo(conversa, "sessenta.fechamento_agradecimento")
    elif situacao_ == "B" and not s.get("ja_fechou"):
        await enviar_com_frase(conversa, "sessenta.fechamento_voltar",
                               "sessenta.fechamento_voltar_sem_frase")
    elif situacao_ == "C":
        await enviar_com_frase(conversa, "sessenta.fechamento_comecar",
                               "sessenta.fechamento_comecar_sem_frase")
    await encerrar(conversa)


async def encerrar(conversa) -> None:
    """Fim do contato: a venda recomeça para quem voltar a escrever."""
    t = estado.de(conversa)
    for campo in DA_VENDA:
        t.pop(campo, None)
    t["passo"] = None
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "em_terapia" if conversa.modo == "paciente" else None)


async def seguir(conversa) -> bool:
    """A próxima pergunta dos 60 dias. Devolve False quando a vez é do modelo."""
    t = estado.de(conversa)
    s = t["sessenta"]
    s.pop("pedido", None)
    feito = s.setdefault("feito", [])
    formulacao = t.get("formulacao")
    fez_terapia = s["situacao"] in ("A", "B") or s.get("terapia_fora") == "sim"
    if formulacao and "nota_problema" not in feito:
        feito.append("nota_problema")
        t["passo"] = "sessenta.formulacao_antiga"
        s["pedido"] = ("escreva no passado a formulação de antes e envie com "
                       "enviar_formulacao_antiga")
        estado.salvar(conversa)
        return False
    if s["situacao"] in ("B", "C") and "situacao" not in feito:
        feito.append("situacao")
        await perguntar(conversa, "sessenta.continuou" if s["situacao"] == "B"
                        else "sessenta.comecou")
        return True
    if formulacao and fez_terapia and "mais_importante" not in feito:
        feito.append("mais_importante")
        await perguntar(conversa, "sessenta.mais_importante")
        return True
    if s["situacao"] == "B" and "motivo_saida" not in feito:
        feito.append("motivo_saida")
        await perguntar(conversa, "sessenta.motivo_saida")
        return True
    await fechar(conversa)
    return True


def resultado(conversa, saiu: bool) -> dict:
    """O que a ferramenta devolve ao modelo. Se nada saiu, a vez é dele, e o pedido vai aqui: o
    resumo do estado que ele tem é de antes da ferramenta."""
    if saiu:
        return {"feito": True}
    t = estado.de(conversa)
    if pedido := (t.get("sessenta") or {}).get("pedido"):
        return {"feito": True, "instrucao": pedido, "formulacao": t.get("formulacao")}
    return {"feito": True, "instrucao": "o sistema não mandou nada: responda em poucas palavras ao "
            "que ela disse, sem repetir a pergunta"}


async def nota(conversa, valor: int) -> bool:
    t = estado.de(conversa)
    campo = NOTAS.get(t.get("passo"))
    if campo is None:
        return False
    t["sessenta"][campo] = valor
    await resultados.anotar(conversa, **{COLUNAS.get(campo, campo): valor})
    if t["passo"] == "sessenta.nota_nova":
        await perguntar(conversa, "sessenta.nota_antes")
        return True
    return await seguir(conversa)


async def tocou_sessenta(conversa, botao: str) -> bool:
    t = estado.de(conversa)
    s = t["sessenta"]
    if botao in nucleo.texto("sessenta.nota_geral").lista:
        return await nota(conversa, int(botao))
    if botao == "Prefiro não":
        s["resposta_contato"] = "sem_interesse"
        await resultados.anotar(conversa, resposta_contato="sem_interesse")
        await enviar_texto_fixo(conversa, "sessenta.prefiro_nao")
        await encerrar(conversa)
        return True
    if botao in ("Continuei", "Não continuei", "Não comecei"):
        s["terapia_fora"] = "sim" if botao == "Continuei" else "nao"
        await resultados.anotar(conversa, terapia_fora=botao == "Continuei")
        return await seguir(conversa)
    if botao == "Comecei":
        s["terapia_fora"] = "sim"
        await resultados.anotar(conversa, terapia_fora=True)
        if t.get("indicacoes_recebidas"):
            await perguntar(conversa, "sessenta.indicacao", t["indicacoes_recebidas"] + ["Outro lugar"])
            return True
        return await seguir(conversa)
    if t.get("passo") == "sessenta.indicacao" and botao in botoes(conversa):
        s["indicacao_usada"] = botao
        return await seguir(conversa)
    if botao == "Foi aquilo":
        s["mais_importante"] = "aquilo"
        return await seguir(conversa)
    if botao == "Outra coisa":
        s["mais_importante"] = "outra"
        await perguntar(conversa, "sessenta.o_que_foi")
        return True
    if botao == "É isso" and t.get("formulacao_proposta"):
        await nova_formulacao(conversa, t.pop("formulacao_proposta"))
        return True
    if botao == "Prefiro não dizer":
        s["motivo_saida_categoria"] = "nao_disse"
        await resultados.anotar(conversa, motivo_saida="nao_disse")
        return await seguir(conversa)
    return False


async def formulacao_antiga(conversa, texto: str) -> dict:
    t = estado.de(conversa)
    t["sessenta"].pop("pedido", None)
    await nucleo.enviar_fala(conversa, texto)
    await perguntar(conversa, "sessenta.nota_problema")
    return {"enviado": True}


async def nova_formulacao(conversa, texto: str) -> dict:
    t = estado.de(conversa)
    t["sessenta"]["nova_formulacao"] = texto
    await perguntar(conversa, "sessenta.nota_nova")
    return {"registrado": True}


async def motivo_saida(conversa, args: dict) -> dict:
    t = estado.de(conversa)
    t["sessenta"].update({"motivo_saida": args["palavras"],
                          "motivo_saida_categoria": args["categoria"],
                          "ja_fechou": args["ja_fechou"]})
    estado.salvar(conversa)
    await resultados.anotar(conversa, motivo_saida=args["categoria"])
    if args["ja_fechou"]:
        await anotar_melhora(conversa)
        await encerrar(conversa)
        return {"registrado": True}
    return resultado(conversa, await seguir(conversa))


async def pular(conversa) -> dict:
    t = estado.de(conversa)
    saiu = True
    if t.get("passo") == "sessenta.nota_nova":
        await perguntar(conversa, "sessenta.nota_antes")
    elif conversa.etapa == "sessenta":
        saiu = await seguir(conversa)
    elif t.get("passo") in ("pos.paciente", "pos.o_que_aconteceu", PERGUNTA_A_MAIS):
        await perguntar_continuar(conversa)
    else:
        saiu = False
    return resultado(conversa, saiu)


async def outro_assunto(conversa) -> dict:
    await encerrar(conversa)
    return {"feito": True, "instrucao": "responda ao que ela trouxe"}


def resumo(conversa) -> str:
    t = estado.de(conversa)
    linhas = [f"Contato: {conversa.etapa}", f"Pergunta pendente: {t.get('passo') or 'nenhuma'}"]
    s = t.get("sessenta") or {}
    if s.get("pedido"):
        linhas.append(f"Pedido do sistema: {s['pedido']}")
    if s.get("pedido") and t.get("formulacao"):
        linhas.append(f"Formulação confirmada na descoberta: {t['formulacao']}")
    if t.get("horario"):
        linhas.append(f"Terapeuta: {t['horario']['nome']}")
    return "\n".join(linhas)
