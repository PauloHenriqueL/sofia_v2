"""Transporte do Hamilton: login JWT (sem refresh), novo login no 401 e erros distintos."""

import asyncio
import logging

import httpx

from app.config import settings

# A busca por telefone leva o número na URL, e o httpx registra cada URL em INFO.
logging.getLogger("httpx").setLevel(logging.WARNING)

log = logging.getLogger(__name__)


class ErroHamilton(Exception):
    def __init__(self, status: int | None, detalhe: str):
        super().__init__(f"Hamilton {status}: {detalhe}")
        self.status = status
        self.detalhe = detalhe


class DadoInvalido(ErroHamilton):
    """400: `erros` traz o corpo do DRF, `{"campo": ["mensagem"]}`."""

    def __init__(self, erros: dict | list):
        super().__init__(400, str(erros))
        self.erros = erros


class NaoEncontrado(ErroHamilton):
    pass


class Conflito(ErroHamilton):
    """409: `detalhe` é a frase escrita pelo Hamilton para a Sofia agir."""


class FalhaAsaas(ErroHamilton):
    """502 de uma rota de cobrança: o Asaas recusou ou está fora do ar."""


class ForaDoAr(ErroHamilton):
    """Sem resposta, tempo esgotado ou erro do próprio Hamilton (5xx)."""


_cliente = httpx.AsyncClient(base_url=settings.hamilton_api_url, timeout=30)
_trava_login = asyncio.Lock()
_token: str | None = None


async def _login(token_vencido: str | None) -> str:
    global _token
    async with _trava_login:
        if _token is None or _token == token_vencido:
            r = await _enviar("POST", "/authentication/token/", json={
                "username": settings.hamilton_username,
                "password": settings.hamilton_password,
            })
            if r.status_code >= 500:
                raise ForaDoAr(r.status_code, "login")
            if r.status_code != 200:
                raise ErroHamilton(r.status_code, "login recusado")
            _token = r.json()["access"]
            log.info("Hamilton: login feito")
        return _token


async def _enviar(metodo: str, caminho: str, **kwargs) -> httpx.Response:
    try:
        return await _cliente.request(metodo, caminho, **kwargs)
    except httpx.HTTPError as e:
        raise ForaDoAr(None, type(e).__name__) from e


def _corpo(r: httpx.Response):
    try:
        return r.json()
    except ValueError:
        return {}


def _detalhe(r: httpx.Response) -> str:
    corpo = _corpo(r)
    return str(corpo.get("detail", "")) if isinstance(corpo, dict) else ""


async def pedir(metodo: str, caminho: str, *, json: dict | None = None,
                params: dict | None = None, ausente_e_normal: bool = False):
    """Faz a chamada e devolve o JSON. Com `ausente_e_normal`, 404 devolve None."""
    token = _token or await _login(None)
    r = await _enviar(metodo, caminho, json=json, params=params,
                      headers={"Authorization": f"Bearer {token}"})
    if r.status_code == 401:
        token = await _login(token)
        r = await _enviar(metodo, caminho, json=json, params=params,
                          headers={"Authorization": f"Bearer {token}"})
    if r.status_code < 300:
        return r.json()
    if r.status_code == 404 and ausente_e_normal:
        return None
    log.warning("Hamilton: %s %s respondeu %s", metodo, caminho, r.status_code)
    if r.status_code == 400:
        raise DadoInvalido(_corpo(r))
    if r.status_code == 404:
        raise NaoEncontrado(404, _detalhe(r))
    if r.status_code == 409:
        raise Conflito(409, _detalhe(r))
    if r.status_code == 502 and caminho.startswith("/api/v1/cobranca/") and _detalhe(r):
        raise FalhaAsaas(502, _detalhe(r))
    if r.status_code >= 500:
        raise ForaDoAr(r.status_code, _detalhe(r))
    raise ErroHamilton(r.status_code, _detalhe(r))
