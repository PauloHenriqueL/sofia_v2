"""Conversa, máquina de etapas, eventos do funil e o registro dos fluxos."""

import asyncio
import logging
import re
from collections import defaultdict
from collections.abc import AsyncIterator
from contextlib import asynccontextmanager
from contextvars import ContextVar
from datetime import time
from typing import NamedTuple, Protocol

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession, async_object_session
from sqlalchemy.orm.attributes import flag_modified

from app.adaptadores.whatsapp.api import formas_do_numero, sem_nono_digito
from app.db import sessao
from app.nucleo.modelos import Agendamento, Conversa, Evento
from app.nucleo.tempo import agora
from app.nucleo.textos import texto, usar_textos

log = logging.getLogger(__name__)

RESUMO_FLUXO_NAO_PRONTO = "sistema/resumo_fluxo_nao_pronto"
ESPERA_DA_TRAVA = 30
usar_textos(RESUMO_FLUXO_NAO_PRONTO)


class Etapa(NamedTuple):
    """Uma etapa em que a coordenadora pode pôr a conversa."""
    nome: str
    impedimento: str | None  # o que falta, para a coordenadora ler; None = pode
    fala: bool               # a entrada manda mensagem na hora


class Atalho(NamedTuple):
    """Um passo que no atendimento real vem de fora (o pagamento, a sessão, o tempo), para o
    simulador do painel."""
    chave: str
    rotulo: str
    impedimento: str | None  # o que falta, para quem testa ler; None = pode
    nota: str | None = None  # o que quem testa precisa saber antes de usar


class Fluxo(Protocol):
    nome: str

    def entra(self) -> str: ...
    async def ao_entrar(self, conversa: Conversa, origem: str) -> None: ...
    def prompts(self, conversa: Conversa) -> list[str]: ...
    def ferramentas(self, conversa: Conversa) -> list[dict]: ...
    def escolhas(self, conversa: Conversa) -> tuple[list[str], str | None]: ...
    async def executar(self, conversa: Conversa, nome: str, args: dict) -> dict: ...
    async def ao_tocar(self, conversa: Conversa, botao: str) -> bool: ...
    async def tarefa(self, conversa: Conversa, tipo: str, dados: dict) -> None: ...
    def tarefas_diarias(self) -> list[tuple[str, time]]: ...
    async def rodar_tarefa_diaria(self, nome: str) -> None: ...
    def resumo(self, conversa: Conversa) -> str: ...
    def pronto(self) -> bool: ...
    async def ao_apagar(self, conversa_id: int) -> None: ...
    def etapas(self, conversa: Conversa) -> list[Etapa]: ...
    def prende(self, conversa: Conversa) -> str | None: ...
    async def largar_etapa(self, conversa: Conversa) -> None: ...
    async def ir_para(self, conversa: Conversa, etapa: str, entrando: bool) -> None: ...


_fluxos: dict[str, Fluxo] = {}
_travas: defaultdict[str, asyncio.Lock] = defaultdict(asyncio.Lock)
# Dentro de um turno do modelo (`montagem._turno`): {"conversa": id}. A troca de fluxo pedida
# nele fica aqui ("fluxo", "origem") e acontece depois da fala do modelo (achado 1 da seção 5.7
# de `docs/parcerias/plano-de-adaptacao.md`). "preco": o texto do preço também espera a fala, quando
# ela é a primeira da Sofia na conversa.
troca_adiada: ContextVar[dict | None] = ContextVar("troca_adiada", default=None)


def registrar_fluxo(fluxo: Fluxo) -> None:
    _fluxos[fluxo.nome] = fluxo


def fluxos() -> dict[str, Fluxo]:
    return _fluxos


def fluxo_da(conversa: Conversa) -> Fluxo | None:
    return _fluxos.get(conversa.fluxo or "")


def trava(telefone: str) -> asyncio.Lock:
    """Uma conversa é tratada por uma tarefa de cada vez (chegada, agendador e painel). A
    trava é a mesma para o número com e sem o nono dígito, como a conversa (`buscar_conversa`)."""
    return _travas[sem_nono_digito(telefone)]


def sessao_de(conversa: Conversa) -> AsyncSession:
    return async_object_session(conversa)


def marcar_estado(conversa: Conversa) -> None:
    """O `estado` é JSONB: mudanças dentro dele precisam ser avisadas ao SQLAlchemy."""
    flag_modified(conversa, "estado")


async def buscar_conversa(s: AsyncSession, telefone: str) -> Conversa | None:
    """A conversa do número, gravada com ou sem o nono dígito. Onde as duas já existem, vale a em
    que a pessoa escreveu; se escreveu nas duas, a do número exato."""
    return await s.scalar(
        select(Conversa).where(Conversa.telefone.in_(formas_do_numero(telefone)))
        .order_by(Conversa.ultima_mensagem_pessoa.is_(None), Conversa.telefone != telefone).limit(1))


