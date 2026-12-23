"""Porta do WhatsApp (Meta Cloud API): envio e mídia. As rotas do webhook ficam em `rotas.py`.

Com ENVIRONMENT=development nada sai para a Meta: o envio é simulado, registra só o tipo e
devolve um wamid falso. O número ainda atende a Sofia antiga, e nada pode chegar a pessoas reais.
Em qualquer ambiente, o telefone do simulador do painel (DDD 00, que não existe) também é simulado.
"""

import logging
import re
import uuid
from dataclasses import dataclass

import httpx

from app.config import settings

log = logging.getLogger(__name__)

GRAPH = "https://graph.facebook.com/v23.0"
MAX_BOTOES = 3
MAX_TITULO_BOTAO = 20
MAX_TEXTO_INTERATIVO = 1024
MAX_TEXTO = 4096
MAX_OPCOES_LISTA = 10
MAX_TITULO_OPCAO = 24
MAX_VARIAVEL = 1024
JANELA_FECHADA = 131047      # código da Meta: mais de 24 h desde a última mensagem da pessoa
PREFIXO_SIMULADOR = "5500"
# Os números da equipe no simulador: os avisos de uma conversa simulada vão para eles.
TERAPEUTA_NO_SIMULADOR = "5500900000088"
COORDENADORA_NO_SIMULADOR = "5500900000001"
COORDENADORA_NEURO_NO_SIMULADOR = "5500900000002"
EQUIPE_NO_SIMULADOR = {TERAPEUTA_NO_SIMULADOR: "Terapeuta de teste",
                       COORDENADORA_NO_SIMULADOR: "Coordenadora de teste",
                       COORDENADORA_NEURO_NO_SIMULADOR: "Coordenadora da neuro de teste"}

_cliente = httpx.AsyncClient(timeout=30)


class ErroWhatsApp(Exception):
    def __init__(self, detalhe: str, codigo: int | None = None):
        super().__init__(f"WhatsApp {codigo}: {detalhe}")
        self.codigo = codigo

    @property
    def janela_fechada(self) -> bool:
        return self.codigo == JANELA_FECHADA


@dataclass
class BotaoModelo:
    """Parâmetro de um botão do modelo, pela posição dele no modelo. `tipo`: quick_reply (valor =
    payload devolvido no toque) ou url (valor = o final dinâmico do link)."""
    indice: int
    tipo: str
    valor: str


def limpar_variavel(texto: str, maximo: int) -> str:
    """Variável de modelo numa linha só: quebra de linha e tabulação viram espaço, espaços se
    juntam, corta no máximo. Nunca vazia (a Meta recusa): sem conteúdo, vira "-"."""
    limpo = re.sub(r"\s+", " ", texto or "").strip()[:maximo].rstrip()
    return limpo or "-"


def _destino(telefone: str) -> str:
    return "".join(c for c in telefone if c.isdigit())


def simulado(telefone: str) -> bool:
    """Telefone do simulador do painel: nunca vai à Meta."""
    return _destino(telefone).startswith(PREFIXO_SIMULADOR)


def sem_nono_digito(telefone: str) -> str:
    """Só os dígitos, e sem o nono do celular: um número só para as duas formas dele. Vale para o
    celular que já existia com oito dígitos (começava por 6 a 9); nos outros, tirar o 9 daria o
    número de um telefone fixo."""
    digitos = _destino(telefone)
    if len(digitos) == 13 and digitos.startswith("55") and digitos[4] == "9" \
            and digitos[5] in "6789":
        return digitos[:4] + digitos[5:]
    return digitos


def formas_do_numero(telefone: str) -> set[str]:
    """O número com e sem o nono dígito, para buscar no banco."""
    curto = sem_nono_digito(telefone)
    if len(curto) == 12 and curto.startswith("55") and curto[4] in "6789":
        return {curto, f"{curto[:4]}9{curto[4:]}"}
    return {curto}


def mesmo_numero(a: str, b: str) -> bool:
    """Compara telefones tolerando o nono dígito do celular: a Meta às vezes manda
    553183055118 e às vezes 5531983055118 para a mesma pessoa."""
    return sem_nono_digito(a) == sem_nono_digito(b)


def _simulado(telefone: str = "") -> bool:
    return settings.environment == "development" or simulado(telefone)


def _conferir(condicao: bool, problema: str) -> None:
    if not condicao:
        raise ErroWhatsApp(problema)


async def _graph(metodo: str, caminho: str, **kwargs) -> dict:
    try:
        r = await _cliente.request(
            metodo, f"{GRAPH}/{caminho}",
            headers={"Authorization": f"Bearer {settings.whatsapp_token}"}, **kwargs)
    except httpx.HTTPError as e:
        raise ErroWhatsApp(type(e).__name__) from e
    if r.status_code >= 300:
        erro = r.json().get("error", {}) if "json" in r.headers.get("content-type", "") else {}
        log.warning("WhatsApp: %s respondeu %s (código %s)", caminho.split("/")[-1],
                    r.status_code, erro.get("code"))
        raise ErroWhatsApp(erro.get("message", r.reason_phrase), erro.get("code"))
    return r.json()


