"""Relógio da Sofia: tudo no fuso de São Paulo (relogios.md)."""

from datetime import date, datetime, time, timedelta
from zoneinfo import ZoneInfo

FUSO = ZoneInfo("America/Sao_Paulo")
JANELA = timedelta(hours=24)


def agora() -> datetime:
    return datetime.now(FUSO)


def em_sp(momento: datetime) -> datetime:
    return momento.astimezone(FUSO)


def no_dia(dia: date, hora: time) -> datetime:
    return datetime.combine(dia, hora, FUSO)


def janela_aberta(ultima_mensagem_pessoa: datetime | None, momento: datetime | None = None) -> bool:
    return ultima_mensagem_pessoa is not None and (momento or agora()) - ultima_mensagem_pessoa < JANELA


def dentro_do_horario(momento: datetime, inicio: int, fim: int) -> bool:
    """Horário de envio do painel (das `inicio` às `fim` horas)."""
    return inicio <= em_sp(momento).hour < fim


def proximo_inicio(momento: datetime, inicio: int, fim: int) -> datetime:
    """O próprio momento, se está no horário de envio; senão, o próximo início (às `inicio`)."""
    m = em_sp(momento)
    if dentro_do_horario(m, inicio, fim):
        return m
    dia = m.date() if m.hour < inicio else m.date() + timedelta(days=1)
    return no_dia(dia, time(inicio))


def regra_das_23_horas(ultima_mensagem: datetime) -> datetime:
    """Lembrete: 23 h depois da última mensagem da pessoa; se cair entre 22h e 6h, às 18h
    (do dia em que cairia, ou da véspera quando cai de madrugada, para sair dentro da janela)."""
    alvo = em_sp(ultima_mensagem) + timedelta(hours=23)
    if alvo.hour >= 22:
        return no_dia(alvo.date(), time(18))
    if alvo.hour < 6:
        return no_dia(alvo.date() - timedelta(days=1), time(18))
    return alvo
