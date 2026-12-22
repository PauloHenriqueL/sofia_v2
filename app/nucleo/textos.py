"""Carregador dos textos fixos, argumentos, prompts e Fatos (decisões 12 e 23).

Cada texto fica exatamente como está no arquivo: só sai o "> " do começo de cada linha do bloco
citado (a linha "> " vazia é linha em branco). O que a equipe salvou no painel vale por cima.
Na montagem, o código troca os marcadores `{{...}}` e os valores de preço que os textos mostram
(tabela "Marcadores" dos textos da terapia) pelos do painel, e nada mais. Os textos novos que a
equipe cria no painel (decisão 36, `textos_novos`) entram no catálogo como tipo "novo"."""

import ast
import hashlib
import logging
import re
import unicodedata
from dataclasses import dataclass, field, replace
from pathlib import Path

from sqlalchemy import select

from app.db import sessao
from app.nucleo import valores
from app.nucleo.modelos import TextoEditado, TextoNovo

log = logging.getLogger(__name__)

RAIZ = Path(__file__).resolve().parents[2]
REGRAS = RAIZ / "regras"
ARQUIVOS_DE_TEXTOS = ["nucleo/textos-fixos.md", "fluxos/terapia/textos-fixos.md",
                      "fluxos/neuro/textos-fixos.md", "fluxos/parceiros/textos-fixos.md"]
# O banco da terapia e o que o fluxo de parceiros junta a ele (A15 do plano de parcerias).
ARQUIVOS_DE_ARGUMENTOS = ["fluxos/terapia/argumentos.md", "fluxos/parceiros/argumentos.md"]
FATOS = "nucleo/fatos-da-allos.md"
CONTRATOS = "implementacao/contratos.md"
NOME_FATOS = "fatos"
SISTEMA = "sistema.md"
VALOR_NOS_FATOS = "o valor da mensagem de preço"
NO_PAINEL = "painel"

MAX_BOTOES = 3
MAX_BOTAO = 20
MAX_COM_BOTOES = 1024
MAX_OPCOES = 10
MAX_OPCAO = 24
LISTA_DE_NOTAS = [str(n) for n in range(1, 11)]

# Os preços que os textos mostram com o valor de hoje e o valor do painel que entra no lugar.
CHAVES_DE_PRECO = ["mensalidade_clinica_allos", "sessao_clinica_allos",
                   "mensalidade_clinica_escola", "sessao_clinica_escola",
                   "mensalidade_faixa_1", "sessao_faixa_1", "mensalidade_faixa_2",
                   "sessao_faixa_2", "teto_faixa_3", "sessao_faixa_3"]

_MARCADOR = re.compile(r"\{\{([^{}]+)\}\}")
_PRECO = re.compile(r"R\$ (\d+)")
_CABECALHO = re.compile(r"^#{3,4} `([^`]+)`(.*)$")
_ARGUMENTO = re.compile(r"^- `([^`]+)`(?: · (.*))?$")
_BOLHA = re.compile(r"^Bolha \d+:$")
_NOME_NA_LINHA = re.compile(r"`([a-z0-9_]+(?:\.[a-z0-9_]+)?)`")
_BOTOES = re.compile(r"^\*\*Bot(?:ões|ão):\*\*\s*(.*)$")
_MODELO = re.compile(r"\*\*Modelo da Meta:\*\*\s*`([^`]+)`")


class TextoInvalido(Exception):
    def __init__(self, problemas: list[str]):
        super().__init__("; ".join(problemas))
        self.problemas = problemas


class TextoIndisponivel(Exception):
    """Texto "a escrever" ou prompt não escrito: o caso vai para a coordenadora (decisão 24)."""


class ConferenciaFalhou(Exception):
    """O texto montado não bate com o carregado (decisão 12.4): não sai."""