async def _enviar(telefone: str, tipo: str, conteudo: dict) -> str:
    if _simulado(telefone):
        log.info("WhatsApp simulado: %s", tipo)
        return f"wamid.simulado.{uuid.uuid4().hex}"
    corpo = {"messaging_product": "whatsapp", "recipient_type": "individual",
             "to": _destino(telefone), "type": tipo, tipo: conteudo}
    r = await _graph("POST", f"{settings.whatsapp_phone_number_id}/messages", json=corpo)
    return r["messages"][0]["id"]


async def enviar_texto(telefone: str, texto: str, botoes: list[str] | None = None) -> str:
    """Texto, com até 3 botões de resposta. O id de cada botão é o próprio título, e é ele que
    volta em `MensagemRecebida.botao_id`. Devolve o wamid."""
    if not botoes:
        _conferir(len(texto) <= MAX_TEXTO, "texto acima de 4096 caracteres")
        return await _enviar(telefone, "text", {"body": texto})
    _conferir(len(botoes) <= MAX_BOTOES, "mais de 3 botões")
    _conferir(all(0 < len(b) <= MAX_TITULO_BOTAO for b in botoes), "botão acima de 20 caracteres")
    _conferir(len(texto) <= MAX_TEXTO_INTERATIVO, "texto com botões acima de 1024 caracteres")
    return await _enviar(telefone, "interactive", {
        "type": "button",
        "body": {"text": texto},
        "action": {"buttons": [{"type": "reply", "reply": {"id": b, "title": b}}
                               for b in botoes]},
    })


async def enviar_lista(telefone: str, texto: str, botao: str, opcoes: list[str]) -> str:
    """Mensagem de lista: `botao` abre a lista de até 10 opções (id = título, até 24)."""
    _conferir(0 < len(opcoes) <= MAX_OPCOES_LISTA, "lista sem opções ou com mais de 10")
    _conferir(all(0 < len(o) <= MAX_TITULO_OPCAO for o in opcoes), "opção acima de 24 caracteres")
    _conferir(0 < len(botao) <= MAX_TITULO_BOTAO, "botão da lista acima de 20 caracteres")
    _conferir(len(texto) <= MAX_TEXTO_INTERATIVO, "texto da lista acima de 1024 caracteres")
    return await _enviar(telefone, "interactive", {
        "type": "list",
        "body": {"text": texto},
        "action": {"button": botao,
                   "sections": [{"rows": [{"id": o, "title": o} for o in opcoes]}]},
    })


async def enviar_imagem(telefone: str, png: bytes, legenda: str | None = None) -> str:
    """Imagem PNG (o QR do Pix): sobe a mídia e manda pelo id."""
    if _simulado(telefone):
        log.info("WhatsApp simulado: image")
        return f"wamid.simulado.{uuid.uuid4().hex}"
    midia = await _graph(
        "POST", f"{settings.whatsapp_phone_number_id}/media",
        data={"messaging_product": "whatsapp", "type": "image/png"},
        files={"file": ("imagem.png", png, "image/png")})
    imagem = {"id": midia["id"]}
    if legenda:
        imagem["caption"] = legenda
    return await _enviar(telefone, "image", imagem)


async def enviar_modelo(telefone: str, nome: str, idioma: str, variaveis: list[str],
                        botoes: list[BotaoModelo] | None = None) -> str:
    """Modelo aprovado pela Meta. Toda variável passa por `limpar_variavel`."""
    componentes = []
    if variaveis:
        componentes.append({"type": "body", "parameters": [
            {"type": "text", "text": limpar_variavel(v, MAX_VARIAVEL)} for v in variaveis]})
    for b in botoes or []:
        parametro = ({"type": "payload", "payload": b.valor} if b.tipo == "quick_reply"
                     else {"type": "text", "text": b.valor})
        componentes.append({"type": "button", "sub_type": b.tipo, "index": str(b.indice),
                            "parameters": [parametro]})
    return await _enviar(telefone, "template", {
        "name": nome, "language": {"code": idioma}, "components": componentes})


async def marcar_lida(wamid: str, digitando: bool = False) -> None:
    """Marca a mensagem como lida e, com `digitando`, mostra "digitando…" (até a resposta, ou
    25 s)."""
    if _simulado():
        log.info("WhatsApp simulado: lida")
        return
    corpo = {"messaging_product": "whatsapp", "status": "read", "message_id": wamid}
    if digitando:
        corpo["typing_indicator"] = {"type": "text"}
    await _graph("POST", f"{settings.whatsapp_phone_number_id}/messages", json=corpo)


async def baixar_midia(midia_id: str) -> tuple[bytes, str]:
    """Baixa a mídia recebida (áudio, imagem, documento). Devolve (conteúdo, mime)."""
    info = await _graph("GET", midia_id)
    try:
        r = await _cliente.get(info["url"],
                               headers={"Authorization": f"Bearer {settings.whatsapp_token}"})
    except httpx.HTTPError as e:
        raise ErroWhatsApp(type(e).__name__) from e
    if r.status_code >= 300:
        raise ErroWhatsApp(f"download da mídia respondeu {r.status_code}")
    return r.content, info["mime_type"]
