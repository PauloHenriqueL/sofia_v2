"""Porta da OpenAI: a resposta do modelo (com ferramentas), a transcrição de áudio e a checagem.

`mensagens` no formato de chat da OpenAI (`{"role": "system" | "user" | "assistant" | "tool",
...}`). Depois de chamadas de ferramenta, o núcleo põe no histórico `Resposta.mensagem` e, para
cada chamada, `{"role": "tool", "tool_call_id": chamada.id, "content": <resultado em JSON>}`.
`ferramentas`: `{"name", "description", "parameters"}` (JSON Schema). Nada de conteúdo vai ao log.
"""

import base64
import json
import logging
from dataclasses import dataclass

import openai

from app.config import settings

log = logging.getLogger(__name__)

TEMPO_LIMITE = 60
EXTENSOES = {"audio/ogg": "ogg", "audio/mpeg": "mp3", "audio/mp4": "m4a", "audio/wav": "wav",
             "audio/webm": "webm", "audio/x-m4a": "m4a"}

_cliente = openai.AsyncOpenAI(api_key=settings.openai_api_key, timeout=TEMPO_LIMITE,
                              max_retries=1)


class FalhaIA(Exception):
    """O modelo não respondeu: erro da OpenAI ou tempo esgotado (`tempo_esgotado`)."""

    def __init__(self, detalhe: str, tempo_esgotado: bool = False):
        super().__init__(detalhe)
        self.tempo_esgotado = tempo_esgotado


@dataclass
class Chamada:
    id: str
    nome: str
    argumentos: dict


@dataclass
class Resposta:
    texto: str | None
    chamadas: list[Chamada]
    mensagem: dict               # a mensagem do assistente, para voltar ao histórico


async def responder(mensagens: list[dict], ferramentas: list[dict], *,
                    imagem: tuple[bytes, str] | None = None,
                    formato: dict | None = None, uma_por_vez: bool = False) -> Resposta:
    """`imagem` = (conteúdo, mime), por exemplo o comprovante: vai junto, como mensagem da
    pessoa, depois das outras. `formato`: o `json_schema` (`{"name", "strict", "schema"}`) da
    resposta final; com ele, `Resposta.texto` é o JSON. `uma_por_vez`: no máximo uma chamada de
    ferramenta por resposta, para o resultado dela chegar antes da decisão seguinte."""
    if imagem:
        conteudo, mime = imagem
        url = f"data:{mime};base64,{base64.b64encode(conteudo).decode()}"
        mensagens = [*mensagens, {"role": "user",
                                  "content": [{"type": "image_url", "image_url": {"url": url}}]}]
    extra = {"tools": [{"type": "function", "function": f} for f in ferramentas]} if ferramentas else {}
    if ferramentas and uma_por_vez:
        extra["parallel_tool_calls"] = False
    if formato:
        extra["response_format"] = {"type": "json_schema", "json_schema": formato}
    if settings.openai_reasoning_effort:
        extra["reasoning_effort"] = settings.openai_reasoning_effort
    try:
        r = await _cliente.chat.completions.create(
            model=settings.openai_model, messages=mensagens, **extra)
    except openai.APITimeoutError as e:
        log.warning("OpenAI: tempo esgotado")
        raise FalhaIA("tempo esgotado", tempo_esgotado=True) from e
    except openai.OpenAIError as e:
        log.warning("OpenAI: %s", type(e).__name__)
        raise FalhaIA(type(e).__name__) from e
    m = r.choices[0].message
    try:
        chamadas = [Chamada(c.id, c.function.name, json.loads(c.function.arguments or "{}"))
                    for c in m.tool_calls or []]
    except json.JSONDecodeError as e:
        log.warning("OpenAI: argumentos de ferramenta fora do JSON")
        raise FalhaIA("argumentos inválidos") from e
    return Resposta(texto=m.content or None, chamadas=chamadas,
                    mensagem=m.model_dump(exclude_none=True, include={"role", "content",
                                                                       "tool_calls"}))


async def transcrever(audio: bytes, mime: str) -> str | None:
    """O texto do áudio, ou None quando não deu para transcrever."""
    extensao = EXTENSOES.get(mime.split(";")[0].strip(), "ogg")
    try:
        r = await _cliente.audio.transcriptions.create(
            model=settings.openai_audio_model, file=(f"audio.{extensao}", audio, mime),
            language="pt")
    except openai.OpenAIError as e:
        log.warning("OpenAI: transcrição falhou (%s)", type(e).__name__)
        return None
    return r.text.strip() or None


async def checar() -> bool:
    """A checagem de 30 em 30 minutos: a chave vale e o modelo existe."""
    try:
        await _cliente.models.retrieve(settings.openai_model)
    except openai.OpenAIError as e:
        log.warning("OpenAI: checagem falhou (%s)", type(e).__name__)
        return False
    return True