@dataclass
class Texto:
    nome: str
    tipo: str                       # texto | argumento | motivo | prompt | fatos | novo
    arquivo: str
    partes: list[str] | None        # uma citação = uma mensagem; None: não disponível
    botoes: list[str] | None = None
    lista: list[str] | None = None  # opções fixas da lista (as notas de 1 a 10)
    dinamico: bool = False          # botões ou opções vêm do código (horários, fichas, indicações)
    modelo_meta: str | None = None
    quando: str = ""
    grupo: str | None = None        # argumentos: a objeção, com o número ("3. Quem atende")
    pacote: list[str] | None = None  # as partes do arquivo, para comparar e voltar
    botoes_pacote: list[str] | None = None
    editado: bool = False
    versao: str = ""
    marcadores_do_pacote: set[str] = field(default_factory=set)
    etapas: list[str] = field(default_factory=list)  # textos novos: as etapas em que o modelo o vê

    @property
    def disponivel(self) -> bool:
        return self.partes is not None

    @property
    def conteudo(self) -> str | None:
        """O texto inteiro (prompts, Fatos e textos de uma mensagem só)."""
        return "\n\n".join(self.partes) if self.partes is not None else None

    @property
    def marcadores(self) -> set[str]:
        return _marcadores(self.partes, self.botoes)

    def montar(self, marcadores: dict | None = None) -> tuple[list[str], list[str] | None]:
        """As mensagens e os botões (da última) com os marcadores trocados. Os valores do painel
        podem vir em `marcadores` (o valor que a pessoa viu vale 60 dias)."""
        if self.partes is None:
            raise TextoIndisponivel(self.nome)
        dados = marcadores or {}
        precos = self.tipo != "prompt"
        return ([_trocar(_com_linhas(self, p, dados), dados, precos) for p in self.partes],
                [_trocar(b, dados, True) for b in self.botoes] if self.botoes else None)


_catalogo: dict[str, Texto] = {}

# D-010: nestes textos, as linhas numeradas do arquivo são exemplo; entram as `linhas` do fluxo.
TEXTOS_COM_LINHAS = {"horario.lista"}
# A contração com o artigo do marcador: "da sua filha", "pro seu pai".
_ANTES_DO_ARTIGO = re.compile(r"\b(?:(d)e|(pr)a) (?=\{\{paciente\}\})")
_LINHAS_NUMERADAS = re.compile(r"(?m)^\d+\. .*(?:\n\d+\. .*)*")


def _com_linhas(t: Texto, parte: str, dados: dict) -> str:
    if dados.get("nome") == "":  # sem o nome nem o do perfil, "Oi!", como no lembrete geral
        parte = parte.replace("Oi, {{nome}}!", "Oi!")
    if re.match(r"[ao]s? ", str(dados.get("paciente") or "")):  # "de a sua filha", "pra o seu pai"
        parte = _ANTES_DO_ARTIGO.sub(lambda m: m.group(1) or m.group(2), parte)
    if t.nome not in TEXTOS_COM_LINHAS:
        return parte
    if not dados.get("linhas"):
        raise ConferenciaFalhou(f"{t.nome}: sem as linhas, sairia o exemplo do arquivo")
    bloco = "\n".join(f"{i}. {linha}" for i, linha in enumerate(dados["linhas"], 1))
    return _LINHAS_NUMERADAS.sub(lambda _: bloco, parte, count=1)


def texto(nome: str) -> Texto:
    return _catalogo[nome]


def catalogo() -> dict[str, Texto]:
    return _catalogo


def argumentos() -> list[Texto]:
    """O banco de argumentos, na ordem do arquivo (a ordem de preferência de cada grupo)."""
    return [t for t in _catalogo.values() if t.tipo == "argumento"]


# ---------------------------------------------------------------- montagem

def _formatar(v) -> str:
    if isinstance(v, int) and not isinstance(v, bool):
        return f"{v:,}".replace(",", ".")
    return "" if v is None else str(v)


