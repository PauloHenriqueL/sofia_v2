"""Os dois caminhos de envio (decisões 4 e 12) e o envio por modelo da Meta.

Texto fixo: uma citação = uma mensagem, com os botões exatos do arquivo, conferida no envio, sem
bolhas e sem as garantias que cortam. Fala do modelo: passa pelas garantias e vai em bolhas,
divididas pela linha em branco."""

import asyncio
import logging
import re
from contextvars import ContextVar
from dataclasses import asdict

from sqlalchemy import or_, select

from app.adaptadores.whatsapp import api as whatsapp
from app.config import config
from app.db import sessao
from app.nucleo import garantias, valores
from app.nucleo.conversas import numero_de_envio, obter_ou_criar, sessao_de
from app.nucleo.modelos import Agendamento, Conversa, Mensagem
from app.nucleo.tempo import agora, dentro_do_horario, janela_aberta, proximo_inicio
from app.nucleo.textos import (ConferenciaFalhou, conferir_botoes, conferir_envio,
                               montar_modelo, texto)
from app.painel.api import notificar

log = logging.getLogger(__name__)

PAUSA_ENTRE_BOLHAS = 1.2
MAX_BOTOES = 3
# Os únicos textos que saem com a conversa na coordenadora; não mexem na pergunta pendente.
DO_CHAMADO = {"conversa.na_coordenadora", "conversa.na_coordenadora_neuro", "crise.pessoa",
              "coordenadora.chamado_janela_aberta", "duvida.resposta"}
# Avisos à equipe: saem também no modo lista, para quem não está na lista; e também as respostas
# na conversa em modo equipe (o toque no aviso volta para cá pelo context.id).
MODELOS_DA_EQUIPE = {"alerta_thaina", "paciente_novo", "paciente_novo_sem_pagamento",
                     "paciente_menor_de_idade",
                     "confirmacao_primeira_sessao", "mensalidade_em_aberto"}
TEXTO_DA_EQUIPE = "coordenadora.chamado_janela_aberta"
# Os prompts do turno do modelo em curso: cada fala guarda os seus em `Mensagem.dados`, e o painel
# mostra de onde ela veio.
prompts_da_fala: ContextVar[list[str] | None] = ContextVar("prompts_da_fala", default=None)


class JanelaFechada(Exception):
    """Mais de 24 h desde a última mensagem da pessoa: só por modelo da Meta."""


def _pendente(partes: list[str], botoes, lista) -> bool:
    return bool(botoes or lista) or partes[-1].rstrip().endswith("?")


async def _gravar(conversa: Conversa, **campos) -> None:
    s = sessao_de(conversa)
    s.add(Mensagem(conversa_id=conversa.id, direcao="saida", **campos))
    conversa.ultima_mensagem = agora()
    await s.commit()


def _fora_da_lista(telefone: str) -> bool:
    """Modo lista (SOFIA_ANTIGA_WEBHOOK_URL preenchida): quem não está na lista de teste é da
    Sofia antiga, e a nova não manda nada a essa pessoa."""
    if config.sofia_antiga_webhook_url and not valores.numero_de_teste(telefone):
        log.info("modo lista: envio barrado para número fora da lista")
        return True
    return False


def _conferir_janela(conversa: Conversa) -> None:
    if not janela_aberta(conversa.ultima_mensagem_pessoa):
        raise JanelaFechada(f"conversa {conversa.id}")


async def _mandar(telefone: str, conteudo: str, botoes: list[str] | None,
                  lista: list[str] | None) -> str:
    if lista:
        return await whatsapp.enviar_lista(telefone, conteudo, valores.valor("botao_lista"), lista)
    return await whatsapp.enviar_texto(telefone, conteudo, botoes)


