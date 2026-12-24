"""Tabelas próprias da terapia: as filas e reservas das faixas, os avisos à equipe (para ler os
toques dela), os pedidos de férias (decisão 22) e os resultados do acompanhamento (decisão 44)."""

from datetime import date, datetime

from sqlalchemy import Boolean, Date, DateTime, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class FilaFaixa(Base):
    """Quem está na fila de uma faixa, ou com a vaga reservada até as 21h do dia seguinte
    (terapia, etapa 8). A linha some quando a pessoa paga, sai da fila ou a reserva vence."""

    __tablename__ = "terapia_fila_faixa"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int] = mapped_column(Integer, index=True)
    faixa: Mapped[str] = mapped_column(String(3))                  # 200 | 150
    situacao: Mapped[str] = mapped_column(String(10))              # fila | reserva
    reserva_ate: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    desde: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class AvisoEquipe(Base):
    """Cada mensagem à equipe que espera um toque (paciente novo, confirmação da primeira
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


class Resultado(Base):
    """Uma linha por conversa com as notas e respostas do acompanhamento, para os relatórios
    (`docs/resultados.md`). Sem nome, telefone nem texto livre: ela fica, sem o `conversa_id`,
    quando a conversa é apagada."""

    __tablename__ = "terapia_resultados"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int | None] = mapped_column(Integer, unique=True)
    teste: Mapped[bool] = mapped_column(Boolean)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    atualizado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True),
                                                    server_default=func.now(), onupdate=func.now())

    clinica: Mapped[str | None] = mapped_column(String(10))        # allos | escola
    faixa: Mapped[str | None] = mapped_column(String(3))           # 200 | 150
    parceiro: Mapped[str | None] = mapped_column(String(80))       # o slug da ficha

    descoberta_em: Mapped[date | None] = mapped_column(Date)
    nota_geral_antes: Mapped[int | None] = mapped_column(Integer)
    nota_problema_antes: Mapped[int | None] = mapped_column(Integer)

    primeira_sessao_em: Mapped[date | None] = mapped_column(Date)
    terapeuta_primeira_sessao: Mapped[int | None] = mapped_column(Integer)  # id no Hamilton
    teve_problema: Mapped[bool | None] = mapped_column(Boolean)
    decisao_terapeuta: Mapped[str | None] = mapped_column(String(10))       # continuar | trocar
    nps: Mapped[int | None] = mapped_column(Integer)

    sessenta_em: Mapped[date | None] = mapped_column(Date)
    terapeuta_sessenta: Mapped[int | None] = mapped_column(Integer)
    situacao: Mapped[str | None] = mapped_column(String(15))  # em_atendimento | parou | nao_comecou
    nota_geral_depois: Mapped[int | None] = mapped_column(Integer)
    nota_problema_depois: Mapped[int | None] = mapped_column(Integer)
    outro_problema_antes: Mapped[int | None] = mapped_column(Integer)
    outro_problema_depois: Mapped[int | None] = mapped_column(Integer)
    melhorou: Mapped[bool | None] = mapped_column(Boolean)
    terapia_fora: Mapped[bool | None] = mapped_column(Boolean)
    motivo_saida: Mapped[str | None] = mapped_column(String(20))      # só a categoria
    resposta_contato: Mapped[str | None] = mapped_column(String(15))  # sem_interesse | nao_saiu
