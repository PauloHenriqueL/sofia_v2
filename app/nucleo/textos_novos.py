"""Os textos novos que a equipe cria no painel e liga a etapas da venda (decisão 36). O texto e os
botões ficam em `textos_editados` e mudam pelo `salvar_texto`, como os outros; aqui ficam o nome,
as etapas e o "quando usar". A chave da etapa é `identificacao` (sem fluxo) ou `<fluxo>/<etapa>`."""

import re
from dataclasses import replace

from sqlalchemy import update

from app.db import sessao
from app.nucleo.conversas import fluxos
from app.nucleo.modelos import Conversa, TextoEditado, TextoNovo
from app.nucleo.textos import TextoInvalido, com_edicao, catalogo, problemas, texto_novo

IDENTIFICACAO = "identificacao"
NOME = re.compile(r"novo\.[a-z0-9_]+")


def etapas_de_texto_novo() -> list[str]:
    """As etapas da venda em que um texto novo pode entrar, na ordem do roteiro: a identificação
    e as que cada fluxo dá à coordenadora."""
    vazia = Conversa(modo="venda", estado={})
    return [IDENTIFICACAO] + [f"{nome}/{e.nome}" for nome, f in fluxos().items()
                              for e in f.etapas(vazia)]


def textos_novos_da_etapa(conversa: Conversa) -> list[str]:
    """Os nomes dos textos novos da etapa em que a conversa está (só no modo venda)."""
    if conversa.modo != "venda":
        return []
    chave = f"{conversa.fluxo}/{conversa.etapa}" if conversa.fluxo else IDENTIFICACAO
    return [t.nome for t in catalogo().values()
            if t.tipo == "novo" and t.disponivel and chave in t.etapas]


def _conferir(etapas: list[str], quando: str) -> list[str]:
    erros = []
    if desconhecidas := sorted(set(etapas) - set(etapas_de_texto_novo())):
        erros.append(f"etapa desconhecida: {', '.join(desconhecidas)}")
    if not quando:
        erros.append("falta o “quando usar”")
    return erros


async def criar_texto_novo(nome: str, etapas: list[str], quando: str, conteudo: str,
                           botoes: list[str] | None, usuario: str):
    """Cria o texto, numa mensagem, com os botões. Recusa (`TextoInvalido`) nome fora do padrão
    `novo.<letras, números e _>` ou repetido, etapa desconhecida, "quando usar" vazio e o que a
    conferência ao ligar recusaria."""
    quando = " ".join(quando.split())
    linha = TextoNovo(nome=nome, etapas=etapas, quando=quando, usuario=usuario)
    erros = []
    if not NOME.fullmatch(nome):
        erros.append(f"{nome}: o nome é novo. seguido de letras minúsculas, números e _")
    elif nome in catalogo():
        erros.append(f"{nome}: já existe um texto com esse nome")
    erros += _conferir(etapas, quando)
    erros += problemas(replace(texto_novo(linha), partes=[conteudo], botoes=botoes or None))
    if erros:
        raise TextoInvalido(erros)
    async with sessao() as s:
        e = TextoEditado(nome=nome, partes=[conteudo], botoes=botoes or None, usuario=usuario)
        s.add_all([linha, e])
        await s.commit()
    catalogo()[nome] = com_edicao(texto_novo(linha), e)
    return catalogo()[nome]


async def mudar_texto_novo(nome: str, etapas: list[str], quando: str):
    """Muda as etapas e o "quando usar". Tirar de todas as etapas desliga o texto."""
    quando = " ".join(quando.split())
    if erros := _conferir(etapas, quando):
        raise TextoInvalido(erros)
    async with sessao() as s:
        await s.execute(update(TextoNovo).where(TextoNovo.nome == nome)
                        .values(etapas=etapas, quando=quando))
        await s.commit()
    catalogo()[nome] = replace(catalogo()[nome], etapas=etapas, quando=quando)
    return catalogo()[nome]
