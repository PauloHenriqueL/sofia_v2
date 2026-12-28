"""Cada chamada ao modelo (núcleo 2.4): voz + voz do fluxo + prompt da etapa + Fatos + resumo do
estado + mensagens recentes, com as ferramentas da etapa e as gerais do núcleo; o laço das
ferramentas, a decisão 5 e a barreira do valor em reais."""

import json
import logging
import re
from contextvars import ContextVar
from datetime import date, datetime
from functools import lru_cache

from sqlalchemy import and_, func, or_, select, update

from app.adaptadores.openai import api as openai
from app.nucleo import duvida, garantias, valores
from app.nucleo.agenda import programar_retomada, repetir_pergunta
from app.nucleo.conversas import (atende, fluxo_da, fluxos, marcar_estado, mudar_fluxo,
                                  sessao_de, troca_adiada)
from app.nucleo.coordenadora import acionar_crise, chamar_coordenadora
from app.nucleo.envio import enviar_fala, enviar_texto_fixo, prompts_da_fala
from app.nucleo.modelos import Conversa, Mensagem
from app.nucleo.pendencias import registrar_pedido_dados
from app.nucleo.tempo import agora
from app.nucleo.textos import NOME_FATOS, TextoIndisponivel, texto, usar_textos
from app.nucleo.textos_novos import textos_novos_da_etapa
from app.painel.api import notificar

log = logging.getLogger(__name__)

MENSAGENS_RECENTES = 30
RODADAS = 6
DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado",
        "domingo"]
REFAZER_SEM_VALOR = "sistema/refazer_sem_valor"
REFAZER_COM_ARGUMENTO = "sistema/refazer_com_argumento"
REFAZER_SEM_APRESENTACAO = "sistema/refazer_sem_apresentacao"
COMO_RESPONDER = "sistema/como_responder"
O_QUE_PROCURA = "sistema/o_que_procura"
ARGUMENTOS_NA_RESPOSTA = "sistema/argumentos_na_resposta"
TEXTOS_DA_EQUIPE = "sistema/textos_da_equipe"
DUVIDA_CONTINUAR = "sistema/duvida_continuar"
DUVIDA_RESPONDIDA = "sistema/duvida_respondida"
ABERTURA = "identificacao.abertura"
OPCOES = "identificacao.opcoes"
# `o_que_procura`: o que o modelo lê da pessoa na identificação; sem saber, o texto pronto sai
# pelo código.
PROCURA = ["terapia", "avaliacao_neuropsicologica", "parceiro", "nao_e_atendimento"]
SEM_PROCURA = "ainda_nao_disse"
PERGUNTOU = "so_perguntou"  # também sem saber: a fala que responde sai, e as opções, depois dela
RESPONDA_COM = "responda_com"
ENCERRA = "encerra"  # no resultado da ferramenta que já respondeu tudo com textos prontos
# Depois destas, o modelo ainda volta à pergunta da etapa; depois das outras, o texto pronto basta.
DEIXAM_FALAR = {"enviar_mensagem_preco", "enviar_valores"}
JA_ENVIADO = "o texto pronto já foi enviado: não repita, não peça nem diga mais nada"
ANTES_DA_TROCA = (
    "o serviço novo fala logo depois da sua fala. Ela é só a apresentação, se for a sua primeira "
    "mensagem, e, se a pessoa perguntou ou contou algo, uma frase curta de resposta ou acolhimento: "
    "não explique o serviço novo nem faça pergunta. Sem nada disso a dizer, deixe `mensagens` vazia")
SEM_TRECHO = json.dumps({"acionada": False, "instrucao": (
    "nada foi acionado, porque `trecho` veio vazio. Se alguém corre risco de vida agora, chame de "
    "novo com as palavras da pessoa; se não, responda à mensagem dela")}, ensure_ascii=False)
CRISE_ATENDIDA = (
    "A coordenadora já cuidou da crise acima, e a conversa voltou para você: siga de onde parou, sem "
    "dizer que ela vai falar com a pessoa. Tudo o que a pessoa escreveu antes desta nota, inclusive o "
    "risco, já foi tratado: não acione a crise por isso. Acione só por um risco que ela diga depois "
    "desta nota; na dúvida, pergunte se ela está em segurança.")
_APRESENTACAO = re.compile(r"(?:(?:Oi|Olá)[^.!?]*[.!?]\s*)?(?:Aqui é|Eu sou|Sou) a Sofia[^.!?]*[.!?]\s*")
VAZIA = '{"mensagens": []}'

usar_textos("nucleo/voz", "nucleo/identificacao", NOME_FATOS, REFAZER_SEM_VALOR,
            REFAZER_COM_ARGUMENTO, REFAZER_SEM_APRESENTACAO, COMO_RESPONDER, O_QUE_PROCURA,
            ARGUMENTOS_NA_RESPOSTA, TEXTOS_DA_EQUIPE, DUVIDA_CONTINUAR, DUVIDA_RESPONDIDA, ABERTURA,
            OPCOES)


