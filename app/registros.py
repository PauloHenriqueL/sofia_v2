"""Registros técnicos: sem o texto das mensagens, sem telefone inteiro e sem CPF (LGPD).

Quem registra passa só ids, tipos e contagens; o filtro abaixo ainda mascara qualquer sequência
de dígitos que pareça telefone ou CPF, para nada escapar por engano."""

import json
import logging
import re

from app.config import config

_CPF = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")
_TELEFONE = re.compile(r"\+?\d[\d ()-]{8,}\d")


def mascarar(texto: str) -> str:
    texto = _CPF.sub("***.***.***-**", texto)
    return _TELEFONE.sub(lambda m: "…" + re.sub(r"\D", "", m.group())[-4:], texto)


def telefone(numero: str) -> str:
    """O final do telefone, para identificar a conversa num registro."""
    return "…" + numero[-4:]


class _Mascara(logging.Filter):
    def filter(self, registro: logging.LogRecord) -> bool:
        if isinstance(registro.args, tuple):
            registro.args = tuple(mascarar(a) if isinstance(a, str) else a for a in registro.args)
        else:
            registro.msg, registro.args = mascarar(registro.getMessage()), None
        return True


class _SemConsulta(logging.Filter):
    """O acesso do uvicorn sem a query string (a verificação do webhook leva o hub.verify_token)."""

    def filter(self, registro: logging.LogRecord) -> bool:
        if isinstance(registro.args, tuple) and len(registro.args) >= 3:
            args = list(registro.args)
            args[2] = str(args[2]).split("?", 1)[0]
            registro.args = tuple(args)
        return True


class _Mascarado(logging.Formatter):
    """Os traços de erro também passam pela máscara (o filtro só vê a mensagem)."""

    def formatException(self, exc_info) -> str:
        return mascarar(super().formatException(exc_info))


class _Json(_Mascarado):
    def format(self, registro: logging.LogRecord) -> str:
        dados = {"quando": self.formatTime(registro), "nivel": registro.levelname,
                 "onde": registro.name, "mensagem": registro.getMessage()}
        if registro.exc_info:
            dados["erro"] = self.formatException(registro.exc_info)
        return json.dumps(dados, ensure_ascii=False)


def configurar() -> None:
    saida = logging.StreamHandler()
    saida.addFilter(_Mascara())
    saida.setFormatter(_Json() if config.log_json
                       else _Mascarado("%(asctime)s %(levelname)s %(name)s: %(message)s"))
    logging.basicConfig(level=config.log_level, handlers=[saida], force=True)
    # Os erros do uvicorn (traços das rotas) passam pela mesma saída mascarada.
    uvicorn = logging.getLogger("uvicorn")
    uvicorn.handlers, uvicorn.propagate = [], True
    acesso = logging.getLogger("uvicorn.access")
    acesso.addFilter(_SemConsulta())
    acesso.addFilter(_Mascara())
