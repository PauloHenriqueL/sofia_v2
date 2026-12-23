"""Os avisos à equipe que esperam um toque, e o quadro de quem é da equipe: as pendências
abertas e os pedidos de férias, guardados no estado da conversa dela para o resumo, que é
síncrono e não consulta o banco."""

import asyncio
import logging

from sqlalchemy import delete, select

from app.adaptadores.whatsapp.api import formas_do_numero, mesmo_numero
from app.db import sessao
from app.fluxos.terapia.modelos import AvisoEquipe, PedidoFerias
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)
_em_andamento: set[asyncio.Task] = set()


def digitos(telefone: str) -> str:
    return "".join(c for c in telefone if c.isdigit())


async def quadro(telefone: str) -> dict:
    async with sessao() as s:
        avisos = (await s.scalars(select(AvisoEquipe).where(
            AvisoEquipe.telefone.in_(formas_do_numero(telefone)), AvisoEquipe.aberto.is_(True))
            .order_by(AvisoEquipe.criado_em))).all()
        pedidos = (await s.scalars(select(PedidoFerias).where(
            PedidoFerias.telefone.in_(formas_do_numero(telefone)))
            .order_by(PedidoFerias.criado_em))).all()
    return {"pendencias": [{"tipo": a.tipo, "paciente": a.dados.get("paciente_nome"),
                            "quando": a.dados.get("quando")} for a in avisos],
            "ferias": [{"inicio": p.inicio.isoformat(), "fim": p.fim.isoformat(),
                        "situacao": p.situacao, "parecer": p.parecer} for p in pedidos]}


async def atualizar(telefone: str, conversa=None) -> None:
    """Na conversa que está aberta (quem escreve), direto nela. A de outra pessoa é atualizada
    numa tarefa à parte, que espera a trava dela sem segurar a desta: duas conversas nunca se
    esperam uma à outra (a do paciente e a do terapeuta, por exemplo)."""
    if conversa is not None and mesmo_numero(conversa.telefone, telefone):
        conversa.estado["terapia_equipe"] = await quadro(telefone)
        nucleo.marcar_estado(conversa)
        return
    tarefa = asyncio.create_task(_atualizar_outra(telefone))
    _em_andamento.add(tarefa)
    tarefa.add_done_callback(_em_andamento.discard)


async def _atualizar_outra(telefone: str) -> None:
    """Pela porta do núcleo, que cria a conversa se ainda não existe: o quadro já está lá na
    primeira mensagem."""
    try:
        async with nucleo.com_conversa(telefone) as alvo:
            alvo.estado["terapia_equipe"] = await quadro(telefone)
            nucleo.marcar_estado(alvo)
    except Exception:
        log.exception("quadro da equipe: a atualização de outra conversa falhou")


async def guardar(conversa_atual=None, **campos) -> None:
    async with sessao() as s:
        s.add(AvisoEquipe(**campos))
        await s.commit()
    await atualizar(campos["telefone"], conversa_atual)


async def apagar_do_paciente(conversa_id: int) -> None:
    """A conversa do paciente foi apagada: os avisos dela saem do quadro da equipe."""
    async with sessao() as s:
        telefones = set((await s.scalars(delete(AvisoEquipe).where(
            AvisoEquipe.conversa_id == conversa_id).returning(AvisoEquipe.telefone))).all())
        await s.commit()
    for telefone in telefones:
        await atualizar(telefone)


async def fechar(chave: str, conversa_atual=None) -> None:
    async with sessao() as s:
        avisos = (await s.scalars(select(AvisoEquipe).where(AvisoEquipe.chave == chave))).all()
        for a in avisos:
            a.aberto = False
        await s.commit()
    for telefone in {a.telefone for a in avisos}:
        await atualizar(telefone, conversa_atual)


def resumo(conversa) -> str:
    q = conversa.estado.get("terapia_equipe") or {}
    linhas = ["Pendências abertas para quem escreve:"]
    linhas += [f"- {p['tipo']}: {p['paciente'] or 'paciente'}"
               + (f", sessão de {p['quando'][:16].replace('T', ' ')}" if p.get("quando") else "")
               for p in q.get("pendencias", [])] or ["- nenhuma"]
    linhas.append("Pedidos de férias:")
    linhas += [f"- de {f['inicio']} a {f['fim']}: {f['situacao']}"
               + (f" ({f['parecer']})" if f.get("parecer") else "")
               for f in q.get("ferias", [])] or ["- nenhum"]
    return "\n".join(linhas)
