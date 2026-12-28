"""Pendências da equipe: abertas no Hamilton (que só guarda) e espelhadas aqui para o painel.

Prazo, subida de nível e lembretes são da Sofia (docs/hamilton.md, 7.3)."""

import logging
from datetime import datetime, timedelta

from sqlalchemy import select

from app.adaptadores.hamilton import api as hamilton
from app.db import sessao
from app.nucleo import valores
from app.nucleo.modelos import Conversa, Pendencia
from app.nucleo.tempo import agora
from app.painel.api import notificar

log = logging.getLogger(__name__)

# Ficam só aqui (decisões 22 e 40; D-013); as três últimas avisam a equipe pelo painel ao abrir.
TIPOS_LOCAIS = {"pedido_ferias", "vaga_aberta", "comeca_mais_tarde", "presencial"}
TIPOS_QUE_NOTIFICAM = {"vaga_aberta", "comeca_mais_tarde", "presencial"}


async def abrir_pendencia(conversa: Conversa | None, chave: str, quem: str,
                          prazo: datetime | None, dados: dict) -> int:
    """Abre a pendência (ou devolve a que já existe com a chave). Em `dados`: `tipo`,
    `descricao` (uma linha), `terapeuta` e `paciente` (ids do Hamilton) e o que mais o painel
    mostrar. Os `TIPOS_LOCAIS` não vão ao Hamilton."""
    tipo = dados.get("tipo", chave.split(":")[0])
    descricao = str(dados.get("descricao", tipo))[:255]
    async with sessao() as s:
        existente = await s.scalar(select(Pendencia).where(Pendencia.chave == chave))
        if existente is not None:
            return existente.id
        p = Pendencia(conversa_id=conversa.id if conversa else None, chave=chave, tipo=tipo,
                      descricao=descricao, quem=quem, prazo=prazo, dados=dados)
        if tipo not in TIPOS_LOCAIS:
            try:
                h = await hamilton.abrir_pendencia(
                    chave, tipo, descricao, quem, prazo or agora(),
                    terapeuta=dados.get("terapeuta"), paciente=dados.get("paciente"))
                p.hamilton_id = h.pendencia_id
            except hamilton.ErroHamilton as erro:
                log.warning("pendência %s não abriu no Hamilton (%s); fica só no painel",
                            tipo, erro.status)
        s.add(p)
        await s.commit()
    if tipo in TIPOS_QUE_NOTIFICAM:
        await notificar(f"Pendência: {tipo}", descricao, "/painel/pendencias")
    return p.id


async def _fechar(p: Pendencia, resolucao: str, usuario: str | None) -> None:
    p.aberta = False
    p.fechada_em = agora()
    p.resolucao = resolucao[:255]
    p.resolvida_por = usuario
    if p.hamilton_id:
        try:
            await hamilton.fechar_pendencia(p.hamilton_id, p.resolucao)
        except hamilton.ErroHamilton as erro:
            log.warning("pendência %s não fechou no Hamilton (%s)", p.id, erro.status)


async def fechar_pendencia(chave: str, resolucao: str = "Resolvida pela conversa com a Sofia.",
                           usuario: str | None = None) -> None:
    async with sessao() as s:
        p = await s.scalar(select(Pendencia).where(Pendencia.chave == chave, Pendencia.aberta))
        if p is not None:
            await _fechar(p, resolucao, usuario)
            await s.commit()


async def subir_pendencia(conversa: Conversa | None, chave: str, nova_chave: str, quem: str,
                          prazo: datetime | None, dados: dict) -> int:
    """Sobe de nível: fecha a pendência e abre a do próximo nível (outra chave, outro `quem`)."""
    await fechar_pendencia(chave, f"Passou para o nível seguinte ({quem}).")
    return await abrir_pendencia(conversa, nova_chave, quem, prazo, dados)


async def registrar_pedido_dados(conversa: Conversa, tipo: str, pedido: str) -> int:
    """Pedido sobre os próprios dados (ver, corrigir, apagar): pendência do encarregado, com prazo
    de 15 dias. Pedido para apagar o que a pessoa contou para na hora de ir ao modelo."""
    from app.nucleo.montagem import tirar_do_modelo

    if tipo == "apagar":
        await tirar_do_modelo(conversa, pedido)
    prazo = agora() + timedelta(days=valores.valor("pedido_dados_dias"))
    return await abrir_pendencia(conversa, f"pedido_dados:{conversa.id}:{agora():%Y%m%d%H%M%S}",
                                 "encarregado_dados", prazo,
                                 {"tipo": "pedido_dados", "descricao": f"Pedido para {tipo} os "
                                  f"dados: {pedido}", "pedido": tipo})


# ---------------------------------------------------------------- painel

async def listar_pendencias(filtro: dict | None = None) -> list[Pendencia]:
    """Filtro: `aberta` (padrão True), `tipo`, `quem`, `conversa_id`."""
    filtro = filtro or {}
    consulta = select(Pendencia).order_by(Pendencia.aberta.desc(), Pendencia.aberta_em.desc())
    if filtro.get("aberta", True) is not None:
        consulta = consulta.where(Pendencia.aberta == filtro.get("aberta", True))
    for campo in ("tipo", "quem", "conversa_id"):
        if filtro.get(campo) is not None:
            consulta = consulta.where(getattr(Pendencia, campo) == filtro[campo])
    async with sessao() as s:
        return list((await s.scalars(consulta)).all())


async def resolver_pendencia(pendencia_id: int, usuario: str, nota: str) -> None:
    """Resolver um chamado devolve a conversa à Sofia, como fechar o chamado no Hamilton. A dúvida
    não passou a conversa: resolvê-la não muda com quem ela está."""
    from app.nucleo import duvida
    from app.nucleo.coordenadora import devolver

    async with sessao() as s:
        p = await s.get(Pendencia, pendencia_id)
        if p is None or not p.aberta:
            return
        await _fechar(p, nota or "Resolvida no painel.", usuario)
        await s.commit()
    if p.dados.get("motivo") == "duvida":
        await duvida.resolvida(p.conversa_id)
    elif p.tipo == "chamado_coordenadora" and p.conversa_id:
        await devolver(p.conversa_id, usuario)
