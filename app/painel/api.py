import asyncio
import json
import logging

from pywebpush import WebPushException, webpush
from sqlalchemy import delete, select

from app.config import config
from app.db import sessao
from app.painel.modelos import InscricaoPush, Usuario

log = logging.getLogger(__name__)


async def notificar(titulo: str, corpo: str, url: str) -> None:
    """Manda a notificação com som aos celulares inscritos da equipe (chamado da coordenadora)."""
    if not config.push_notificacoes_ativas:
        return
    async with sessao() as s:
        inscricoes = (
            await s.scalars(
                select(InscricaoPush).join(Usuario, Usuario.id == InscricaoPush.usuario_id).where(Usuario.ativo)
            )
        ).all()
    dados = json.dumps({"titulo": titulo, "corpo": corpo, "url": url})
    vencidas = await asyncio.gather(*(asyncio.to_thread(_enviar, i, dados) for i in inscricoes))
    ids = [i.id for i, vencida in zip(inscricoes, vencidas) if vencida]
    if ids:
        async with sessao() as s:
            await s.execute(delete(InscricaoPush).where(InscricaoPush.id.in_(ids)))
            await s.commit()


def _enviar(inscricao: InscricaoPush, dados: str) -> bool:
    """Envia a uma inscrição; devolve True se o navegador a cancelou e ela deve sair do banco."""
    try:
        webpush(
            {"endpoint": inscricao.endpoint, "keys": {"p256dh": inscricao.p256dh, "auth": inscricao.auth}},
            dados,
            vapid_private_key=config.push_vapid_privada,
            vapid_claims={"sub": config.push_vapid_contato},
            ttl=12 * 3600,
            headers={"Urgency": "high"},
        )
    except WebPushException as erro:
        status = erro.response.status_code if erro.response is not None else None
        if status in (404, 410):
            return True
        log.warning("notificação não entregue (inscrição %s, status %s)", inscricao.id, status)
    return False