def _valor_do_marcador(nome: str, dados: dict) -> str:
    if nome in dados:
        return _formatar(dados[nome])
    if nome in valores.SEMENTES:
        return _formatar(valores.valor(nome))
    raise ConferenciaFalhou(f"marcador sem valor: {nome}")


def _preco_de_hoje() -> dict[str, str]:
    return {_formatar(valores.SEMENTES[c]): c for c in CHAVES_DE_PRECO}


def _trocar(conteudo: str, dados: dict, com_precos: bool) -> str:
    precos = _preco_de_hoje()
    partes = []
    for i, trecho in enumerate(_MARCADOR.split(conteudo)):
        if i % 2:
            # Prompt: só os valores do painel entram; o resto ("Chamar {{paciente}}") o modelo lê.
            conhecido = com_precos or trecho in dados or trecho in valores.SEMENTES
            partes.append(_valor_do_marcador(trecho, dados) if conhecido else f"{{{{{trecho}}}}}")
        elif com_precos:
            partes.append(_PRECO.sub(
                lambda m: "R$ " + _valor_do_marcador(precos[m.group(1)], dados)
                if m.group(1) in precos else m.group(), trecho))
        else:
            partes.append(trecho)
    return "".join(partes)


def montar_modelo(nome_modelo: str, variaveis: list[str]) -> tuple[str, list[str] | None]:
    """O texto e os botões de um modelo da Meta, para o simulador. Sem o texto no catálogo, o nome
    do modelo e as variáveis."""
    t = next((t for t in _catalogo.values() if t.modelo_meta == nome_modelo and t.disponivel), None)
    nomes = _MARCADOR.findall(t.partes[0]) if t else []
    if len(nomes) != len(variaveis):  # um marcador repetido é uma variável só
        nomes = list(dict.fromkeys(nomes))
    if t is None or len(nomes) != len(variaveis):
        return f"[{nome_modelo}] " + " · ".join(variaveis), None
    partes, botoes = t.montar(dict(zip(nomes, variaveis)))
    return partes[0], botoes


def conferir_envio(t: Texto, parte: int, montado: str, dados: dict) -> None:
    """Conferência no envio (12.4), feita por outro caminho: o texto carregado, trecho a trecho,
    com cada marcador e cada preço no valor pedido, tem de ser igual ao montado."""
    precos = _preco_de_hoje()
    esperado = []
    for i, trecho in enumerate(_MARCADOR.split(_com_linhas(t, t.partes[parte], dados))):
        if i % 2:
            esperado.append(_valor_do_marcador(trecho, dados))
            continue
        fim = 0
        for m in _PRECO.finditer(trecho):
            if m.group(1) in precos:
                esperado += [trecho[fim:m.start()], "R$ ",
                             _valor_do_marcador(precos[m.group(1)], dados)]
                fim = m.end()
        esperado.append(trecho[fim:])
    if montado != "".join(esperado):
        raise ConferenciaFalhou(f"{t.nome}: o texto montado não bate com o carregado")


def conferir_botoes(t: Texto, botoes: list[str] | None, dados: dict) -> None:
    if (botoes or None) != ([_trocar(b, dados, True) for b in t.botoes] if t.botoes else None):
        raise ConferenciaFalhou(f"{t.nome}: os botões não batem com os do texto")


# ---------------------------------------------------------------- leitura dos arquivos

def _marcadores(partes: list[str] | None, botoes: list[str] | None = None) -> set[str]:
    return set(_MARCADOR.findall("".join(partes or []) + "".join(botoes or [])))


def _versao(partes: list[str] | None, botoes: list[str] | None) -> str:
    return hashlib.sha1(f"{partes}\x00{botoes}".encode()).hexdigest()[:10]


def _citacao(linha: str) -> str:
    return linha[2:] if linha.startswith("> ") else linha[1:]


def _botoes(resto: str) -> tuple[list[str] | None, bool]:
    """Os botões fixos ("[A] [B]", até o primeiro trecho que não é botão); se a linha começa
    descrevendo (um por horário, o nome de cada ficha), os botões vêm do código."""
    if not resto.startswith("["):
        return None, True
    seguidos = re.match(r"(?:\s*\[[^\]]+\])+", resto).group()
    return re.findall(r"\[([^\]]+)\]", seguidos), False