# Dentro da abertura de um fluxo pela fala do modelo (`_abrir_pelo_modelo`).
_abrindo: ContextVar[bool] = ContextVar("abrindo", default=False)


class SemResposta(Exception):
    """O modelo não respondeu (decisão 5): a conversa vai para a coordenadora."""


def _ferramenta(nome: str, descricao: str, propriedades: dict | None = None,
                obrigatorias: list[str] | None = None) -> dict:
    return {"name": nome, "description": descricao, "parameters": {
        "type": "object", "properties": propriedades or {}, "required": obrigatorias or []}}


MOTIVOS_GERAIS = ["pedido_humano", "nao_e_paciente", "outro"]
CRISE = _ferramenta(
    "acionar_crise", "Risco imediato de vida (de quem escreve ou de outra pessoa). Vem antes de "
    "qualquer outra ferramenta, sozinha, mesmo que a pessoa também peça outra coisa. O sistema "
    "manda a mensagem pronta e chama a coordenadora.",
    {"trecho": {"type": "string", "description": "as palavras da pessoa que mostram o risco"}},
    ["trecho"])
GERAIS = [
    CRISE,
    _ferramenta("chamar_coordenadora", "Passa a conversa para a coordenadora da clínica, e "
                "você para de responder. Só quando não dá para seguir sem uma pessoa: ela pediu para "
                "falar com alguém, não procura atendimento, ou é um caso que a etapa manda passar. "
                "A dúvida que você não sabe responder vai por `mandar_duvida`, quando ela está na lista.",
                {"motivo": {"type": "string", "enum": MOTIVOS_GERAIS},
                 "resumo": {"type": "string", "description": "uma linha, primeira letra "
                                                             "minúscula"}}, ["motivo"]),
    _ferramenta("registrar_pedido_dados", "Pedido da pessoa sobre os próprios dados.",
                {"tipo": {"type": "string", "enum": ["ver", "corrigir", "apagar"]},
                 "pedido": {"type": "string"}}, ["tipo", "pedido"]),
]
DA_VENDA = [
    _ferramenta("mandar_duvida", "Manda à coordenadora uma dúvida que você não sabe responder, sem "
                "passar a conversa. O que você sabe (os Fatos da Allos e o que a etapa oferece), você "
                "responde, sem esta ferramenta. O sistema manda a mensagem pronta, que pergunta se a "
                "pessoa quer continuar ou esperar, e nada mais sai nesta vez.",
                {"duvida": {"type": "string", "description": "uma linha, primeira letra minúscula, com "
                            "tudo o que ela perguntou nesta mensagem: \"quer saber se vocês atendem "
                            "criança e se por vídeo funciona com criança de 8 anos\""}}, ["duvida"]),
    _ferramenta("programar_retomada", "A pessoa pediu para ser chamada depois.",
                {"quando": {"type": "string", "enum": ["amanha", "semana_que_vem", "mes_que_vem",
                                                       "data"]},
                 "data": {"type": "string", "description": "AAAA-MM-DD, quando ela disse o dia"}},
                ["quando"]),
    _ferramenta("mudar_caminho", "A pessoa passou a procurar outro serviço.",
                {"outro_servico": {"type": "string", "enum": ["terapia", "neuro", "parceiros"]},
                 "parceiro": {"type": "string", "description": "em parceiros, o nome do parceiro, "
                                                               "como na lista dos ativos"}},
                ["outro_servico"]),
]
# Com `parceiros_no_ar` desligado, o telefone real recebe o `mudar_caminho` de antes da decisão 38.
DA_VENDA_SEM_PARCEIROS = [*DA_VENDA[:-1], _ferramenta(
    "mudar_caminho", "A pessoa passou a procurar outro serviço.",
    {"outro_servico": {"type": "string", "enum": ["terapia", "neuro"]}}, ["outro_servico"])]
ESPERAR_RESPOSTA = _ferramenta(
    "esperar_resposta", "A pessoa escreveu que prefere esperar a resposta da coordenadora à dúvida. "
    "O sistema manda a mensagem pronta.")
DA_IDENTIFICACAO = [
    _ferramenta("registrar_identificacao", "O que a pessoa procura e o mais que ela já disse. Com "
                "alguém em risco de vida agora, não é esta: é `acionar_crise`.", {
        "servico": {"type": "string", "enum": ["terapia", "neuro", "parceiros"]},
        "para_quem": {"type": "string", "enum": ["si", "outra_pessoa"]},
        "nome": {"type": "string", "description": "o nome de quem escreve, só se ela disse o "
                                                  "próprio; o de quem vai ser atendido vai em "
                                                  "nome_paciente"},
        "paciente": {"type": "string", "description": "como chamar quem vai ser atendido, com o "
                                                      "possessivo: \"a sua filha\""},
        "nome_paciente": {"type": "string", "description": "para outra pessoa: o nome de quem vai "
                                                           "ser atendido, se já foi dito"},
        "idade": {"type": "integer"},
        "presencial": {"type": "boolean", "description": "se ela já pediu atendimento presencial"},
        "mudou": {"type": "boolean", "description": "para quem volta: se o que a traz mudou"},
        "parceiro": {"type": "string", "description": "em parceiros, o nome do parceiro, como na "
                                                      "lista dos ativos"},
        "vinculo": {"type": "string", "description": "em parceiros, quando a pessoa já disse que "
                                                     "trabalha lá: as palavras dela"}},
        ["servico"]),
    _ferramenta("como_botao", "A resposta escrita à pergunta sobre o atendimento vale como o toque.",
                {"botao": {"type": "string", "description": "o nome ou Outro assunto"}},
                ["botao"]),
    _ferramenta("enviar_mensagem_preco", "Manda a mensagem de preço da terapia."),
]