async def enviar_texto_fixo(conversa: Conversa, nome: str, marcadores: dict | None = None, *,
                            opcoes: list[str] | None = None) -> None:
    """Manda o texto pelo nome, com os marcadores trocados. `opcoes` só para os textos cujos
    botões ou opções o código monta (horários, fichas, indicações); com mais de três, vira lista.
    Conferência no envio: se o montado não bate com o carregado, nada sai e a equipe é avisada.
    Com a conversa na coordenadora, só saem os textos do chamado, os da crise e a resposta que ela
    deu a uma dúvida."""
    if conversa.com_coordenadora and nome not in DO_CHAMADO:
        log.info("conversa %s na coordenadora: %s não saiu", conversa.id, nome)
        return
    if nome != TEXTO_DA_EQUIPE and conversa.modo != "equipe" and _fora_da_lista(conversa.telefone):
        return
    _conferir_janela(conversa)
    t = texto(nome)
    dados = dict(marcadores or {})
    partes, botoes = t.montar(dados)
    try:
        for i, parte in enumerate(partes):
            conferir_envio(t, i, parte, dados)
        conferir_botoes(t, botoes, dados)
    except ConferenciaFalhou:
        log.error("conferência no envio barrou o texto %s (conversa %s)", nome, conversa.id)
        await notificar("Texto fixo barrado", f"O texto {nome} não saiu: o montado não bate com o "
                                              "carregado.", f"/painel/conversas/{conversa.id}")
        raise
    lista = t.lista
    if t.dinamico and opcoes:
        botoes, lista = (opcoes, None) if len(opcoes) <= MAX_BOTOES else (None, opcoes)
    for i, parte in enumerate(partes):
        ultima = i == len(partes) - 1
        if i:
            await asyncio.sleep(PAUSA_ENTRE_BOLHAS)
        wamid = await _mandar(numero_de_envio(conversa), parte, botoes if ultima else None,
                              lista if ultima else None)
        await _gravar(conversa, autor="sofia", tipo="lista" if ultima and lista else "texto",
                      texto=parte, texto_fixo=nome, versao_texto=t.versao, wamid=wamid,
                      botoes=(botoes or lista) if ultima else None)
    if nome not in DO_CHAMADO:
        conversa.pergunta_pendente = ({"texto_fixo": nome, "marcadores": dados, "opcoes": opcoes}
                                      if _pendente(partes, botoes, lista) else None)


async def enviar_fala(conversa: Conversa, fala: str, *, botoes_de: str | None = None) -> None:
    """A fala do modelo: garantias de saída e bolhas pela linha em branco. `botoes_de`: o texto
    cujos botões vão com a fala (a formulação com [É isso] [Não é bem isso]). Com a conversa na
    coordenadora, não sai."""
    if conversa.com_coordenadora:
        log.info("conversa %s na coordenadora: a fala não saiu", conversa.id)
        return
    if conversa.modo != "equipe" and _fora_da_lista(conversa.telefone):
        return
    _conferir_janela(conversa)
    historico = (await sessao_de(conversa).scalars(select(Mensagem.texto).where(
        Mensagem.conversa_id == conversa.id,
        or_(Mensagem.autor != "sofia", Mensagem.texto_fixo.isnot(None))))).all()
    botoes = texto(botoes_de).botoes if botoes_de else None
    limpa = garantias.limpar(conversa, fala, garantias.nomes_da_conversa(list(historico)),
                             com_botoes=bool(botoes))
    bolhas = [b.strip() for b in re.split(r"\n\s*\n", limpa) if garantias.diz_algo(b)]
    if not bolhas:
        log.warning("conversa %s: a fala ficou vazia depois das garantias", conversa.id)
        return
    for i, bolha in enumerate(bolhas):
        ultima = i == len(bolhas) - 1
        if i:
            await asyncio.sleep(PAUSA_ENTRE_BOLHAS)
        wamid = await whatsapp.enviar_texto(numero_de_envio(conversa), bolha,
                                            botoes if ultima else None)
        await _gravar(conversa, autor="sofia", tipo="texto", texto=bolha, wamid=wamid,
                      botoes=botoes if ultima else None,
                      dados={"prompts": prompts} if (prompts := prompts_da_fala.get()) else None)
    conversa.pergunta_pendente = ({"fala": bolhas[-1], "botoes_de": botoes_de}
                                  if _pendente(bolhas, botoes, None) else None)


