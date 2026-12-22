"""Webhook da Meta: verificação (GET) e entregas (POST), que viram `MensagemRecebida` para o
núcleo. Responde 200 na hora e processa cada mensagem em segundo plano.

Modo lista (SOFIA_ANTIGA_WEBHOOK_URL preenchida): só os números de teste do painel são atendidos
aqui, e também a resposta (toque em botão ou citação, `context.id`) a uma mensagem que saiu desta
Sofia. Entrega com outra mensagem ou status de outro número, ou sem mensagem nem status, vai
inteira, byte a byte e com a mesma assinatura, à Sofia de hoje."""

import asyncio
import hashlib
import hmac
import json
import logging
from datetime import datetime
from zoneinfo import ZoneInfo

import httpx
from fastapi import APIRouter, HTTPException, Query, Request
from fastapi.responses import PlainTextResponse

from app.config import settings
from app.nucleo.api import MensagemRecebida, enviada_pela_sofia, numero_de_teste, receber

log = logging.getLogger(__name__)

router = APIRouter()

FUSO = ZoneInfo("America/Sao_Paulo")
MIDIAS = {"audio": "audio", "image": "imagem", "document": "documento"}

CABECALHOS_REPASSADOS = ("X-Hub-Signature-256", "Content-Type")

_em_andamento: set[asyncio.Task] = set()
_repasse = httpx.AsyncClient(timeout=15)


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
        resposta_a=(m.get("context") or {}).get("id"),
    )


async def _processar(msg: MensagemRecebida) -> None:
    try:
        await receber(msg)
    except Exception:
        log.exception("Webhook: falha ao processar mensagem do tipo %s", msg.tipo)


async def _repassar(corpo: bytes, cabecalhos: dict[str, str]) -> None:
    try:
        r = await _repasse.post(settings.sofia_antiga_webhook_url, content=corpo,
                                headers=cabecalhos)
    except httpx.HTTPError as erro:
        log.error("Webhook: repasse à Sofia antiga falhou (%s)", type(erro).__name__)
        return
    if r.status_code >= 300:
        log.error("Webhook: a Sofia antiga respondeu %s ao repasse", r.status_code)


async def _daqui(m: dict) -> bool:
    if numero_de_teste(m["from"]):
        return True
    resposta_a = (m.get("context") or {}).get("id")
    return bool(resposta_a) and await enviada_pela_sofia(resposta_a)


def _em_segundo_plano(corotina) -> None:
    tarefa = asyncio.create_task(corotina)
    _em_andamento.add(tarefa)
    tarefa.add_done_callback(_em_andamento.discard)


@router.post("/webhook/whatsapp")
async def entregar(request: Request):
    corpo = await request.body()
    if not _assinatura_confere(corpo, request.headers.get("X-Hub-Signature-256", "")):
        raise HTTPException(403)
    entrega = json.loads(corpo)
    modo_lista = bool(settings.sofia_antiga_webhook_url)
    com_numero, de_fora = False, False
    for entrada in entrega.get("entry", []):
        for mudanca in entrada.get("changes", []):
            valor = mudanca.get("value", {})
            nomes = {c.get("wa_id"): c.get("profile", {}).get("name")
                     for c in valor.get("contacts", [])}
            for st in valor.get("statuses", []):
                com_numero = True
                de_fora |= modo_lista and not numero_de_teste(st.get("recipient_id", ""))
            for m in valor.get("messages", []):
                com_numero = True
                if modo_lista and not await _daqui(m):
                    de_fora = True
                    continue
                _em_segundo_plano(_processar(_traduzir(m, nomes)))
    if modo_lista and (de_fora or not com_numero):
        _em_segundo_plano(_repassar(corpo, {h: v for h in CABECALHOS_REPASSADOS
                                            if (v := request.headers.get(h))}))
    return {"ok": True}