# ---------------------------------------------------------------- montagem

def _prompt(nome: str, fora: dict | None = None) -> str:
    """O prompt montado; `fora`: o que o fluxo tira para a conversa (`fora_do_prompt`): as seções
    pelo título, num prompt, e os Fatos pelo número."""
    t = texto(nome)
    if not t.disponivel:
        raise TextoIndisponivel(nome)
    conteudo = t.montar({})[0][0]
    fora = fora or {}
    if nome == NOME_FATOS and fora.get("fatos"):
        numeros = {str(n) for n in fora["fatos"]}
        conteudo = "\n".join(linha for linha in conteudo.split("\n")
                             if linha.split(". ", 1)[0] not in numeros)
    if fora.get(nome):
        conteudo = _sem_secoes(conteudo, set(fora[nome]))
    return conteudo


def _sem_secoes(conteudo: str, titulos: set[str]) -> str:
    """Sem as seções com esses títulos (até o próximo título do mesmo nível ou acima)."""
    saida, cortando = [], None
    for linha in conteudo.split("\n"):
        if m := re.match(r"^(#+) (.+)$", linha):
            nivel = len(m.group(1))
            if cortando is not None and nivel <= cortando:
                cortando = None
            if cortando is None and m.group(2).strip() in titulos:
                cortando = nivel
        if cortando is None:
            saida.append(linha)
    return "\n".join(saida)


def _fora_do_prompt(conversa: Conversa) -> dict:
    f = fluxo_da(conversa)
    gancho = getattr(f, "fora_do_prompt", None)
    return gancho(conversa) if gancho else {}


def resumo_do_estado(conversa: Conversa, primeira: bool) -> str:
    nucleo = conversa.estado.get("nucleo", {})
    linhas = [
        f"Agora: {DIAS[agora().weekday()]}, {agora():%d/%m/%Y %H:%M} (horário de Brasília)",
        f"Modo: {conversa.modo}",
        f"Nome de quem escreve: {conversa.nome or 'ainda não disse'}",
        f"Fluxo: {conversa.fluxo or 'identificação'}; etapa: {conversa.etapa or '-'}",
    ]
    if not conversa.fluxo or _abrindo.get():
        linhas.append(f"A Sofia já se apresentou nesta conversa: {'não' if primeira else 'sim'}")
    if ident := nucleo.get("identificacao"):
        linhas.append("Identificação: " + json.dumps(ident, ensure_ascii=False))
    if not conversa.fluxo:
        for f in fluxos().values():
            gancho = getattr(f, "para_a_identificacao", None)
            if gancho and (linha := gancho(conversa)):
                linhas.append(linha)
    if conversa.fichas:
        linhas.append("Fichas ligadas ao número: " + ", ".join(
            f["nome"].split(" ")[0] for f in conversa.fichas))
    if nucleo.get("ficha"):
        linhas.append(f"Atendimento escolhido: {nucleo['ficha']['nome'].split(' ')[0]}")
    if conversa.retomada_em:
        linhas.append(f"Retomada combinada: {conversa.retomada_em:%d/%m %H:%M}")
    f = fluxo_da(conversa)
    if f is not None:
        linhas.append(f.resumo(conversa))
    return "Estado da conversa:\n" + "\n".join(linhas)


async def _recentes(conversa: Conversa) -> list[dict]:
    """As últimas mensagens. O modelo lia o risco de uma crise já atendida como novo: a nota
    `CRISE_ATENDIDA` separa o que veio antes de a coordenadora devolver a conversa."""
    devolvida = conversa.estado.get("nucleo", {}).get("crise_devolvida_em")
    linhas = (await sessao_de(conversa).scalars(
        select(Mensagem).where(Mensagem.conversa_id == conversa.id, ~Mensagem.fora_do_modelo,
                               Mensagem.texto.isnot(None))
        .order_by(Mensagem.id.desc()).limit(MENSAGENS_RECENTES))).all()
    saida = []
    for m in reversed(linhas):
        if devolvida and m.criada_em > datetime.fromisoformat(devolvida):
            if saida:
                saida.append({"role": "system", "content": CRISE_ATENDIDA})
            devolvida = None
        if m.direcao == "entrada":
            saida.append({"role": "user", "content": m.texto})
        elif m.autor == "coordenadora":
            saida.append({"role": "assistant", "content": f"[a coordenadora escreveu] {m.texto}"})
        else:
            saida.append({"role": "assistant", "content": m.texto})
    return saida


