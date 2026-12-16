"""Indicações fora da Allos: as da faixa de até R$ 100 e as de `indicar_fora` (terapia, etapas 7 e
8). Os lugares e as pessoas vêm da planilha "Clínicas-escola por capital (Sofia)", copiada em
`regras/fluxos/terapia/planilha-fora.md`; a coluna "Texto da Sofia" sai como está. Sem a cidade
dita pela pessoa, nada de regional nem de presencial (decisão 31)."""

import re
import unicodedata
from pathlib import Path

from sqlalchemy import select

from app.db import sessao
from app.fluxos.terapia import estado
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo

PLANILHA = Path(__file__).resolve().parents[3] / "regras/fluxos/terapia/planilha-fora.md"


async def _sede_ja_saiu(conversa) -> bool:
    """Um texto que fala da sede em BH já saiu nesta conversa (a apresentação conta)."""
    async with sessao() as s:
        nomes = (await s.scalars(select(nucleo.Mensagem.texto_fixo).where(
            nucleo.Mensagem.conversa_id == conversa.id,
            nucleo.Mensagem.texto_fixo.startswith("apresentacao")
            | nucleo.Mensagem.texto_fixo.startswith("fora.presencial")))).all()
    return any(n == "apresentacao" or (not n.endswith("_sem_sede") and "nenhuma_2" not in n
                                       and n.startswith("fora.presencial")) for n in nomes)


def _sem_acento(texto: str) -> str:
    return "".join(c for c in unicodedata.normalize("NFD", texto or "")
                   if unicodedata.category(c) != "Mn").lower().strip()


def _abas() -> dict[str, list[dict]] | None:
    """Cada aba (título "## ...") vira uma lista de linhas, com as colunas pelo cabeçalho, em
    minúsculas e sem acento."""
    if not PLANILHA.exists():
        return None
    abas: dict[str, list[dict]] = {}
    aba, cabecalho = None, None
    for linha in PLANILHA.read_text(encoding="utf-8").splitlines():
        if linha.startswith("#"):
            aba, cabecalho = _sem_acento(linha.lstrip("# ")), None
            abas.setdefault(aba, [])
        elif aba and linha.startswith("|"):
            celulas = [c.strip() for c in linha.strip().strip("|").split("|")]
            if cabecalho is None:
                cabecalho = [_sem_acento(c) for c in celulas]
            elif not all(re.fullmatch(r":?-+:?", c) for c in celulas):
                abas[aba].append(dict(zip(cabecalho, celulas)))
    return abas


def _aba(abas: dict, nome: str) -> list[dict]:
    return next((linhas for titulo, linhas in abas.items() if nome in titulo), [])


def _coluna(linha: dict, *nomes: str) -> str:
    return next((v for k, v in linha.items() if any(n in k for n in nomes)), "")


def _da_cidade(linha: dict, cidade: str) -> bool:
    return _sem_acento(_coluna(linha, "cidade", "capital")) == _sem_acento(cidade)


def _atende_idade(linha: dict, idade: int | None) -> bool:
    minima = re.search(r"\d+", _coluna(linha, "idade"))
    return idade is None or minima is None or idade >= int(minima.group())


def _autorizou(linha: dict) -> bool:
    return _sem_acento(_coluna(linha, "autorizou")) in ("sim", "x", "s", "true", "1")


async def _mandar_itens(conversa, itens: list[dict]) -> None:
    t = estado.de(conversa)
    recebidas = t.setdefault("indicacoes_recebidas", [])
    for item in itens:
        await nucleo.enviar_conteudo(conversa, texto=_coluna(item, "texto da sofia"))
        recebidas.append(_coluna(item, "nome curto") or _coluna(item, "nome"))
    estado.salvar(conversa)


async def _aviso_dos_60_dias(conversa) -> None:
    if estado.de(conversa).get("aviso_60_dias"):
        await enviar_texto_fixo(conversa, "faixas.ate_100_bolha_3")


async def ate_100(conversa) -> dict:
    """[Até R$ 100 por mês], ou [Opções fora da Allos] na mensagem da fila: os dois lugares
    nacionais e, com a cidade dita, a clínica-escola da capital, filtrados pela idade."""
    t = estado.de(conversa)
    abas = _abas()
    if abas is None:
        await estado.falta_texto(conversa, "planilha-fora (itens da faixa de até R$ 100)")
        return {"feito": False}
    idade = estado.idade_paciente(t)
    itens = [i for i in _aba(abas, "naciona") if _atende_idade(i, idade)]
    if t.get("cidade"):
        itens += [i for i in _aba(abas, "capita")
                  if _da_cidade(i, t["cidade"]) and _atende_idade(i, idade)][:1]
    t["passo"] = "faixas.ate_100"
    estado.salvar(conversa)
    if not itens:
        return {"feito": False, "instrucao": "Nenhum lugar da lista atende a idade de quem vai ser "
                "atendido: diga isso em uma frase e chame a coordenadora (motivo outro)."}
    if len(itens) == 3:
        await enviar_texto_fixo(conversa, "faixas.ate_100_bolha_1")
    else:
        await enviar_texto_fixo(conversa, "faixas.ate_100_bolha_1_dois_lugares")
    await _mandar_itens(conversa, itens)
    await _aviso_dos_60_dias(conversa)
    return {"feito": True}


async def indicar_fora(conversa, motivo: str) -> dict:
    t = estado.de(conversa)
    if motivo == "plano":
        await enviar_texto_fixo(conversa, "fora.plano_de_saude")
        return {"enviado": True}
    cidade = t.get("cidade")
    if not cidade:
        return {"enviado": False, "instrucao": "Pergunte em que cidade ela está e registre com "
                "registrar_condicao (tipo cidade) antes de indicar."}
    abas = _abas()
    if abas is None:
        await estado.falta_texto(conversa, "planilha-fora (indicações presenciais)")
        return {"enviado": False}
    pessoas = [p for p in _aba(abas, "pessoas") if _da_cidade(p, cidade) and _autorizou(p)]
    instituicoes = [i for i in _aba(abas, "capita") if _da_cidade(i, cidade)][:1]
    if pessoas:
        vez = t.get("vez_pessoa", 0)
        pessoas = [pessoas[vez % len(pessoas)]]
        t["vez_pessoa"] = vez + 1
    marcadores = {"cidade": cidade}
    sede = "_sem_sede" if await _sede_ja_saiu(conversa) else ""
    if pessoas and instituicoes:
        await enviar_texto_fixo(conversa, f"fora.presencial_pessoa_e_instituicao_cidade{sede}",
                                marcadores)
    elif pessoas:
        await enviar_texto_fixo(conversa, f"fora.presencial_pessoa_cidade{sede}", marcadores)
    elif instituicoes:
        await enviar_texto_fixo(conversa, f"fora.presencial_instituicao_cidade{sede}", marcadores)
    else:
        await enviar_texto_fixo(conversa, f"fora.presencial_nenhuma_1{sede}")
        await enviar_texto_fixo(conversa, "fora.presencial_nenhuma_2_cidade", marcadores)
        return {"enviado": True}
    await _mandar_itens(conversa, pessoas + instituicoes)
    await _aviso_dos_60_dias(conversa)
    return {"enviado": True}