def _novo(nomes: list[str], tipo: str, arquivo: str, sufixo: str = "",
          grupo: str | None = None) -> dict:
    return {"nomes": nomes, "tipo": tipo, "arquivo": arquivo, "a_escrever": "a escrever" in sufixo,
            "grupo": grupo, "meta": [], "blocos": [], "no_bloco": False, "rotulo": ""}


def _fechar(bruto: dict | None, saida: list[Texto], avisos: list[str]) -> None:
    """Uma citação = uma mensagem. Citações rotuladas "Bolha 1:", "Bolha 2:" são mensagens do
    mesmo texto; um cabeçalho com dois nomes dá uma citação a cada um; outra citação sem nome
    próprio é versão ainda não escrita por extenso (vale a primeira)."""
    if bruto is None or (not bruto["blocos"] and not bruto["a_escrever"] and not bruto["meta"]):
        return
    meta = "\n".join(bruto["meta"])
    botoes, dinamico = None, False
    for linha in bruto["meta"]:
        if m := _BOTOES.match(linha):
            botoes, dinamico = _botoes(m.group(1))
    if "mensagem de lista" in meta or "vira lista" in meta:
        dinamico = True
    lista = LISTA_DE_NOTAS if re.search(r"Com a lista\b", meta) else None
    modelo = _MODELO.search(meta)
    blocos = bruto["blocos"]
    nomes = bruto["nomes"]
    if len(nomes) > 1:
        grupos = [[b["texto"]] for b in blocos[:len(nomes)]]
    else:
        grupos = [[b["texto"] for b in blocos if b is blocos[0] or _BOLHA.match(b["rotulo"])]]
        if len(grupos[0]) < len(blocos):
            avisos.append(f"{nomes[0]}: {len(blocos) - len(grupos[0])} citação(ões) sem nome; "
                          "vale a primeira")
    for i, nome in enumerate(nomes):
        partes = None if bruto["a_escrever"] or i >= len(grupos) or not grupos[i] else grupos[i]
        saida.append(Texto(
            nome=nome, tipo=bruto["tipo"], arquivo=bruto["arquivo"], partes=partes,
            botoes=botoes, lista=lista, dinamico=dinamico,
            modelo_meta=modelo.group(1) if modelo else None,
            quando=meta, grupo=bruto["grupo"], pacote=partes, botoes_pacote=botoes,
            versao=_versao(partes, botoes), marcadores_do_pacote=_marcadores(partes, botoes)))


def _ler_textos(arquivo: str, avisos: list[str]) -> list[Texto]:
    saida: list[Texto] = []
    atual = None
    for linha in (REGRAS / arquivo).read_text(encoding="utf-8").splitlines():
        if m := _CABECALHO.match(linha):
            _fechar(atual, saida, avisos)
            nomes = [m.group(1)] + re.findall(r"^ e `([^`]+)`", m.group(2))
            atual = _novo(nomes, "texto", arquivo, m.group(2))
        elif linha.startswith("#") or linha.strip() == "---":
            _fechar(atual, saida, avisos)
            atual = None
        elif atual is not None:
            _linha(atual, linha)
    _fechar(atual, saida, avisos)
    return saida


def _linha(atual: dict, linha: str) -> None:
    conteudo = linha.strip()
    if conteudo.startswith(">"):
        if not atual["no_bloco"]:
            atual["blocos"].append({"rotulo": atual["rotulo"], "linhas": []})
            atual["no_bloco"] = True
        bloco = atual["blocos"][-1]
        bloco["linhas"].append(_citacao(conteudo))
        bloco["texto"] = "\n".join(bloco["linhas"])
    else:
        atual["no_bloco"] = False
        if conteudo:
            atual["meta"].append(conteudo)
            atual["rotulo"] = conteudo


