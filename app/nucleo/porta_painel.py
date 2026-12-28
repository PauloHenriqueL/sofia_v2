"""O que o painel lê e faz pelo núcleo: conversas, escrever como coordenadora e o funil."""

import asyncio
import re
from datetime import datetime, timedelta

from sqlalchemy import case, delete, false, func, or_, select

from app.adaptadores.hamilton.api import ErroHamilton
from app.adaptadores.whatsapp.api import PREFIXO_SIMULADOR, ErroWhatsApp, simulado
from app.db import sessao
from app.nucleo import duvida
from app.nucleo.agenda import primeiro_nome
from app.nucleo.chegada import esquecer, retomar_da_duvida
from app.nucleo.conversas import Atalho, fluxo_da, fluxos, marcar_estado, trava
from app.nucleo.envio import (JanelaFechada, enviar_como_pessoa_da_equipe,
                              enviar_modelo_meta)
from app.nucleo.modelos import Agendamento, Conversa, Evento, Mensagem, Pendencia
from app.nucleo.pendencias import fechar_pendencia
from app.nucleo.tempo import agora

POR_PAGINA = 50
SEM_RESPOSTA = "O Hamilton ou o WhatsApp não respondeu. Tente de novo."
_em_andamento: set[asyncio.Task] = set()


async def listar_conversas(filtro: dict | None = None) -> list[Conversa]:
    """Filtro: `busca` (nome ou final do telefone), `com_coordenadora`, `fluxo`, `modo`,
    `pagina`. A crise vem primeiro, depois as que estão com a coordenadora, depois as mais
    recentes. Com `simulador`, só as do simulador do painel, das mais recentes às mais antigas."""
    filtro = filtro or {}
    if filtro.get("simulador"):
        # Pela mensagem: o aviso por modelo da Meta não muda `ultima_mensagem`.
        ultima = select(func.max(Mensagem.criada_em)).where(
            Mensagem.conversa_id == Conversa.id).scalar_subquery()
        consulta = select(Conversa).where(Conversa.telefone.startswith(PREFIXO_SIMULADOR)).order_by(
            ultima.desc().nulls_last(), Conversa.id.desc())
    else:
        consulta = select(Conversa).order_by(
            case((Conversa.motivo_coordenadora == "crise", 0), else_=1),
            Conversa.com_coordenadora.desc(), Conversa.ultima_mensagem.desc().nulls_last())
    if busca := (filtro.get("busca") or "").strip():
        numero = re.sub(r"[\s().+-]", "", busca)  # como a tela o mostra: (31) 90000-0000
        consulta = consulta.where(or_(Conversa.nome.ilike(f"%{busca}%"),
                                      Conversa.telefone.like(f"%{numero}") if numero else false()))
    for campo in ("com_coordenadora", "fluxo", "modo"):
        if filtro.get(campo) is not None:
            consulta = consulta.where(getattr(Conversa, campo) == filtro[campo])
    pagina = int(filtro.get("pagina", 1))
    async with sessao() as s:
        return list((await s.scalars(consulta.limit(POR_PAGINA)
                                     .offset((pagina - 1) * POR_PAGINA))).all())


async def ultimas_mensagens(conversas: list[Conversa]) -> dict[int, Mensagem]:
    """A última mensagem de cada conversa, pelo id da conversa."""
    async with sessao() as s:
        linhas = await s.scalars(select(Mensagem).distinct(Mensagem.conversa_id)
                                 .where(Mensagem.conversa_id.in_([c.id for c in conversas]))
                                 .order_by(Mensagem.conversa_id, Mensagem.id.desc()))
        return {m.conversa_id: m for m in linhas}


async def obter_conversa(conversa_id: int) -> tuple[Conversa, list[Mensagem]] | None:
    """A conversa e o histórico inteiro (a mensagem de texto fixo traz `texto_fixo`)."""
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        if conversa is None:
            return None
        mensagens = (await s.scalars(select(Mensagem).where(Mensagem.conversa_id == conversa_id)
                                     .order_by(Mensagem.id))).all()
        return conversa, list(mensagens)


async def enviar_como_coordenadora(conversa_id: int, usuario: str, texto: str) -> None:
    """Só com a conversa assumida; o texto vai como ela escreveu."""
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            conversa.com_coordenadora = True
            conversa.assumida_por = conversa.assumida_por or usuario
            conversa.aviso_coordenadora_enviado = True
            await enviar_como_pessoa_da_equipe(conversa, usuario, texto)
            await s.commit()


def _fluxo_que_responde():
    """O fluxo com os ganchos da pendência (a conversa pode ter ido a outro)."""
    return next(f for f in fluxos().values() if hasattr(f, "responder_pendencia"))


async def opcoes_da_pendencia(p: Pendencia) -> list[tuple[str, str]] | None:
    """O que a coordenadora pode escolher na pendência que se responde no painel: valor e rótulo.
    None: o Hamilton não respondeu."""
    async with sessao() as s:
        conversa = await s.get(Conversa, p.conversa_id)
    try:
        return await _fluxo_que_responde().opcoes_da_pendencia(conversa)
    except ErroHamilton:
        return None