async def enviar_modelo_meta(telefone: str, nome_modelo: str, variaveis: list[str], *,
                             a_qualquer_hora: bool = False,
                             botoes: list[whatsapp.BotaoModelo] | None = None) -> bool:
    """Modelo da Meta. False se o modelo não está aprovado (decisão 17): nada sai. Fora do
    horário de envio (e sem `a_qualquer_hora`), fica agendado para o próximo início e devolve
    True. `botoes`: os parâmetros dos botões do modelo (o final do link do `pix_do_mes`). No
    simulador, nada vai à Meta: sai na hora, sem depender da aprovação, com o texto na tela."""
    simulado = whatsapp.simulado(telefone)
    if nome_modelo not in valores.valor("modelos_aprovados") and not simulado:
        log.warning("modelo %s não aprovado: não saiu", nome_modelo)
        return False
    if nome_modelo not in MODELOS_DA_EQUIPE and _fora_da_lista(telefone):
        return False
    inicio, fim = valores.valor("horario_envio_inicio"), valores.valor("horario_envio_fim")
    if not a_qualquer_hora and not simulado and not dentro_do_horario(agora(), inicio, fim):
        async with sessao() as s:
            s.add(Agendamento(tipo="modelo_meta", quando=proximo_inicio(agora(), inicio, fim),
                              dados={"telefone": telefone, "modelo": nome_modelo,
                                     "variaveis": variaveis,
                                     "botoes": [asdict(b) for b in botoes or []]}))
            await s.commit()
        return True
    wamid = await whatsapp.enviar_modelo(telefone, nome_modelo, valores.valor("idioma_modelos"),
                                         variaveis, botoes)
    na_tela, tocaveis = montar_modelo(nome_modelo, variaveis) if simulado else (None, None)
    async with sessao() as s:
        conversa = await obter_ou_criar(s, re.sub(r"\D", "", telefone))
        s.add(Mensagem(conversa_id=conversa.id, direcao="saida", autor="sofia", tipo="modelo",
                       texto=na_tela, botoes=tocaveis, wamid=wamid, fora_do_modelo=simulado,
                       dados={"modelo": nome_modelo, "variaveis": variaveis}))
        await s.commit()
    return True


async def enviada_pela_sofia(wamid: str) -> bool:
    """A mensagem (pelo wamid da Meta) saiu desta Sofia: o toque ou a citação de quem está fora
    da lista de teste volta para cá no modo lista."""
    async with sessao() as s:
        return bool(await s.scalar(select(Mensagem.id).where(Mensagem.wamid == wamid,
                                                             Mensagem.direcao == "saida")))


async def enviar_conteudo(conversa: Conversa, *, texto: str | None = None,
                          imagem: bytes | None = None) -> None:
    """Dado que não é copy: o copia-e-cola do Pix numa bolha só, a imagem do QR (A19). Vai
    como está, sem garantias e sem bolhas."""
    if _fora_da_lista(conversa.telefone):
        return
    _conferir_janela(conversa)
    if texto:
        wamid = await whatsapp.enviar_texto(numero_de_envio(conversa), texto)
        await _gravar(conversa, autor="sofia", tipo="texto", texto=texto, wamid=wamid)
    if imagem:
        wamid = await whatsapp.enviar_imagem(numero_de_envio(conversa), imagem)
        await _gravar(conversa, autor="sofia", tipo="imagem", texto=None, wamid=wamid)


async def enviar_como_pessoa_da_equipe(conversa: Conversa, usuario: str, conteudo: str) -> None:
    """A coordenadora escreve pelo painel: vai como ela escreveu, sem garantias nem bolhas."""
    if _fora_da_lista(conversa.telefone):
        return
    _conferir_janela(conversa)
    wamid = await whatsapp.enviar_texto(numero_de_envio(conversa), conteudo)
    await _gravar(conversa, autor="coordenadora", tipo="texto", texto=conteudo, wamid=wamid,
                  usuario=usuario)
