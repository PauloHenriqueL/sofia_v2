"""As fichas dos parceiros (`regras/fluxos/parceiros/fichas/*.md`, menos `modelo.md`): a tabela de
cada uma, lida como está. Até o painel ter a tela das fichas, elas são estes arquivos (5.3 do
plano de parcerias), e mudar uma pede nova subida."""

import re
import unicodedata
from dataclasses import dataclass, field
from functools import cache
from pathlib import Path

PASTA = Path(__file__).resolve().parents[3] / "regras/fluxos/parceiros/fichas"
MODELO = "modelo.md"
MODELOS_DE_PAGAMENTO = {"paga tudo": "paga_tudo", "desconto em folha": "desconto_em_folha"}
_URL = re.compile(r"https?://\S+")
_ASPAS = re.compile(r"[\"“]([^\"”]+)[\"”]")


@dataclass(frozen=True)
class Ficha:
    slug: str                    # o nome do arquivo, sem .md
    nome: str                    # {{parceiro}}: "Profectum", "Prefeitura de Materlândia"
    modelo: str                  # paga_tudo | desconto_em_folha
    valor: int                   # {{valor}}: a parte da pessoa por mês
    link_url: str | None         # {{link_captacao}}
    link_texto: str | None       # o texto pronto do link, que o código reconhece
    dispensa_pelo_link: bool     # quem veio pelo link não confirma o vínculo
    ativa: bool
    campos: dict = field(default_factory=dict)  # a tabela inteira, para o resumo do modelo


def normalizar(texto: str) -> str:
    sem_acento = unicodedata.normalize("NFKD", texto).encode("ascii", "ignore").decode()
    return " ".join(re.sub(r"[^\w\s]", " ", sem_acento.casefold()).split())


def _tabela(texto: str) -> tuple[str, dict[str, str]]:
    nome, campos = "", {}
    for linha in texto.splitlines():
        colunas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if not linha.startswith("|") or len(colunas) < 2 or set(colunas[0]) <= {"-"}:
            continue
        if colunas[0] == "Campo":
            nome = colunas[1]
        else:
            campos[colunas[0]] = colunas[1]
    return nome, campos


def _ler(arquivo: Path) -> Ficha | None:
    nome, campos = _tabela(arquivo.read_text(encoding="utf-8"))
    modelo = MODELOS_DE_PAGAMENTO.get(campos.get("Modelo de pagamento", "").strip().lower())
    if not nome or modelo is None:
        return None
    valor = re.search(r"\d+", campos.get("Valor da pessoa", ""))
    link = campos.get("Link de captação", "")
    url = _URL.search(link)
    texto = _ASPAS.search(link)
    return Ficha(
        slug=arquivo.stem, nome=nome, modelo=modelo, valor=int(valor.group()) if valor else 0,
        link_url=url.group().rstrip(".,;") if url else None,
        link_texto=texto.group(1).strip() if texto else None,
        dispensa_pelo_link=campos.get("Confirma o vínculo", "").lower().startswith("só quem não"),
        ativa=campos.get("Situação", "").strip().lower().startswith("ativ"), campos=campos)


@cache
def todas() -> tuple[Ficha, ...]:
    return tuple(f for a in sorted(PASTA.glob("*.md")) if a.name != MODELO
                 if (f := _ler(a)) is not None)


def ativas() -> list[Ficha]:
    return [f for f in todas() if f.ativa]


def por_slug(slug: str | None) -> Ficha | None:
    return next((f for f in todas() if f.slug == slug), None)


def por_nome(nome: str | None) -> Ficha | None:
    """O parceiro pelo nome que o modelo deu (como na lista dos ativos, com folga de acento,
    maiúscula e "Prefeitura de")."""
    alvo = normalizar(nome or "")
    if not alvo:
        return None
    for f in ativas():
        if normalizar(f.nome) == alvo:
            return f
    achadas = [f for f in ativas() if alvo in normalizar(f.nome) or normalizar(f.nome) in alvo]
    return achadas[0] if len(achadas) == 1 else None


def pelo_link(mensagens: list[str]) -> Ficha | None:
    """O parceiro cujo texto pronto do link está numa das mensagens da pessoa."""
    textos = [normalizar(m) for m in mensagens if m]
    for f in ativas():
        if f.link_texto and any(normalizar(f.link_texto) in t for t in textos):
            return f
    return None