def _ler_argumentos(avisos: list[str], arquivo: str | None = None) -> list[Texto]:
    """`- `id` · objeção.` e o texto citado, recuado; cada versão escrita por extenso é um item
    com nome próprio. Sem `arquivo`, os dois bancos, na ordem."""
    if arquivo is None:
        return [t for a in ARQUIVOS_DE_ARGUMENTOS for t in _ler_argumentos(avisos, a)]
    saida: list[Texto] = []
    atual, grupo = None, None
    for linha in (REGRAS / arquivo).read_text(encoding="utf-8").splitlines():
        if linha.startswith("### "):
            _fechar(atual, saida, avisos)
            atual, grupo = None, linha[4:].strip()
        elif m := _ARGUMENTO.match(linha):
            _fechar(atual, saida, avisos)
            atual = _novo([m.group(1)], "argumento", arquivo, grupo=grupo)
            atual["meta"].append(m.group(2) or "")
        elif atual is not None:
            _linha(atual, linha)
    _fechar(atual, saida, avisos)
    return saida


def _chave(coluna: str) -> str:
    achada = re.search(r"`([^`]+)`", coluna)
    if achada:
        return achada.group(1)
    sem_acento = unicodedata.normalize("NFKD", coluna).encode("ascii", "ignore").decode()
    return re.sub(r"\W+", "_", sem_acento.lower()).strip("_")


def _ler_motivos(arquivo: str, coluna_frase: int) -> list[Texto]:
    """As frases do chamado da coordenadora: as tabelas com a coluna {{motivo}} nos textos e a
    coluna Frase em contratos.md (seção 3). O nome é `motivo.<chave>`, com a chave entre crases na
    primeira coluna (sem ela, a primeira coluna)."""
    saida, na_tabela = [], False
    for linha in (REGRAS / arquivo).read_text(encoding="utf-8").splitlines():
        colunas = [c.strip() for c in linha.strip().strip("|").split("|")]
        if not linha.startswith("|") or len(colunas) <= coluna_frase:
            na_tabela = False
        elif colunas[coluna_frase] in ("{{motivo}}", "Frase"):
            na_tabela = True
        elif na_tabela and not set(colunas[0]) <= {"-"}:
            partes = [colunas[coluna_frase]]
            saida.append(Texto(
                nome=f"motivo.{_chave(colunas[0])}", tipo="motivo", arquivo=arquivo,
                partes=partes, quando=colunas[0], pacote=partes, versao=_versao(partes, None),
                marcadores_do_pacote=_marcadores(partes)))
    return saida


def _ler_prompts() -> list[Texto]:
    saida = []
    pastas = [("nucleo", REGRAS / "nucleo/prompts")] + [
        (p.parent.name, p) for p in sorted((REGRAS / "fluxos").glob("*/prompts"))]
    for dono, pasta in pastas:
        for arquivo in sorted(pasta.glob("*.md")):
            if arquivo.name == SISTEMA:
                saida += _ler_sistema(arquivo)
                continue
            titulo, _, corpo = arquivo.read_text(encoding="utf-8").partition("\n")
            escrito = not re.search(r"a escrever|escreve na implementação", titulo)
            partes = [corpo.lstrip("\n")] if escrito else None
            saida.append(Texto(
                nome=f"{dono}/{arquivo.stem}", tipo="prompt",
                arquivo=str(arquivo.relative_to(REGRAS)), partes=partes, pacote=partes,
                versao=_versao(partes, None), marcadores_do_pacote=_marcadores(partes)))
    return saida


