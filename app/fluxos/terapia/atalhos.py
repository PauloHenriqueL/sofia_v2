"""Os atalhos do simulador do painel: o que no atendimento real vem de fora (o pagamento que cai, o
[Aconteceu] do terapeuta, os 60 dias), pelo mesmo caminho de quando acontece."""

from datetime import date, time

from sqlalchemy import select

from app.adaptadores.hamilton import api as hamilton
from app.db import sessao
from app.fluxos.terapia import acompanhamento, avisos, equipe, estado, pagamento
from app.fluxos.terapia.modelos import AvisoEquipe
from app.nucleo import api as nucleo


def lista(conversa) -> list[nucleo.Atalho]:
    if conversa.modo == "equipe":
        return []
    t = conversa.estado.get("terapia") or {}
    calada = "A conversa está com a coordenadora: fica registrado, mas a Sofia não manda mensagem." \
        if conversa.com_coordenadora else None
    outro_adulto = None if estado.para_si(t) or estado.menor(t) else \
        "A terapia é de outra pessoa adulta: fica registrada, mas a Sofia não manda mensagem."
    return [
        nucleo.Atalho("pagamento", "Pagamento realizado", _falta_no_pagamento(t), calada),
        nucleo.Atalho("sessao", "Primeira sessão realizada", _falta_na_sessao(t),
                      outro_adulto or calada),
        nucleo.Atalho("sessenta", "Pular para os 60 dias", _falta_nos_sessenta(conversa, t)),
    ]


def _falta_no_pagamento(t: dict) -> str | None:
    cobranca = t.get("pagamento") or {}
    if cobranca.get("confirmado"):
        return "O pagamento já foi confirmado."
    return None if cobranca.get("mensalidade") else "O link do pagamento ainda não foi gerado."


def _falta_na_sessao(t: dict) -> str | None:
    if t.get("sessao_confirmada"):
        return "A primeira sessão já foi registrada."
    if not t.get("horario") or (t.get("passo") or "").startswith("horario."):
        return "Falta escolher o horário."
    return None


def _falta_nos_sessenta(conversa, t: dict) -> str | None:
    if t.get("sessenta"):
        return "O contato dos 60 dias já foi feito."
    if not t.get("aviso_60_dias"):
        return "Só recebe quem tocou em “Pode perguntar” no começo e faz a terapia para si."
    if not t.get("sessao_confirmada"):
        return "Falta a primeira sessão realizada."
    if conversa.retomada_em:
        return "A pessoa combinou um dia para a Sofia chamar, e o contato espera por ele."
    if conversa.com_coordenadora:
        return "A conversa está com a coordenadora: devolva à Sofia antes."
    return None


async def usar(conversa, chave: str) -> None:
    if chave == "pagamento":
        await pagamento.confirmar(conversa)
    elif chave == "sessao":
        await _sessao(conversa)
    else:
        await acompanhamento.sessenta(conversa)
        await nucleo.cancelar_agendamentos(conversa, "sessenta")


async def _sessao(conversa) -> None:
    """Como `equipe.sessao_aconteceu`, sem o texto ao terapeuta."""
    t = estado.de(conversa)
    marcada = nucleo.no_dia(date.fromisoformat(t["horario"]["data"]),
                            time.fromisoformat(t["horario"]["hora"]))
    quando = min(marcada, nucleo.agora())
    await hamilton.registrar_primeira_sessao(t["paciente_id"], quando)
    await nucleo.cancelar_agendamentos(conversa, "confirmar_sessao")
    async with sessao() as s:
        chaves = (await s.scalars(select(AvisoEquipe.chave).distinct().where(
            AvisoEquipe.conversa_id == conversa.id, AvisoEquipe.tipo == "confirmacao",
            AvisoEquipe.aberto.is_(True)))).all()
    for chave in chaves:
        await avisos.fechar(chave)
    await equipe.sessao_aconteceu_paciente(conversa, quando.date(), t["horario"]["terapeuta"])
