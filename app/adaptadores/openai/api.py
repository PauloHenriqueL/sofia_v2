"""Porta da OpenAI: a resposta do modelo (com ferramentas), a transcrição de áudio e a checagem.

A resposta vem da Responses API, sem nada guardado na OpenAI (`store=False`). `mensagens`:
`{"role": "system" | "user" | "assistant", "content"}`. Depois de chamadas de ferramenta, o núcleo
põe no histórico `Resposta.mensagem`, que leva os itens de saída inteiros (o raciocínio e as
chamadas), e, para cada chamada, `{"role": "tool", "tool_call_id": chamada.id, "content":
<resultado em JSON>}`. `ferramentas`: `{"name", "description", "parameters"}` (JSON Schema). Nada de
conteúdo vai ao log.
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
    """O modelo não respondeu: erro da OpenAI, tempo esgotado (`tempo_esgotado`), resposta
    incompleta ou recusa."""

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
    entrada = _entrada(mensagens)
    if imagem:
        conteudo, mime = imagem
        url = f"data:{mime};base64,{base64.b64encode(conteudo).decode()}"
        entrada.append({"role": "user", "content": [{"type": "input_image", "image_url": url}]})
    extra = {}
    if ferramentas:
        extra["tools"] = [{"type": "function", "strict": False, **f} for f in ferramentas]
        if uma_por_vez:
            extra["parallel_tool_calls"] = False
    if formato:
        extra["text"] = {"format": {"type": "json_schema", **formato}}
    if settings.openai_reasoning_effort:
        extra["reasoning"] = {"effort": settings.openai_reasoning_effort}
    try:
        r = await _cliente.responses.create(
            model=settings.openai_model, input=entrada, store=False,
            include=["reasoning.encrypted_content"], **extra)
    except openai.APITimeoutError as e:
        log.warning("OpenAI: tempo esgotado")
        raise FalhaIA("tempo esgotado", tempo_esgotado=True) from e
    except openai.OpenAIError as e:
        log.warning("OpenAI: %s (%s)", type(e).__name__, getattr(e, "code", None))
        raise FalhaIA(type(e).__name__) from e
    if r.status != "completed":
        motivo = r.error.code if r.error else r.incomplete_details and r.incomplete_details.reason
        log.warning("OpenAI: resposta %s (%s)", r.status, motivo)
        raise FalhaIA(f"resposta {r.status}")
    partes = [c for o in r.output if o.type == "message" for c in o.content]
    if any(c.type == "refusal" for c in partes):
        log.warning("OpenAI: o modelo recusou responder")
        raise FalhaIA("recusa")
    try:
        chamadas = [Chamada(o.call_id, o.name, json.loads(o.arguments or "{}"))
                    for o in r.output if o.type == "function_call"]
    except json.JSONDecodeError as e:
        log.warning("OpenAI: argumentos de ferramenta fora do JSON")
        raise FalhaIA("argumentos inválidos") from e
    # O modelo pode mandar mais de uma mensagem; a última é a resposta final.
    return Resposta(texto=partes[-1].text or None if partes else None, chamadas=chamadas,
                    mensagem={"role": "assistant",
                              "itens": [o.to_dict(exclude_none=True) for o in r.output]})


def _entrada(mensagens: list[dict]) -> list[dict]:
    """O histórico do núcleo nos itens da Responses API."""
    itens = []
    for m in mensagens:
        if "itens" in m:
            itens += m["itens"]
        elif m["role"] == "tool":
            itens.append({"type": "function_call_output", "call_id": m["tool_call_id"],
                          "output": m["content"]})
        else:
            itens.append(m)
    return itens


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