def prompts_da_vez(conversa: Conversa) -> list[str]:
    f = fluxo_da(conversa)
    return ["nucleo/voz"] + (f.prompts(conversa) if f else ["nucleo/identificacao"])


def ferramentas_da_vez(conversa: Conversa) -> list[dict]:
    """As da etapa (do fluxo, ou as da identificação) e as gerais; uma ferramenta da etapa com o
    mesmo nome de uma geral (`chamar_coordenadora` com os motivos da etapa) fica no lugar dela."""
    f = fluxo_da(conversa)
    da_etapa = f.ferramentas(conversa) if f else DA_IDENTIFICACAO
    if conversa.modo == "venda":
        do_fluxo = {x["name"] for x in da_etapa}
        da_venda = DA_VENDA if atende("parceiros", conversa) else DA_VENDA_SEM_PARCEIROS
        da_etapa = da_etapa + [v for v in da_venda if v["name"] not in do_fluxo]
        if duvida.aberta(conversa):
            da_etapa.append(ESPERAR_RESPOSTA)
    nomes = {x["name"] for x in da_etapa}
    return da_etapa + [g for g in GERAIS if g["name"] not in nomes]


def _classifica(conversa: Conversa) -> bool:
    """Na identificação, até a pessoa dizer o que procura ou as opções saírem, a resposta traz
    `o_que_procura`."""
    return not conversa.fluxo and not conversa.etapa \
        and "procura" not in conversa.estado.get("nucleo", {})


def _escolhas(conversa: Conversa) -> tuple[list[str], str | None]:
    f = fluxo_da(conversa)
    return f.escolhas(conversa) if f else ([], None)


def _argumento(nome: str) -> str:
    """Como o modelo vê um texto que escolhe pelo nome: identificador, objeção e texto."""
    t = texto(nome)
    return (f"- `{nome}` · " + "; ".join(filter(None, [t.grupo, t.quando.split("\n")[0]]))
            + "".join(f"\n  > {p}" for p in t.partes))


async def montar(conversa: Conversa, primeira: bool, nota: str | None = None) -> list[dict]:
    fora = _fora_do_prompt(conversa)
    partes = [_prompt(n, fora) for n in prompts_da_vez(conversa)] + [
        "Fatos da Allos:\n" + _prompt(NOME_FATOS, fora),
        resumo_do_estado(conversa, primeira) + (f"\n{_prompt(nota)}" if nota else ""),
        _prompt(COMO_RESPONDER)]
    if _classifica(conversa):
        partes.append(_prompt(O_QUE_PROCURA))
    if fixos := _escolhas(conversa)[0]:
        partes.append(_prompt(ARGUMENTOS_NA_RESPOSTA) + "\n"
                      + "\n".join(_argumento(n) for n in fixos))
    if novos := textos_novos_da_etapa(conversa):
        partes.append(_prompt(TEXTOS_DA_EQUIPE) + "\n" + "\n".join(_argumento(n) for n in novos))
    return [{"role": "system", "content": "\n\n".join(partes)}] + await _recentes(conversa)


# ---------------------------------------------------------------- ferramentas do núcleo

async def _executar(conversa: Conversa, nome: str, args: dict) -> dict:
    """`JA_ENVIADO` acompanha a ferramenta que mandou o texto pronto: as do fluxo e, das do núcleo,
    a da retomada. `ANTES_DA_TROCA`, a que pediu outro fluxo."""
    f = fluxo_da(conversa)
    do_fluxo = f is not None and nome in {x["name"] for x in f.ferramentas(conversa)}
    antes, etapa = await saidas(conversa), conversa.etapa
    resultado = await (f.executar if do_fluxo else _do_nucleo)(conversa, nome, args)
    if (do_fluxo or nome == "programar_retomada") and await saidas(conversa) > antes \
            and (nome not in DEIXAM_FALAR or conversa.etapa != etapa):
        resultado = {"instrucao": JA_ENVIADO, **resultado}
    if "fluxo" in (troca_adiada.get() or {}):
        resultado = {"instrucao": ANTES_DA_TROCA, **resultado}
    return resultado


