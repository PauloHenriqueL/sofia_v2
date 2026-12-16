"""Webhook da Meta: verificação (GET) e entregas (POST), que viram `MensagemRecebida` para o
núcleo. Responde 200 na hora e processa cada mensagem em segundo plano."""

import asyncio
import hashlib
import hmac
import json
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import PlainTextResponse

from app.config import settings
from app.nucleo.api import MensagemRecebida, receber

log = logging.getLogger(__name__)

router = APIRouter()

FUSO = ZoneInfo("America/Sao_Paulo")
MIDIAS = {"audio": "audio", "image": "imagem", "document": "documento"}

_em_andamento: set[asyncio.Task] = set()


@router.get("/webhook/whatsapp")
async def verificar(modo: str = Query("", alias="hub.mode"),
                    token: str = Query("", alias="hub.verify_token"),
                    desafio: str = Query("", alias="hub.challenge")):
    esperado = settings.whatsapp_verify_token.encode()
    if modo == "subscribe" and esperado and hmac.compare_digest(token.encode(), esperado):
        return PlainTextResponse(desafio)
    raise HTTPException(403)


def _assinatura_confere(corpo: bytes, assinatura: str) -> bool:
    esperada = "sha256=" + hmac.new(settings.whatsapp_app_secret.encode(), corpo,
                                    hashlib.sha256).hexdigest()
    return bool(settings.whatsapp_app_secret) and hmac.compare_digest(esperada.encode(),
                                                                     assinatura.encode())


def _traduzir(m: dict, nomes: dict[str, str]) -> MensagemRecebida:
    tipo_meta = m.get("type")
    conteudo = m.get(tipo_meta) or {}
    tipo, texto, botao_id, midia_id, mime = "outro", None, None, None, None
    if tipo_meta == "text":
        tipo, texto = "texto", conteudo.get("body")
    elif tipo_meta == "interactive" and conteudo.get("type") in ("button_reply", "list_reply"):
        resposta = conteudo[conteudo["type"]]
        tipo = "botao" if conteudo["type"] == "button_reply" else "lista"
        texto, botao_id = resposta.get("title"), resposta.get("id")
    elif tipo_meta == "button":
        tipo, texto, botao_id = "botao", conteudo.get("text"), conteudo.get("payload")
    elif tipo_meta in MIDIAS:
        tipo, midia_id, mime = MIDIAS[tipo_meta], conteudo.get("id"), conteudo.get("mime_type")
        texto = conteudo.get("caption")
    elif tipo_meta == "reaction":
        tipo, texto = "reacao", conteudo.get("emoji")
    return MensagemRecebida(
        telefone=m["from"],
        wamid=m["id"],
        quando=datetime.fromtimestamp(int(m["timestamp"]), FUSO),
        tipo=tipo,
        texto=texto,
        botao_id=botao_id,
        midia_id=midia_id,
        mime=mime,
        nome_perfil=nomes.get(m["from"]),
    )


async def _processar(msg: MensagemRecebida) -> None:
    try:
        await receber(msg)
    except Exception:
        log.exception("Webhook: falha ao processar mensagem do tipo %s", msg.tipo)


@router.post("/webhook/whatsapp")
async def entregar(request: Request):
    corpo = await request.body()
    if not _assinatura_confere(corpo, request.headers.get("X-Hub-Signature-256", "")):
        raise HTTPException(403)
    entrega = json.loads(corpo)
    for entrada in entrega.get("entry", []):
        for mudanca in entrada.get("changes", []):
            valor = mudanca.get("value", {})
            nomes = {c.get("wa_id"): c.get("profile", {}).get("name")
                     for c in valor.get("contacts", [])}
            for m in valor.get("messages", []):
                tarefa = asyncio.create_task(_processar(_traduzir(m, nomes)))
                _em_andamento.add(tarefa)
                tarefa.add_done_callback(_em_andamento.discard)
    return {"ok": True}
