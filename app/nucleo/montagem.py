"""Cada chamada ao modelo (núcleo 2.4): voz + voz do fluxo + prompt da etapa + Fatos + resumo do
estado + mensagens recentes, com as ferramentas da etapa e as gerais do núcleo; o laço das
ferramentas, a decisão 5 e a barreira do valor em reais."""

import json
import logging
from datetime import date

from sqlalchemy import and_, func, or_, select, update

from app.adaptadores.openai import api as openai
from app.nucleo import garantias, valores
from app.nucleo.agenda import programar_retomada
from app.nucleo.conversas import (fluxo_da, fluxos, marcar_estado, mudar_fluxo, sessao_de)
from app.nucleo.coordenadora import acionar_crise, chamar_coordenadora
from app.nucleo.envio import enviar_fala, enviar_texto_fixo
from app.nucleo.modelos import Conversa, Mensagem
from app.nucleo.pendencias import registrar_pedido_dados
from app.nucleo.tempo import agora
from app.nucleo.textos import NOME_FATOS, TextoIndisponivel, texto, usar_textos

log = logging.getLogger(__name__)

MENSAGENS_RECENTES = 30
RODADAS = 6
DIAS = ["segunda-feira", "terça-feira", "quarta-feira", "quinta-feira", "sexta-feira", "sábado",
        "domingo"]
REFAZER_SEM_VALOR = "sistema/refazer_sem_valor"

usar_textos("nucleo/voz", "nucleo/identificacao", NOME_FATOS, REFAZER_SEM_VALOR)


class SemResposta(Exception):
    """O modelo não respondeu (decisão 5): a conversa vai para a coordenadora."""


def _ferramenta(nome: str, descricao: str, propriedades: dict | None = None,
                obrigatorias: list[str] | None = None) -> dict:
    return {"name": nome, "description": descricao, "parameters": {
        "type": "object", "properties": propriedades or {}, "required": obrigatorias or []}}


MOTIVOS_GERAIS = ["pedido_humano", "nao_e_paciente", "outro"]
GERAIS = [
    _ferramenta("acionar_crise", "Risco imediato de vida (de quem escreve ou de outra pessoa). O "
                "sistema manda a mensagem pronta e chama a coordenadora.",
                {"trecho": {"type": "string", "description": "a mensagem que motivou"}}),
    _ferramenta("chamar_coordenadora", "Chama a coordenadora da clínica.",
                {"motivo": {"type": "string", "enum": MOTIVOS_GERAIS},
                 "resumo": {"type": "string", "description": "uma linha, primeira letra "
                                                             "minúscula"}}, ["motivo"]),
    _ferramenta("registrar_pedido_dados", "Pedido da pessoa sobre os próprios dados.",
                {"tipo": {"type": "string", "enum": ["ver", "corrigir", "apagar"]},
                 "pedido": {"type": "string"}}, ["tipo", "pedido"]),
]
DA_VENDA = [
    _ferramenta("programar_retomada", "A pessoa pediu para ser chamada depois.",
                {"quando": {"type": "string", "enum": ["amanha", "semana_que_vem", "mes_que_vem",
                                                       "data"]},
                 "data": {"type": "string", "description": "AAAA-MM-DD, quando ela disse o dia"}},
                ["quando"]),
    _ferramenta("mudar_caminho", "A pessoa passou a procurar outro serviço.",
                {"outro_servico": {"type": "string", "enum": ["terapia", "neuro"]}},
                ["outro_servico"]),
]
DA_IDENTIFICACAO = [
    _ferramenta("registrar_identificacao", "O que a pessoa procura, para quem e como se chama.", {
        "servico": {"type": "string", "enum": ["terapia", "neuro", "parceiros"]},
        "para_quem": {"type": "string", "enum": ["si", "outra_pessoa"]},
        "nome": {"type": "string"},
        "paciente": {"type": "string", "description": "como chamar quem vai ser atendido, com o "
                                                      "possessivo: \"a sua filha\""},
        "idade": {"type": "integer"},
        "menor_de_idade": {"type": "boolean"},
        "mudou": {"type": "boolean", "description": "para quem volta: se o que a traz mudou"}},
        ["servico", "nome"]),
    _ferramenta("como_botao", "A resposta escrita à pergunta sobre o atendimento vale como o toque.",
                {"botao": {"type": "string", "description": "o nome ou Outro assunto"}},
                ["botao"]),
    _ferramenta("enviar_opcoes", "Manda as opções, com os botões."),
    _ferramenta("enviar_mensagem_preco", "Manda a mensagem de preço da terapia."),
]


# ---------------------------------------------------------------- montagem

def _prompt(nome: str) -> str:
    t = texto(nome)
    if not t.disponivel:
        raise TextoIndisponivel(nome)
    return t.montar({})[0][0]