async def _do_nucleo(conversa: Conversa, nome: str, args: dict) -> dict:
    if nome == "acionar_crise":
        trecho = (args.get("trecho") or "").strip()
        await acionar_crise(conversa, trecho or await _ultima_da_pessoa(conversa))
        return {"ok": True}
    if nome == "chamar_coordenadora":
        await chamar_coordenadora(conversa, args.get("motivo", "outro"), args.get("resumo", ""))
        return {"ok": True, "conversa_com_a_coordenadora": conversa.com_coordenadora}
    if nome == "mandar_duvida":
        return await _mandar_duvida(conversa, args)
    if nome == "esperar_resposta":
        return {ENCERRA: True} if await duvida.esperar(conversa) else {"ok": False}
    if nome == "registrar_pedido_dados":
        await registrar_pedido_dados(conversa, args.get("tipo", "ver"), args.get("pedido", ""))
        return {"ok": True}
    if nome == "programar_retomada":
        data = date.fromisoformat(args["data"]) if args.get("data") else None
        await programar_retomada(conversa, args.get("quando", "amanha"), data)
        return {"ok": True}
    if nome == "mudar_caminho":
        if args["outro_servico"] == conversa.fluxo and not args.get("parceiro") \
                and atende(conversa.fluxo, conversa):
            return {"erro": "a conversa já está nesse serviço: responda à pessoa daqui"}
        if args.get("parceiro"):
            conversa.estado.setdefault("nucleo", {}).setdefault("identificacao", {})[
                "parceiro"] = args["parceiro"]
            marcar_estado(conversa)
        await mudar_fluxo(conversa, args["outro_servico"], "mudar_caminho")
        return {"ok": True}
    if nome == "registrar_identificacao":
        return await _registrar_identificacao(conversa, args)
    if nome == "como_botao":
        from app.nucleo.chegada import escolher_ficha
        return {"ok": await escolher_ficha(conversa, args.get("botao", ""))}
    if nome == "enviar_mensagem_preco":
        if await saidas(conversa) == 0 and (adiada := troca_adiada.get()):
            adiada["preco"] = True
            return {"instrucao": "a mensagem do preço sai logo depois da sua fala, que agora é só "
                    "a apresentação"}
        return await _mandar_preco(conversa)
    log.warning("conversa %s: ferramenta desconhecida %s", conversa.id, nome)
    return {"erro": "ferramenta desconhecida"}


async def _mandar_duvida(conversa: Conversa, args: dict) -> dict:
    """O texto pronto com a escolha e o chamado, que só avisa. Na primeira resposta da conversa, a
    apresentação sai antes; e o preço que a esperava, também."""
    if conversa.com_coordenadora:
        return {"erro": "a conversa já está com a coordenadora"}
    pergunta = conversa.pergunta_pendente
    if not await saidas(conversa):
        await enviar_texto_fixo(conversa, "identificacao.apresentacao")
    if (troca_adiada.get() or {}).pop("preco", False):
        await _mandar_preco(conversa)
    await duvida.encaminhar(conversa, pergunta)
    resumo = args.get("duvida", "")
    chave = await chamar_coordenadora(conversa, "duvida", resumo)
    await duvida.agendar_aviso(conversa, chave, resumo)
    return {ENCERRA: True}


async def _mandar_preco(conversa: Conversa) -> dict:
    terapia = fluxos().get("terapia")
    if terapia is not None:
        return await terapia.executar(conversa, "enviar_mensagem_preco", {})
    await enviar_texto_fixo(conversa, "preco.antes_da_apresentacao")
    return {"ok": True}


async def _registrar_identificacao(conversa: Conversa, args: dict) -> dict:
    if args.get("nome"):
        conversa.nome = args["nome"].strip()[:120]
    conversa.estado.setdefault("nucleo", {})["identificacao"] = args
    marcar_estado(conversa)
    await mudar_fluxo(conversa, args["servico"], conversa.origem or "identificacao")
    return {"ok": True}


async def _ultima_da_pessoa(conversa: Conversa) -> str:
    return await sessao_de(conversa).scalar(
        select(Mensagem.texto).where(Mensagem.conversa_id == conversa.id,
                                     Mensagem.direcao == "entrada")
        .order_by(Mensagem.id.desc()).limit(1)) or ""


async def tirar_do_modelo(conversa: Conversa, pedido: str) -> None:
    """Pedido para apagar o que a pessoa contou: nada do que ela escreveu até aqui, nem as falas
    do modelo que repetem isso (a formulação), vai mais ao modelo. Os fluxos leem
    `conversa.apagar` para tirar do resumo o que eles guardam."""
    await sessao_de(conversa).execute(update(Mensagem).where(
        Mensagem.conversa_id == conversa.id,
        or_(Mensagem.direcao == "entrada",
            and_(Mensagem.autor == "sofia", Mensagem.texto_fixo.is_(None))))
        .values(fora_do_modelo=True))
    conversa.apagar = [*conversa.apagar, {"quando": agora().isoformat(), "pedido": pedido}]


# ---------------------------------------------------------------- o turno

def _objeto(propriedades: dict) -> dict:
    return {"type": "object", "additionalProperties": False, "required": list(propriedades),
            "properties": propriedades}


