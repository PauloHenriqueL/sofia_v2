"""Garantias de saída da fala do modelo (núcleo, "O que o código garante"; decisão 12.6).

Nunca valem para texto fixo. O valor em reais é barrado antes (a montagem pede ao modelo que
refaça uma vez); o que ainda vier aqui é cortado."""

import json
import re
import unicodedata

from app.nucleo import textos
from app.nucleo.modelos import Conversa

_VALOR = re.compile(r"R\s?\$\s*\d|\b\d+(?:[.,]\d+)?\s*(?:reais|real)\b|\b\d+,\d{2}\b", re.I)
_MARCADOR = re.compile(r"\{\{[^{}]*\}\}")
_CERCA = re.compile(r"```.*?```", re.S)
_JSON = re.compile(r"\{\s*\"[^{}]*\}|\[\s*\{.*?\}\s*\]", re.S)
_TITULO = re.compile(r"^\s{0,3}#{1,6}\s+", re.M)
_ITEM = re.compile(r"^\s*(?:[-•]|\d+[.)])\s+", re.M)
_FRASE = re.compile(r"(?<=[.!?…])\s+")
_SAUDACAO = (r"(?:Oi|Olá|Ola|Obrigada|Certo|Claro|Perfeito|Combinado|Entendi|Ótimo|Que bom|"
             r"Tudo bem|Pronto|Bom dia|Boa tarde|Boa noite)")
_NOME = r"([A-ZÁÉÍÓÚÂÊÔÃÕÇ][a-záéíóúâêôãõç]+)"
_VOCATIVO = re.compile(rf"\b({_SAUDACAO}),\s+{_NOME}(?=[,!.?])")
TAMANHO_DA_IMITACAO = 10
TAMANHO_DA_REPETICAO = 4

_equipe: set[str] = set()
_trechos: tuple[str, set] = ("", set())


def tem_valor(fala: str) -> bool:
    return bool(_VALOR.search(fala))


def definir_equipe(nomes: set[str]) -> None:
    """Nomes da equipe que não chegam ao paciente (vêm dos contatos do Hamilton)."""
    _equipe.clear()
    _equipe.update(n for n in nomes if n)


def _normal(texto: str) -> list[str]:
    sem_acento = unicodedata.normalize("NFKD", texto.lower()).encode("ascii", "ignore").decode()
    return re.findall(r"[a-z0-9]+", sem_acento)


def _gramas(palavras: list[str], n: int = TAMANHO_DA_IMITACAO) -> set:
    return {tuple(palavras[i:i + n]) for i in range(len(palavras) - n + 1)}


def _trechos_fixos() -> set:
    """Sequências de palavras dos textos fixos e argumentos (refeito quando um texto muda)."""
    global _trechos
    fixos = [t for t in textos.catalogo().values()
             if t.tipo in ("texto", "argumento") and t.partes]
    chave = "".join(t.versao for t in fixos)
    if _trechos[0] != chave:
        _trechos = (chave, set().union(*(_gramas(_normal(p)) for t in fixos for p in t.partes)))
    return _trechos[1]


def _primeiro_nome(nome: str | None) -> str:
    return (nome or "").split(" ")[0].lower()


def _sem_vocativo_errado(fala: str, permitidos: set[str]) -> str:
    """"Oi, Fulana!" com um nome que não apareceu na conversa vira "Oi!"."""
    def trocar(m: re.Match) -> str:
        return m.group(0) if m.group(2).lower() in permitidos else m.group(1)

    return _VOCATIVO.sub(trocar, fala)


def nomes_da_conversa(textos_da_conversa: list[str]) -> set[str]:
    """Os nomes que podem ser vocativo: os que já apareceram na conversa (o que a pessoa disse e
    os textos fixos, que trazem o nome do terapeuta dela)."""
    return {p.lower() for t in textos_da_conversa for p in re.findall(_NOME, t or "")}


def _frase_barrada(frase: str, conversa: Conversa, fixos: set) -> bool:
    if tem_valor(frase):
        return True
    if conversa.modo != "equipe":
        minusculas = frase.lower()
        for nome in _equipe:
            if re.search(rf"\b{re.escape(nome.lower())}\b", minusculas):
                return True
    return bool(_gramas(_normal(frase)) & fixos)


def diz_algo(bolha: str) -> bool:
    """Tem letra, número ou emoji: um pedaço de JSON que sobrou ("{") não sai."""
    return any(c.isalnum() or unicodedata.category(c) == "So" for c in bolha)


def limpar(conversa: Conversa, fala: str, conhecidos: set[str] = frozenset(), *,
           com_botoes: bool = False) -> str:
    """A fala sem JSON, marcadores, formatação que o WhatsApp não lê, valor em reais, nome da
    equipe, vocativo com nome errado e trecho grande copiado de um texto fixo. A cópia não corta a
    fala `com_botoes`: a pergunta repete as palavras da escolha e tem que sair inteira."""
    try:
        json.loads(fala)
        return ""
    except ValueError:
        pass
    fala = _CERCA.sub("", fala)
    fala = _JSON.sub("", fala)
    fala = _MARCADOR.sub("", fala)
    fala = fala.replace("**", "").replace("__", "").replace("`", "")
    fala = _TITULO.sub("", fala)
    fala = _ITEM.sub("", fala)
    permitidos = ({_primeiro_nome(conversa.nome)} | set(conhecidos)) - {""}
    fala = _sem_vocativo_errado(fala, permitidos)
    fixos = set() if com_botoes else _trechos_fixos()
    return _sem_frases(fala, lambda frase: _frase_barrada(frase, conversa, fixos))


def sem_repetir(fala: str, nomes: list[str]) -> str:
    """A fala que sai na mesma resposta que um texto escolhido pelo nome não o repete (prompt das
    objeções: a frase antes do argumento "não repete nem antecipa o argumento"): a frase com
    `TAMANHO_DA_REPETICAO` palavras seguidas de um deles não sai."""
    juntos = set().union(*(_gramas(_normal(p), TAMANHO_DA_REPETICAO)
                           for n in nomes for p in textos.texto(n).partes))
    return _sem_frases(fala, lambda frase: bool(
        _gramas(_normal(frase), TAMANHO_DA_REPETICAO) & juntos))


def _sem_frases(fala: str, barrada) -> str:
    linhas = [" ".join(f for f in _FRASE.split(linha) if not barrada(f)).strip()
              for linha in fala.split("\n")]
    return re.sub(r"\n{3,}", "\n\n", "\n".join(linhas)).strip()