def _ler_sistema(arquivo: Path) -> list[Texto]:
    """`sistema/<seção>`: uma instrução por seção "## nome", sem a linha **Quando:**."""
    saida = []
    for secao in arquivo.read_text(encoding="utf-8").split("\n## ")[1:]:
        nome, _, corpo = secao.partition("\n")
        corpo = re.sub(r"^\*\*Quando:\*\*.*$", "", corpo, flags=re.M).strip("\n")
        partes = [corpo]
        saida.append(Texto(
            nome=f"sistema/{nome.strip()}", tipo="prompt", arquivo=str(arquivo.relative_to(REGRAS)),
            partes=partes, pacote=partes, versao=_versao(partes, None),
            marcadores_do_pacote=_marcadores(partes)))
    return saida


def _ler_fatos() -> Texto:
    """Só a seção "Fatos", com "o valor da mensagem de preço" no lugar de cada marcador de preço."""
    corpo = (REGRAS / FATOS).read_text(encoding="utf-8")
    secao = corpo.split("\n## Fatos\n", 1)[1].split("\n## ", 1)[0]
    secao = re.sub(r"\n---\s*$", "", secao.strip("\n")).strip("\n")
    partes = [_MARCADOR.sub(lambda m: VALOR_NOS_FATOS if m.group(1) in CHAVES_DE_PRECO
                            else m.group(), secao)]
    return Texto(nome=NOME_FATOS, tipo="fatos", arquivo=FATOS, partes=partes, pacote=partes,
                 versao=_versao(partes, None), marcadores_do_pacote=_marcadores(partes))


# ---------------------------------------------------------------- conferência

def problemas(t: Texto) -> list[str]:
    """O que impede o texto de subir ou de ser salvo (12.5 e decisão 23)."""
    if t.partes is None:
        return []
    erros = []
    if any(not p.strip() for p in t.partes):
        erros.append(f"{t.nome}: mensagem vazia")
    desconhecidos = t.marcadores - t.marcadores_do_pacote - set(valores.SEMENTES)
    if desconhecidos:
        erros.append(f"{t.nome}: marcador desconhecido: {', '.join(sorted(desconhecidos))}")
    if t.botoes:
        if len(t.botoes) > MAX_BOTOES:
            erros.append(f"{t.nome}: mais de {MAX_BOTOES} botões")
        for b in t.botoes:
            if not _MARCADOR.search(b) and len(b) > MAX_BOTAO:
                erros.append(f"{t.nome}: botão acima de {MAX_BOTAO} caracteres: [{b}]")
        if len(t.partes[-1]) > MAX_COM_BOTOES:
            erros.append(f"{t.nome}: texto com botões acima de {MAX_COM_BOTOES} caracteres")
    return erros


def nomes_usados_no_codigo() -> set[str]:
    """Os nomes de texto que o código pede com um literal: `enviar_texto_fixo(conversa, "nome")`,
    `texto("nome")` e `usar_textos("a", "b")`."""
    nomes = set()
    for arquivo in (RAIZ / "app").rglob("*.py"):
        for no in ast.walk(ast.parse(arquivo.read_text(encoding="utf-8"))):
            if not isinstance(no, ast.Call):
                continue
            funcao = getattr(no.func, "attr", getattr(no.func, "id", ""))
            posicao = {"enviar_texto_fixo": [1], "texto": [0]}.get(funcao)
            if funcao == "usar_textos":
                posicao = range(len(no.args))
            for i in posicao or []:
                if i < len(no.args) and isinstance(no.args[i], ast.Constant) \
                        and isinstance(no.args[i].value, str):
                    nomes.add(no.args[i].value)
    return nomes


_usados_por_nome: set[str] = set()


def usar_textos(*nomes: str) -> None:
    """Para nomes montados em tempo de execução: entram na conferência ao ligar."""
    _usados_por_nome.update(nomes)