@lru_cache
def _formato(classifica: bool, fixos: tuple[str, ...], botoes: bool) -> dict:
    """O schema estrito da resposta final: `mensagens`, na ordem, cada uma um texto pelo nome (os
    que o fluxo dá na etapa e os textos novos dela) ou uma fala, que pode ir com os botões da
    escolha; na identificação, `o_que_procura` vem antes."""
    fala = {"tipo": {"type": "string", "const": "fala"}, "texto": {"type": "string"}}
    if botoes:
        fala["botoes"] = {"type": "boolean"}
    tipos = [_objeto(fala)]
    if fixos:
        tipos.insert(0, _objeto({"tipo": {"type": "string", "const": "fixo"},
                                 "nome": {"type": "string", "enum": list(fixos)}}))
    campos = {"mensagens": {"type": "array", "items": {"anyOf": tipos}}}
    if classifica:
        campos = {"o_que_procura": {"type": "string",
                                    "enum": [*PROCURA, PERGUNTOU, SEM_PROCURA]}, **campos}
    return {"name": "resposta", "strict": True, "schema": _objeto(campos)}


def _formato_da_vez(conversa: Conversa) -> dict:
    fixos, botoes = _escolhas(conversa)
    return _formato(_classifica(conversa), tuple(fixos + textos_novos_da_etapa(conversa)),
                    bool(botoes))


def _molde(fixos: list[str]) -> dict:
    """A resposta refeita (`REFAZER_COM_ARGUMENTO`): ao menos um texto pelo nome e a pergunta,
    que sai com os botões."""
    return {"name": "resposta", "strict": True, "schema": _objeto({
        "antes": {"type": "string"},
        "fixos": {"type": "array", "minItems": 1, "items": {"type": "string", "enum": fixos}},
        "pergunta": {"type": "string"}})}


def _com_texto_e_escolha(resposta: dict) -> bool:
    mensagens = resposta["mensagens"]
    return any(m["tipo"] == "fixo" and texto(m["nome"]).tipo != "novo" for m in mensagens) \
        and any(m.get("botoes") for m in mensagens)


async def _enviadas(conversa: Conversa, antes: int) -> list[str]:
    """O que saiu neste turno (as saídas depois das `antes` primeiras)."""
    return list((await sessao_de(conversa).scalars(select(Mensagem.texto).where(
        Mensagem.conversa_id == conversa.id, Mensagem.direcao == "saida")
        .order_by(Mensagem.id).offset(antes))).all())


def _tirar_apresentacao(resposta: dict) -> None:
    for m in resposta["mensagens"]:
        if m["tipo"] == "fala":
            m["texto"] = _APRESENTACAO.sub("", m["texto"])


def _refazer(resposta: str, antes: int) -> str | None:
    """O que pedir ao modelo quando a resposta não pode sair: tem valor em reais ou, na abertura de
    um fluxo, só repete a apresentação, que `_enviar` corta."""
    if garantias.tem_valor(resposta):
        return REFAZER_SEM_VALOR
    mensagens = json.loads(resposta)["mensagens"]
    if antes and _abrindo.get() and mensagens and all(
            m["tipo"] == "fala" and _APRESENTACAO.fullmatch(m["texto"].strip()) for m in mensagens):
        return REFAZER_SEM_APRESENTACAO
    return None


async def _enviar(conversa: Conversa, resposta: dict, antes: int, preco: bool = False) -> None:
    """A resposta do turno. Sem a pessoa ter dito o que procura e sem nada enviado no turno, sai
    o texto pronto: a abertura, na primeira mensagem da Sofia; depois, as opções, que encerram
    `o_que_procura`. Se ela só perguntou algo, a resposta sai antes das opções; sem resposta, vale
    o texto pronto. Senão, as mensagens na ordem: o texto pelo nome, que o fluxo manda (o
    texto novo, o núcleo), e a fala, pelas garantias. Da fala não sai a frase que repete um texto
    da mesma resposta (a pergunta com os botões sai inteira), nem a que uma ferramenta já mandou
    neste turno. `preco`: o texto do preço que esperava a apresentação sai depois das falas, e conta
    como enviado."""
    if antes and _abrindo.get():
        _tirar_apresentacao(resposta)
    procura = resposta.get("o_que_procura")
    nada_saiu = await saidas(conversa) == antes and not preco
    if procura != SEM_PROCURA or not nada_saiu:
        botoes = _escolhas(conversa)[1]
        juntos = [m["nome"] for m in resposta["mensagens"] if m["tipo"] == "fixo"]
        for m in resposta["mensagens"]:
            if m["tipo"] == "fixo" and texto(m["nome"]).tipo == "novo":
                await enviar_texto_fixo(conversa, m["nome"])
                continue
            if m["tipo"] == "fixo":
                await fluxo_da(conversa).executar(conversa, "fixo", {"nome": m["nome"]})
                continue
            pergunta = bool(m.get("botoes"))
            fala = m["texto"].strip() if pergunta else garantias.sem_repetir(m["texto"], juntos)
            if fala and fala not in await _enviadas(conversa, antes):
                await enviar_fala(conversa, fala, botoes_de=botoes if pergunta else None)
    if preco:
        await _mandar_preco(conversa)
    encerra = procura not in (None, SEM_PROCURA, PERGUNTOU)
    if procura in (SEM_PROCURA, PERGUNTOU) and nada_saiu:
        encerra = bool(await saidas(conversa))
        await enviar_texto_fixo(conversa, OPCOES if encerra else ABERTURA)
    if encerra:
        conversa.estado.setdefault("nucleo", {})["procura"] = procura
        marcar_estado(conversa)


