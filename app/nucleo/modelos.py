from datetime import datetime

from sqlalchemy import Boolean, DateTime, ForeignKey, Integer, String, Text, func
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db import Base


class Conversa(Base):
    """Uma por telefone. As colunas são do núcleo; cada fluxo guarda os seus campos em
    `estado[<nome do fluxo>]`."""

    __tablename__ = "conversas"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    telefone: Mapped[str] = mapped_column(String(20), unique=True)
    nome: Mapped[str | None] = mapped_column(String(120))
    nome_perfil: Mapped[str | None] = mapped_column(String(120))
    origem: Mapped[str | None] = mapped_column(String(120))
    modo: Mapped[str] = mapped_column(String(10), default="venda")          # venda | paciente | equipe
    fluxo: Mapped[str | None] = mapped_column(String(20))
    etapa: Mapped[str | None] = mapped_column(String(60))

    com_coordenadora: Mapped[bool] = mapped_column(Boolean, default=False)
    coordenadora_desde: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    motivo_coordenadora: Mapped[str | None] = mapped_column(String(40))
    aviso_coordenadora_enviado: Mapped[bool] = mapped_column(Boolean, default=False)
    assumida_por: Mapped[str | None] = mapped_column(String(60))
    sofia_de_volta: Mapped[bool] = mapped_column(Boolean, default=False)

    ultima_mensagem_pessoa: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    ultima_mensagem: Mapped[datetime | None] = mapped_column(DateTime(timezone=True), index=True)
    pergunta_pendente: Mapped[dict | None] = mapped_column(JSONB)
    lembrete_enviado: Mapped[bool] = mapped_column(Boolean, default=False)
    retomada_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    nao_vai_seguir: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    apagar: Mapped[list] = mapped_column(JSONB, default=list)
    fichas: Mapped[list] = mapped_column(JSONB, default=list)
    reconhecida_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    estado: Mapped[dict] = mapped_column(JSONB, default=dict)

    criada_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Mensagem(Base):
    """Entrada e saída. Texto fixo guarda o nome e a versão do texto; CPF sai mascarado (A18)."""

    __tablename__ = "mensagens"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int] = mapped_column(ForeignKey("conversas.id"), index=True)
    direcao: Mapped[str] = mapped_column(String(7))                 # entrada | saida
    autor: Mapped[str] = mapped_column(String(14))                  # pessoa | sofia | coordenadora
    tipo: Mapped[str] = mapped_column(String(12))
    texto: Mapped[str | None] = mapped_column(Text)
    texto_fixo: Mapped[str | None] = mapped_column(String(80))
    versao_texto: Mapped[str | None] = mapped_column(String(40))
    botoes: Mapped[list | None] = mapped_column(JSONB)
    dados: Mapped[dict | None] = mapped_column(JSONB)
    wamid: Mapped[str | None] = mapped_column(String(120), unique=True)
    usuario: Mapped[str | None] = mapped_column(String(60))
    fora_do_modelo: Mapped[bool] = mapped_column(Boolean, default=False)
    criada_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(),
                                                index=True)


class Evento(Base):
    """Evento do funil: sem nome de pessoa e sem prazo de guarda."""

    __tablename__ = "eventos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int | None] = mapped_column(Integer, index=True)
    tipo: Mapped[str] = mapped_column(String(40), index=True)
    fluxo: Mapped[str | None] = mapped_column(String(20))
    etapa: Mapped[str | None] = mapped_column(String(60))
    origem: Mapped[str | None] = mapped_column(String(120))
    dados: Mapped[dict] = mapped_column(JSONB, default=dict)
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now(),
                                                index=True)


class Agendamento(Base):
    __tablename__ = "agendamentos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int | None] = mapped_column(ForeignKey("conversas.id"), index=True)
    tipo: Mapped[str] = mapped_column(String(60))
    fluxo: Mapped[str | None] = mapped_column(String(20))
    quando: Mapped[datetime] = mapped_column(DateTime(timezone=True), index=True)
    dados: Mapped[dict] = mapped_column(JSONB, default=dict)
    feito_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    cancelado_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class Pendencia(Base):
    """Espelho local das pendências do Hamilton, para a tela de pendências do painel. Também guarda
    as que só existem aqui (pedido de férias, decisão 22)."""

    __tablename__ = "pendencias"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    conversa_id: Mapped[int | None] = mapped_column(ForeignKey("conversas.id"), index=True)
    chave: Mapped[str] = mapped_column(String(120), unique=True)
    tipo: Mapped[str] = mapped_column(String(40))
    descricao: Mapped[str] = mapped_column(String(255))
    quem: Mapped[str] = mapped_column(String(20))
    prazo: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    dados: Mapped[dict] = mapped_column(JSONB, default=dict)
    hamilton_id: Mapped[int | None] = mapped_column(Integer)
    aberta: Mapped[bool] = mapped_column(Boolean, default=True, index=True)
    aberta_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
    fechada_em: Mapped[datetime | None] = mapped_column(DateTime(timezone=True))
    resolucao: Mapped[str | None] = mapped_column(String(255))
    resolvida_por: Mapped[str | None] = mapped_column(String(60))


class Valor(Base):
    """Valor do painel. Cada mudança é uma linha nova: a última de cada chave vale."""

    __tablename__ = "valores"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    chave: Mapped[str] = mapped_column(String(60), index=True)
    valor: Mapped[object] = mapped_column(JSONB)
    usuario: Mapped[str | None] = mapped_column(String(60))
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class TextoEditado(Base):
    """Texto fixo ou prompt salvo no painel (decisão 23). Cada salvamento é uma linha nova; a última
    de cada nome vale. `conteudo` vazio (None) = voltar ao do pacote."""

    __tablename__ = "textos_editados"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(80), index=True)
    partes: Mapped[list | None] = mapped_column(JSONB)
    botoes: Mapped[list | None] = mapped_column(JSONB)
    usuario: Mapped[str | None] = mapped_column(String(60))
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())


class TextoNovo(Base):
    """Texto criado pela equipe no painel e ligado a etapas da venda (decisão 36). O texto e os
    botões ficam em `textos_editados`; sem etapa nenhuma, o texto está desligado."""

    __tablename__ = "textos_novos"

    id: Mapped[int] = mapped_column(Integer, primary_key=True)
    nome: Mapped[str] = mapped_column(String(80), unique=True)
    etapas: Mapped[list] = mapped_column(JSONB, default=list)
    quando: Mapped[str] = mapped_column(Text)
    usuario: Mapped[str | None] = mapped_column(String(60))
    criado_em: Mapped[datetime] = mapped_column(DateTime(timezone=True), server_default=func.now())
