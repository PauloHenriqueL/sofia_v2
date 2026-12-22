"""Tabelas próprias da terapia: as filas e reservas das faixas, os horários reservados de quem ainda
não pagou (decisão 39), os avisos à equipe (para ler os toques dela) e os pedidos de férias
(decisão 22)."""

from datetime import date, datetime

from sqlalchemy import (Boolean, Date, DateTime, Integer, String, Text, UniqueConstraint,
                        func)
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class FilaFaixa(Base):
    """Quem está na fila de uma faixa, ou com a vaga reservada até as 21h do dia seguinte
    ou, escolhido o horário, até o prazo dele (terapia, etapas 8 e 9). A linha some quando a pessoa paga, sai da fila ou a reserva vence."""

    __tablename__ = "terapia_fila_faixa"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int] = mapped_column(Integer, index=True)
    faixa: Mapped[str] = mapped_column(String(3))                  # 200 | 150
    situacao: Mapped[str] = mapped_column(String(10))              # fila | reserva
    reserva_ate: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    desde: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class HorarioGuardado(Base):
    """O horário que a pessoa escolheu e ainda não pagou (decisão 39), só dentro da Sofia: até o
    prazo, nenhuma outra conversa o vê. Um por conversa, e cada horário com uma conversa só."""

    __tablename__ = "terapia_horarios_guardados"
    __table_args__ = (UniqueConstraint("terapeuta", "dia", "hora"),)

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int] = mapped_column(Integer, unique=True)
    terapeuta: Mapped[int] = mapped_column(Integer)                # id no Hamilton
    dia: Mapped[int] = mapped_column(Integer)                      # 0 = segunda
    hora: Mapped[str] = mapped_column(String(5))                   # HH:MM
    ate: Mapped[datetime] = mapped_column(DateTime(timezone=True))


class AvisoEquipe(Base):
    """Cada mensagem à equipe que espera um toque (confirmar o horário, paciente novo, confirmação da primeira
    sessão, mensalidade em aberto, paciente novo sem resposta): é por ela que o toque de quem
    é da equipe chega à pendência e ao paciente certos."""

    __tablename__ = "terapia_avisos_equipe"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    tipo: Mapped[str] = mapped_column(String(30), index=True)
    telefone: Mapped[str] = mapped_column(String(20), index=True)  # só dígitos, com DDI
    papel: Mapped[str] = mapped_column(String(15))                 # terapeuta | supervisor | coordenacao
    conversa_id: Mapped[int] = mapped_column(Integer, index=True)  # a do paciente
    chave: Mapped[str] = mapped_column(String(120))                # a da pendência
    dados: Mapped[dict] = mapped_column(JSONB, default=dict)
    aberto: Mapped[bool] = mapped_column(Boolean, default=True, index=True)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class PedidoFerias(Base):
    """Pedido de férias de quem atende (`prompts/equipe.md`), aberto como pendência local da
    coordenação (decisão 22)."""

    __tablename__ = "terapia_pedidos_ferias"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    telefone: Mapped[str] = mapped_column(String(20), index=True)
    nome: Mapped[str | None] = mapped_column(String(120))
    inicio: Mapped[date] = mapped_column(Date)
    fim: Mapped[date] = mapped_column(Date)
    conversou_com_supervisor: Mapped[bool] = mapped_column(Boolean)
    avisou_pacientes: Mapped[bool] = mapped_column(Boolean)
    observacao: Mapped[str | None] = mapped_column(Text)
    situacao: Mapped[str] = mapped_column(String(15), default="aguardando")  # aguardando | aprovado | recusado
    parecer: Mapped[str | None] = mapped_column(Text)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