async def saidas(conversa: Conversa) -> int:
    return await sessao_de(conversa).scalar(select(func.count(Mensagem.id)).where(
        Mensagem.conversa_id == conversa.id, Mensagem.direcao == "saida"))


async def responder(conversa: Conversa, imagem: tuple[bytes, str] | None = None,
                    nota: str | None = None, retomando: bool = False) -> None:
    """Um turno (`_turno`); cada fala que sai nele guarda os prompts que o modelo tinha. A troca
    de fluxo pedida no turno espera a fala dele (`troca_adiada`). `nota`: a instrução do sistema
    que vai no estado só neste turno. `retomando`: a conversa volta de uma dúvida, sem nada novo da
    pessoa, e, a não ser que a pergunta que estava aberta seja uma fala do modelo, só saem textos
    prontos."""
    retomando = retomando and not (conversa.pergunta_pendente or {}).get("fala")
    marca = prompts_da_fala.set(prompts_da_vez(conversa))
    adiada = troca_adiada.set({"conversa": conversa.id} if _adia_a_troca(conversa) else None)
    try:
        await _turno(conversa, imagem, nota, retomando)
    finally:
        troca_adiada.reset(adiada)
        prompts_da_fala.reset(marca)


def _adia_a_troca(conversa: Conversa) -> bool:
    """Na identificação, a fala do modelo (a apresentação, a resposta curta) sai antes de o fluxo
    entrar (decisão 40). Nas outras etapas, a fala antes da troca vai ao ar junto com parceiros
    (`parceiros_no_ar`); antes disso, só no simulador e nos números de teste."""
    return bool(not conversa.fluxo or valores.valor("parceiros_no_ar")
                or valores.numero_de_teste(conversa.telefone or ""))


async def _conferir_crise(conversa: Conversa, mensagens: list[dict]) -> None:
    """O turno acabou com textos prontos, sem o modelo falar: uma última chamada, só com a crise,
    para o risco dito na mesma mensagem. Só vale com as palavras da pessoa (decisão 43)."""
    try:
        r = await openai.responder(mensagens, [CRISE], formato=_formato(False, (), False))
    except openai.FalhaIA:
        log.warning("conversa %s: a conferência da crise falhou", conversa.id)
        await notificar("Conferir uma conversa", "A Sofia não conseguiu conferir se a última mensagem "
                        "trazia risco de vida.", f"/painel/conversas/{conversa.id}")
        return
    trecho = next((c.argumentos.get("trecho") or "" for c in r.chamadas), "").strip()
    if trecho:
        await _executar(conversa, "acionar_crise", {"trecho": trecho})


async def _trocar_depois_da_fala(conversa: Conversa, mensagens: list[dict], antes: int,
                                 retomando: bool = False) -> None:
    """A ferramenta pediu outro fluxo: a fala do modelo deste turno sai primeiro, numa chamada só com
    a ferramenta da crise (vazia, nada sai), e só então a conversa entra no fluxo novo, que fala a sua
    entrada (achado 1 da seção 5.7 do plano de parcerias). `retomando`: a fala não sai."""
    pedido = troca_adiada.get()
    troca_adiada.set(None)
    if not conversa.com_coordenadora:
        fixos, botoes = _escolhas(conversa)
        final = await openai.responder(mensagens, [CRISE], formato=_formato(
            False, tuple(fixos + textos_novos_da_etapa(conversa)), bool(botoes)))
        if final.chamadas:
            await _executar(conversa, "acionar_crise", final.chamadas[0].argumentos)
            return
        resposta = json.loads(final.texto or VAZIA)
        if antes:
            _tirar_apresentacao(resposta)
        if not retomando:
            await _enviar(conversa, resposta, antes, bool(pedido.get("preco")))
    enviadas = await saidas(conversa)
    await mudar_fluxo(conversa, pedido["fluxo"], pedido["origem"])
    await _abrir_pelo_modelo(conversa, enviadas)


async def _abrir_pelo_modelo(conversa: Conversa, enviadas: int) -> None:
    """O fluxo que entra sem mandar nada (a neuro, que não tem texto de abertura) começa pela fala
    do modelo, já com o prompt dele: a pessoa não fica sem resposta. Uma vez por turno: se a
    abertura também não disser nada, `SemResposta`."""
    if conversa.com_coordenadora or await saidas(conversa) > enviadas:
        return
    if _abrindo.get():
        raise SemResposta(f"conversa {conversa.id}")
    marca = _abrindo.set(True)
    try:
        await responder(conversa)
    finally:
        _abrindo.reset(marca)