async def responder_pendencia(pendencia_id: int, opcao: str | None, usuario: str) -> None:
    """A resposta da coordenadora (`opcao`; None: não achou) vai ao fluxo da conversa. `ValueError`:
    não deu, e o que ela precisa ler."""
    async with sessao() as s:
        p = await s.get(Pendencia, pendencia_id)
        conversa = await s.get(Conversa, p.conversa_id)
        async with trava(conversa.telefone):
            await s.refresh(conversa)
            try:
                await _fluxo_que_responde().responder_pendencia(conversa, p.chave, opcao,
                                                                usuario)
            except (ErroHamilton, ErroWhatsApp) as erro:
                raise ValueError(SEM_RESPOSTA) from erro
            await s.commit()


async def responder_duvida(pendencia_id: int, usuario: str, texto: str) -> None:
    """A resposta vai como a coordenadora escreveu, com a linha que diz de quem é, e a conversa
    continua com a Sofia: se estava parada na dúvida, ela retoma em seguida, numa tarefa à parte (o
    painel não espera o modelo). Com a janela fechada, sai o `inicio_contato_allos`, e a resposta fica
    guardada até a pessoa escrever. `JanelaFechada` (o modelo não saiu), ou `ValueError` com o que a
    coordenadora precisa ler: nada muda."""
    async with sessao() as s:
        p = await s.get(Pendencia, pendencia_id)
        conversa = await s.get(Conversa, p.conversa_id)
        async with trava(conversa.telefone):
            await s.refresh(p)
            await s.refresh(conversa)
            if not p.aberta:
                raise ValueError("Essa dúvida já foi respondida ou resolvida.")
            try:
                await enviar_como_pessoa_da_equipe(conversa, usuario, duvida.assinada(texto))
            except JanelaFechada:
                try:
                    if not await enviar_modelo_meta(conversa.telefone, "inicio_contato_allos",
                                                    [primeiro_nome(conversa)]):
                        raise
                except ErroWhatsApp as erro:
                    raise ValueError(SEM_RESPOSTA) from erro
                duvida.guardar_resposta(conversa, texto)
                await s.commit()
                await fechar_pendencia(p.chave, "Respondida no painel; sai quando a pessoa escrever.",
                                       usuario)
                return
            except ErroWhatsApp as erro:
                raise ValueError(SEM_RESPOSTA) from erro
            retomar = duvida.parada(conversa) and not conversa.com_coordenadora
            if not retomar:
                duvida.encerrar(conversa)
            await s.commit()
            await fechar_pendencia(p.chave, "Respondida no painel.", usuario)
    if retomar:
        tarefa = asyncio.create_task(retomar_da_duvida(conversa.id))
        _em_andamento.add(tarefa)
        tarefa.add_done_callback(_em_andamento.discard)


def atalhos(conversa: Conversa) -> list[Atalho]:
    """Os atalhos do simulador que o fluxo da conversa tem."""
    gancho = getattr(fluxo_da(conversa), "atalhos", None)
    return gancho(conversa) if gancho else []


async def usar_atalho(telefone: str, chave: str) -> None:
    """Só em conversa do simulador. `ValueError`: não deu, e o que quem testa precisa ler."""
    if not simulado(telefone):
        raise ValueError("Os atalhos só valem no simulador.")
    async with trava(telefone), sessao() as s:
        conversa = await s.scalar(select(Conversa).where(Conversa.telefone == telefone))
        atalho = next((a for a in atalhos(conversa) if a.chave == chave), None) if conversa else None
        if atalho is None:
            raise ValueError("Esse atalho não existe para esta conversa.")
        if atalho.impedimento:
            raise ValueError(atalho.impedimento)
        try:
            await fluxo_da(conversa).usar_atalho(conversa, chave)
        except (ErroHamilton, ErroWhatsApp) as erro:
            raise ValueError(SEM_RESPOSTA) from erro
        marcar_estado(conversa)
        await s.commit()


async def apagar_conversa(telefone: str) -> None:
    """Apaga do banco da Sofia a conversa do telefone e o que pende dela: mensagens, eventos,
    agendamentos, pendências locais e o que cada fluxo guarda. O Hamilton fica como está."""
    async with trava(telefone), sessao() as s:
        esquecer(telefone)
        conversa = await s.scalar(select(Conversa).where(Conversa.telefone == telefone))
        if conversa is None:
            return
        for fluxo in fluxos().values():
            await fluxo.ao_apagar(conversa.id)
        for tabela in (Mensagem, Evento, Agendamento, Pendencia):
            await s.execute(delete(tabela).where(tabela.conversa_id == conversa.id))
        await s.delete(conversa)
        await s.commit()


async def funil(periodo: tuple[datetime, datetime] | None = None) -> list[dict]:
    """Contagem de conversas por fluxo e etapa, pelos eventos de mudança de etapa do período
    (padrão: os últimos 30 dias)."""
    inicio, fim = periodo or (agora() - timedelta(days=30), agora())
    async with sessao() as s:
        linhas = (await s.execute(
            select(Evento.fluxo, Evento.etapa, func.count(func.distinct(Evento.conversa_id)))
            .where(Evento.tipo.in_(("etapa", "fluxo")), Evento.criado_em >= inicio,
                   Evento.criado_em <= fim)
            .group_by(Evento.fluxo, Evento.etapa).order_by(Evento.fluxo))).all()
    return [{"fluxo": f, "etapa": e, "conversas": n} for f, e, n in linhas]