async def carregar() -> list[str]:
    """Lê o pacote, aplica o que foi salvo no painel e confere. Devolve os avisos; levanta
    `TextoInvalido` se algo impede a subida."""
    avisos: list[str] = []
    lidos = [t for a in ARQUIVOS_DE_TEXTOS for t in _ler_textos(a, avisos) + _ler_motivos(a, 1)]
    lidos += _ler_argumentos(avisos) + _ler_prompts() + [_ler_fatos()]
    novo: dict[str, Texto] = {}
    frases = {tuple(t.partes) for t in lidos if t.tipo == "motivo"}
    for t in lidos + [m for m in _ler_motivos(CONTRATOS, 2) if tuple(m.partes) not in frases]:
        if t.nome in novo:
            avisos.append(f"{t.nome}: nome repetido em {t.arquivo}; vale o primeiro")
            continue
        novo[t.nome] = t
    async with sessao() as s:
        for n in (await s.scalars(select(TextoNovo).order_by(TextoNovo.id))).all():
            novo[n.nome] = texto_novo(n)
        for e in (await s.scalars(select(TextoEditado).order_by(TextoEditado.id))).all():
            if e.nome in novo:
                novo[e.nome] = com_edicao(novo[e.nome], e)
    erros = [p for t in novo.values() for p in problemas(t)]
    faltam = (nomes_usados_no_codigo() | _usados_por_nome) - set(novo)
    erros += [f"o código usa um texto que não existe em regras/: {n}" for n in sorted(faltam)]
    if erros:
        raise TextoInvalido(erros)
    _catalogo.clear()
    _catalogo.update(novo)
    indisponiveis = sorted(n for n, t in novo.items() if not t.disponivel)
    log.info("textos carregados: %d (%d não disponíveis)", len(novo), len(indisponiveis))
    return avisos


def texto_novo(n: TextoNovo) -> Texto:
    """O texto novo sem o conteúdo, que vem do último salvamento (`com_edicao`)."""
    return Texto(nome=n.nome, tipo="novo", arquivo=NO_PAINEL, partes=None, quando=n.quando,
                 etapas=list(n.etapas))


def com_edicao(t: Texto, e: TextoEditado) -> Texto:
    if e.partes is None:
        return replace(t, partes=t.pacote, botoes=t.botoes_pacote, editado=False,
                       versao=_versao(t.pacote, t.botoes_pacote))
    return replace(t, partes=e.partes, botoes=e.botoes or None, editado=True,
                   versao=f"painel-{e.id}")


# ---------------------------------------------------------------- painel

async def listar_textos() -> list[Texto]:
    return list(_catalogo.values())


async def salvar_texto(nome: str, conteudo: str | list[str] | None, botoes: list[str] | None,
                       usuario: str) -> Texto:
    """Salva o texto como está, sem trocar nada. `conteudo` é o texto, ou a lista das mensagens
    quando o texto tem mais de uma; None volta ao do pacote. Prompts e Fatos não têm botões, e
    botões que o código monta não mudam. Recusa (`TextoInvalido`) o que a conferência ao ligar
    recusaria; um texto novo não tem o do pacote para onde voltar."""
    atual = _catalogo[nome]
    partes = [conteudo] if isinstance(conteudo, str) else conteudo
    if partes is None and atual.tipo == "novo":
        raise TextoInvalido([f"{nome}: um texto criado no painel não tem o do pacote"])
    if partes is not None:
        if atual.tipo in ("prompt", "fatos"):
            botoes = None
        elif atual.dinamico:
            botoes = atual.botoes_pacote
        if erros := problemas(replace(atual, partes=partes, botoes=botoes or None)):
            raise TextoInvalido(erros)
    async with sessao() as s:
        e = TextoEditado(nome=nome, partes=partes, botoes=(botoes or None) if partes else None,
                         usuario=usuario)
        s.add(e)
        await s.commit()
    _catalogo[nome] = com_edicao(atual, e)
    return _catalogo[nome]


async def historico_texto(nome: str) -> list[dict]:
    async with sessao() as s:
        linhas = (await s.scalars(select(TextoEditado).where(TextoEditado.nome == nome)
                                  .order_by(TextoEditado.id.desc()))).all()
    return [{"id": e.id, "partes": e.partes, "botoes": e.botoes, "usuario": e.usuario,
             "quando": e.criado_em} for e in linhas]