def numero_de_envio(conversa: Conversa) -> str:
    """O número de onde a pessoa escreveu por último, que pode diferir do gravado pelo nono
    dígito."""
    return conversa.estado.get("nucleo", {}).get("escreve_de", conversa.telefone)


async def obter_ou_criar(s: AsyncSession, telefone: str) -> Conversa:
    conversa = await buscar_conversa(s, telefone)
    if conversa is None:
        conversa = Conversa(telefone=telefone, estado={}, apagar=[], fichas=[])
        s.add(conversa)
        await s.flush()
    return conversa


@asynccontextmanager
async def com_conversa(telefone: str) -> AsyncIterator[Conversa]:
    """A conversa de outra pessoa (o paciente de um aviso à equipe, alguém da fila), com a trava
    dela e uma sessão própria; criada se ainda não existe, gravada na saída. Não use para a
    conversa que já está aberta nesta tarefa: a trava não é reentrante."""
    numero = re.sub(r"\D", "", telefone)
    t = trava(numero)
    # Duas conversas que se abrem uma à outra ao mesmo tempo (paciente e terapeuta) travariam
    # para sempre: a espera tem limite, e quem desiste falha como qualquer erro do turno.
    await asyncio.wait_for(t.acquire(), ESPERA_DA_TRAVA)
    try:
        async with sessao() as s:
            conversa = await obter_ou_criar(s, numero)
            yield conversa
            marcar_estado(conversa)
            await s.commit()
    finally:
        t.release()


async def registrar_evento(conversa: Conversa, tipo: str, dados: dict) -> None:
    sessao_de(conversa).add(Evento(
        conversa_id=conversa.id, tipo=tipo, fluxo=conversa.fluxo, etapa=conversa.etapa,
        origem=conversa.origem, dados=dados or {}))


async def mudar_etapa(conversa: Conversa, etapa: str, evento: dict | None = None) -> None:
    """Avança a máquina de etapas: a etapa nova começa sem lembrete enviado, e o lembrete
    pendente da etapa anterior cai."""
    conversa.etapa = etapa
    conversa.lembrete_enviado = False
    for a in await _pendentes(conversa, "lembrete_geral"):
        a.cancelado_em = agora()
    await registrar_evento(conversa, "etapa", evento or {})


async def _pendentes(conversa: Conversa, tipo: str) -> list[Agendamento]:
    return list((await sessao_de(conversa).scalars(select(Agendamento).where(
        Agendamento.conversa_id == conversa.id, Agendamento.tipo == tipo,
        Agendamento.feito_em.is_(None), Agendamento.cancelado_em.is_(None)))).all())


def atende(fluxo: str, conversa: Conversa) -> bool:
    """O fluxo existe, está pronto e atende a conversa (o gancho opcional `atende`: o
    interruptor `parceiros_no_ar`)."""
    destino = _fluxos.get(fluxo)
    gancho = getattr(destino, "atende", None)
    return destino is not None and destino.pronto() and (gancho is None or gancho(conversa))


async def mudar_fluxo(conversa: Conversa, fluxo: str, origem: str) -> None:
    """Leva a conversa ao fluxo, pela entrada da ficha dele. Fluxo sem prompt (neuro e parceiros
    até a equipe escrever, decisão 24), ou que não atende a conversa, vai para a coordenadora.
    Dentro de um turno do modelo, a troca para um fluxo que atende espera a fala do turno."""
    from app.nucleo.coordenadora import chamar_coordenadora

    adiada = troca_adiada.get()
    if adiada is not None and adiada["conversa"] == conversa.id and "fluxo" not in adiada \
            and atende(fluxo, conversa):
        adiada.update(fluxo=fluxo, origem=origem)
        return
    await entrar_no_fluxo(conversa, fluxo, origem)
    destino = _fluxos.get(fluxo)
    if not atende(fluxo, conversa):
        log.info("conversa %s: fluxo %s não está pronto; vai para a coordenadora",
                 conversa.id, fluxo)
        resumo = texto(RESUMO_FLUXO_NAO_PRONTO).montar({"fluxo": fluxo})[0][0]
        await chamar_coordenadora(conversa, "outro", resumo)
        return
    await destino.ao_entrar(conversa, origem)


async def entrar_no_fluxo(conversa: Conversa, fluxo: str | None, origem: str) -> None:
    """A conversa passa ao fluxo (None: a identificação), ainda sem etapa."""
    conversa.fluxo = fluxo
    conversa.etapa = None
    await registrar_evento(conversa, "fluxo", {"origem": origem})
