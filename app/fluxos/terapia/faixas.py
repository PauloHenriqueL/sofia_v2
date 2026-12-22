"""As faixas de R$ 200 e R$ 150: vaga pelas tags do Hamilton, fila e reservas (terapia, etapa 8)."""

from datetime import datetime, time, timedelta

from sqlalchemy import delete, func, select

from app.adaptadores.hamilton import api as hamilton
from app.db import sessao
from app.fluxos.terapia.modelos import FilaFaixa
from app.nucleo import api as nucleo


def da_faixa(perfil, faixa: str) -> bool:
    """R$ 200: tag Prioridade; R$ 150: Prioridade e Novato."""
    return perfil.prioridade and (faixa == "200" or perfil.novato)


async def terapeutas_da_faixa(faixa: str) -> list:
    """Os perfis com as tags da faixa e algum horário livre, sem a terapeuta de teste."""
    com_horario = {h.terapeuta_id for h in await hamilton.horarios_livres() if h.horarios}
    return [p for p in await hamilton.perfis_terapeutas()
            if da_faixa(p, faixa) and p.aceita_paciente_novo and p.terapeuta_id in com_horario
            and p.terapeuta_id != nucleo.valor("terapeuta_teste")]


def casos_livres(perfis: list) -> int:
    return sum(max((p.pacientes_max or 0) - p.casos_atuais, 0) for p in perfis)


async def _contar(s, faixa: str, situacao: str) -> int:
    filtros = [FilaFaixa.faixa == faixa, FilaFaixa.situacao == situacao]
    if situacao == "reserva":
        filtros.append(FilaFaixa.reserva_ate > nucleo.agora())
    return await s.scalar(select(func.count()).select_from(FilaFaixa).where(*filtros))


async def tem_vaga(faixa: str) -> bool:
    """Vaga é faixa sem fila e com caso livre, descontadas as reservas abertas."""
    livres = casos_livres(await terapeutas_da_faixa(faixa))
    async with sessao() as s:
        if await _contar(s, faixa, "fila"):
            return False
        return livres - await _contar(s, faixa, "reserva") > 0


def fim_da_reserva(momento: datetime) -> datetime:
    """Até as 21h do dia seguinte."""
    return nucleo.no_dia((momento + timedelta(days=1)).date(), time(21))


async def sair(conversa_id: int) -> None:
    async with sessao() as s:
        await s.execute(delete(FilaFaixa).where(FilaFaixa.conversa_id == conversa_id))
        await s.commit()


async def entrar(conversa_id: int, faixa: str, situacao: str) -> datetime | None:
    """Põe a conversa na fila ou com a vaga reservada (uma linha por conversa)."""
    await sair(conversa_id)
    ate = fim_da_reserva(nucleo.agora()) if situacao == "reserva" else None
    async with sessao() as s:
        s.add(FilaFaixa(conversa_id=conversa_id, faixa=faixa, situacao=situacao, reserva_ate=ate))
        await s.commit()
    return ate


async def reserva_valida(conversa_id: int) -> bool:
    async with sessao() as s:
        return bool(await s.scalar(select(func.count()).select_from(FilaFaixa).where(
            FilaFaixa.conversa_id == conversa_id, FilaFaixa.situacao == "reserva",
            FilaFaixa.reserva_ate > nucleo.agora())))


async def filas_que_abriram() -> dict[str, list[int]]:
    """As faixas cuja fila inteira cabe nos casos livres: as conversas que recebem `vaga_aberta`."""
    abertas = {}
    async with sessao() as s:
        for faixa in ("200", "150"):
            fila = list((await s.scalars(select(FilaFaixa.conversa_id).where(
                FilaFaixa.faixa == faixa, FilaFaixa.situacao == "fila"))).all())
            if not fila:
                continue
            livres = casos_livres(await terapeutas_da_faixa(faixa)) - \
                await _contar(s, faixa, "reserva")
            if livres >= len(fila):
                abertas[faixa] = fila
    return abertas


async def limpar_reservas_vencidas() -> None:
    """Reserva vencida sai; quem tinha recebido `vaga_aberta` e não começou não é procurado de
    novo."""
    async with sessao() as s:
        await s.execute(delete(FilaFaixa).where(FilaFaixa.situacao == "reserva",
                                                FilaFaixa.reserva_ate <= nucleo.agora()))
        await s.commit()