async def _turno(conversa: Conversa, imagem: tuple[bytes, str] | None,
                 nota: str | None = None, retomando: bool = False) -> None:
    """Um turno: o laço das ferramentas e, no fim, a resposta estruturada (`_formato_da_vez`), que
    sai na ordem. Onde a resposta pode levar texto pelo nome, as ferramentas vão uma por vez: o
    resultado de uma chega antes da decisão seguinte. Se uma ferramenta disse que há textos para
    responder (`RESPONDA_COM`) e a resposta veio sem nenhum texto pelo nome ou sem a pergunta com
    os botões, com o turno ainda sem nada enviado, o modelo refaz uma vez, no molde que exige os
    dois. A crise encerra o turno, sem as outras ferramentas da mesma resposta. Sozinha e sem trecho,
    quase sempre é alarme falso (decisão 43): é confirmada com o modelo uma vez, se ele ainda puder
    chamar ferramentas; se ele insistir ou falhar, é acionada. A ferramenta que já respondeu tudo com
    textos prontos (`ENCERRA`) também encerra o turno, se algo saiu (`_conferir_crise`). Uma delas é a dúvida mandada à coordenadora,
    por isso a última da rodada: o que a pessoa pediu na mesma mensagem (até entrar num fluxo) fica
    para depois da escolha entre continuar e esperar. `retomando`: a fala do modelo não sai; se
    nenhuma ferramenta mandou nada, a pergunta que estava aberta sai de novo. A pessoa nunca fica sem
    resposta: sem nada enviado, uma última chamada sem ferramentas; ainda vazio, `SemResposta`."""
    antes = await saidas(conversa)
    mensagens = await montar(conversa, antes == 0, nota)
    fluxo_antes = conversa.fluxo
    com_texto = False
    resposta, refez, confirmando_crise = json.loads(VAZIA), False, False
    for rodada in range(RODADAS):
        try:
            r = await openai.responder(mensagens, ferramentas_da_vez(conversa), imagem=imagem,
                                       formato=_formato_da_vez(conversa),
                                       uma_por_vez=bool(_escolhas(conversa)[0]))
        except openai.FalhaIA:
            if not confirmando_crise:
                raise
            await acionar_crise(conversa, await _ultima_da_pessoa(conversa))
            return
        imagem = None
        crise = next((c for c in r.chamadas if c.nome == "acionar_crise"), None)
        if crise and len(r.chamadas) == 1 and not (crise.argumentos.get("trecho") or "").strip() \
                and not confirmando_crise and rodada < RODADAS - 1:
            confirmando_crise = True
            log.info("conversa %s: crise sem trecho, a confirmar", conversa.id)
            mensagens += [r.mensagem, {"role": "tool", "tool_call_id": crise.id,
                                       "content": SEM_TRECHO}]
            continue
        if crise:
            await _executar(conversa, crise.nome, crise.argumentos)
            return
        if r.chamadas:
            mensagens.append(r.mensagem)
            encerra = False
            for c in sorted(r.chamadas, key=lambda c: c.nome == "mandar_duvida"):
                resultado = await _executar(conversa, c.nome, c.argumentos)
                com_texto = bool(resultado.get(RESPONDA_COM, com_texto))
                encerra = encerra or bool(resultado.get(ENCERRA))
                mensagens.append({"role": "tool", "tool_call_id": c.id,
                                  "content": json.dumps(resultado, ensure_ascii=False,
                                                        default=str)})
            if (encerra or retomando) and await saidas(conversa) > antes:
                if encerra and not retomando:
                    await _conferir_crise(conversa, mensagens)
                return
            if "fluxo" in (troca_adiada.get() or {}):
                await _trocar_depois_da_fala(conversa, mensagens, antes, retomando)
                return
            if conversa.fluxo != fluxo_antes or conversa.com_coordenadora:
                await _abrir_pelo_modelo(conversa, antes)
                return
            continue
        if r.texto and not refez and (pedido := _refazer(r.texto, antes)):
            refez = True
            mensagens += [r.mensagem, {"role": "system", "content": _prompt(pedido)}]
            continue
        resposta = json.loads(r.texto or VAZIA)
        break
    if retomando and conversa.pergunta_pendente:
        if await saidas(conversa) == antes:
            await repetir_pergunta(conversa)
        return
    if com_texto and await saidas(conversa) == antes and not _com_texto_e_escolha(resposta):
        log.info("conversa %s: resposta sem o texto pelo nome ou sem a escolha; refeita",
                 conversa.id)
        refeita = json.loads((await openai.responder(
            [*mensagens, {"role": "system", "content": _prompt(REFAZER_COM_ARGUMENTO)}], [],
            formato=_molde(_escolhas(conversa)[0]))).texto)
        resposta = {"mensagens": [
            {"tipo": "fala", "texto": refeita["antes"]},
            *({"tipo": "fixo", "nome": n} for n in refeita["fixos"]),
            {"tipo": "fala", "texto": refeita["pergunta"], "botoes": True}]}
    await _enviar(conversa, resposta, antes, (troca_adiada.get() or {}).pop("preco", False))
    if await saidas(conversa) == antes:
        final = await openai.responder(mensagens, [], formato=_formato_da_vez(conversa))
        await _enviar(conversa, json.loads(final.texto or VAZIA), antes)
        if await saidas(conversa) == antes:
            raise SemResposta(f"conversa {conversa.id}")