def resumo_do_estado(conversa: Conversa) -> str:
    nucleo = conversa.estado.get("nucleo", {})
    linhas = [
        f"Agora: {DIAS[agora().weekday()]}, {agora():%d/%m/%Y %H:%M} (horário de Brasília)",
        f"Modo: {conversa.modo}",
        f"Nome de quem escreve: {conversa.nome or 'ainda não disse'}",
        f"Fluxo: {conversa.fluxo or 'identificação'}; etapa: {conversa.etapa or '-'}",
    ]
    if ident := nucleo.get("identificacao"):
        linhas.append("Identificação: " + json.dumps(ident, ensure_ascii=False))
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
    linhas = (await sessao_de(conversa).scalars(
        select(Mensagem).where(Mensagem.conversa_id == conversa.id, ~Mensagem.fora_do_modelo,
                               Mensagem.texto.isnot(None))
        .order_by(Mensagem.id.desc()).limit(MENSAGENS_RECENTES))).all()
    saida = []
    for m in reversed(linhas):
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
        da_etapa = da_etapa + DA_VENDA
    nomes = {x["name"] for x in da_etapa}
    return da_etapa + [g for g in GERAIS if g["name"] not in nomes]


async def montar(conversa: Conversa) -> list[dict]:
    sistema = "\n\n".join([_prompt(n) for n in prompts_da_vez(conversa)]
                          + ["Fatos da Allos:\n" + _prompt(NOME_FATOS), resumo_do_estado(conversa)])
    return [{"role": "system", "content": sistema}] + await _recentes(conversa)


# ---------------------------------------------------------------- ferramentas do núcleo

async def _executar(conversa: Conversa, nome: str, args: dict) -> dict:
    f = fluxo_da(conversa)
    if f is not None and nome in {x["name"] for x in f.ferramentas(conversa)}:
        return await f.executar(conversa, nome, args)
    if nome == "acionar_crise":
        await acionar_crise(conversa, args.get("trecho") or await _ultima_da_pessoa(conversa))
        return {"ok": True}
    if nome == "chamar_coordenadora":
        await chamar_coordenadora(conversa, args.get("motivo", "outro"), args.get("resumo", ""))
        return {"ok": True, "conversa_com_a_coordenadora": conversa.com_coordenadora}
    if nome == "registrar_pedido_dados":
        await registrar_pedido_dados(conversa, args.get("tipo", "ver"), args.get("pedido", ""))
        return {"ok": True}
    if nome == "programar_retomada":
        data = date.fromisoformat(args["data"]) if args.get("data") else None
        await programar_retomada(conversa, args.get("quando", "amanha"), data)
        return {"ok": True}
    if nome == "mudar_caminho":
        await mudar_fluxo(conversa, args["outro_servico"], "mudar_caminho")
        return {"ok": True}
    if nome == "registrar_identificacao":
        return await _registrar_identificacao(conversa, args)
    if nome == "como_botao":
        from app.nucleo.chegada import escolher_ficha
        return {"ok": await escolher_ficha(conversa, args.get("botao", ""))}
    if nome == "enviar_opcoes":
        await enviar_texto_fixo(conversa, "identificacao.opcoes")
        return {"ok": True}
    if nome == "enviar_mensagem_preco":
        terapia = fluxos().get("terapia")
        if terapia is not None:
            return await terapia.executar(conversa, "enviar_mensagem_preco", {})
        await enviar_texto_fixo(conversa, "preco.antes_da_apresentacao")
        return {"ok": True}
    log.warning("conversa %s: ferramenta desconhecida %s", conversa.id, nome)
    return {"erro": "ferramenta desconhecida"}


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

async def saidas(conversa: Conversa) -> int:
    return await sessao_de(conversa).scalar(select(func.count(Mensagem.id)).where(
        Mensagem.conversa_id == conversa.id, Mensagem.direcao == "saida"))


async def responder(conversa: Conversa, imagem: tuple[bytes, str] | None = None) -> None:
    """Um turno do modelo. A pessoa nunca fica sem resposta: sem texto depois das ferramentas e
    sem nenhuma mensagem enviada, uma última chamada sem ferramentas; ainda vazio, `SemResposta`."""
    mensagens = await montar(conversa)
    antes = await saidas(conversa)
    fluxo_antes = conversa.fluxo
    fala, refez = None, False
    for _ in range(RODADAS):
        r = await openai.responder(mensagens, ferramentas_da_vez(conversa), imagem=imagem)
        imagem = None
        if r.chamadas:
            mensagens.append(r.mensagem)
            for c in r.chamadas:
                resultado = await _executar(conversa, c.nome, c.argumentos)
                mensagens.append({"role": "tool", "tool_call_id": c.id,
                                  "content": json.dumps(resultado, ensure_ascii=False,
                                                        default=str)})
            if conversa.fluxo != fluxo_antes or conversa.com_coordenadora \
                    or conversa.motivo_coordenadora == "crise":
                return
            continue
        fala = r.texto
        if fala and garantias.tem_valor(fala) and not refez:
            refez = True
            mensagens += [r.mensagem, {"role": "system", "content": _prompt(REFAZER_SEM_VALOR)}]
            continue
        break
    enviou = await saidas(conversa) > antes
    if not (fala and garantias.limpar(conversa, fala)) and not enviou:
        final = await openai.responder(mensagens, [])
        fala = final.texto
        if not (fala and garantias.limpar(conversa, fala)):
            raise SemResposta(f"conversa {conversa.id}")
    if fala:
        await enviar_fala(conversa, fala)
