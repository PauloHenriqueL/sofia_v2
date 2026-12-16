"""nucleo

Revision ID: 0001
Revises: 
Create Date: 2026-12-16 11:17:36.934419-03:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

# revision identifiers, used by Alembic.
revision: str = '0001'
down_revision: Union[str, Sequence[str], None] = None
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    """Upgrade schema."""
    op.create_table('conversas',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('telefone', sa.String(length=20), nullable=False),
    sa.Column('nome', sa.String(length=120), nullable=True),
    sa.Column('nome_perfil', sa.String(length=120), nullable=True),
    sa.Column('origem', sa.String(length=120), nullable=True),
    sa.Column('modo', sa.String(length=10), nullable=False),
    sa.Column('fluxo', sa.String(length=20), nullable=True),
    sa.Column('etapa', sa.String(length=60), nullable=True),
    sa.Column('com_coordenadora', sa.Boolean(), nullable=False),
    sa.Column('coordenadora_desde', sa.DateTime(timezone=True), nullable=True),
    sa.Column('motivo_coordenadora', sa.String(length=40), nullable=True),
    sa.Column('aviso_coordenadora_enviado', sa.Boolean(), nullable=False),
    sa.Column('assumida_por', sa.String(length=60), nullable=True),
    sa.Column('sofia_de_volta', sa.Boolean(), nullable=False),
    sa.Column('ultima_mensagem_pessoa', sa.DateTime(timezone=True), nullable=True),
    sa.Column('ultima_mensagem', sa.DateTime(timezone=True), nullable=True),
    sa.Column('pergunta_pendente', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('lembrete_enviado', sa.Boolean(), nullable=False),
    sa.Column('retomada_em', sa.DateTime(timezone=True), nullable=True),
    sa.Column('nao_vai_seguir', sa.DateTime(timezone=True), nullable=True),
    sa.Column('apagar', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('fichas', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('reconhecida_em', sa.DateTime(timezone=True), nullable=True),
    sa.Column('estado', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('criada_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('telefone')
    )
    op.create_index(op.f('ix_conversas_ultima_mensagem'), 'conversas', ['ultima_mensagem'], unique=False)
    op.create_table('eventos',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('conversa_id', sa.Integer(), nullable=True),
    sa.Column('tipo', sa.String(length=40), nullable=False),
    sa.Column('fluxo', sa.String(length=20), nullable=True),
    sa.Column('etapa', sa.String(length=60), nullable=True),
    sa.Column('origem', sa.String(length=120), nullable=True),
    sa.Column('dados', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_eventos_conversa_id'), 'eventos', ['conversa_id'], unique=False)
    op.create_index(op.f('ix_eventos_criado_em'), 'eventos', ['criado_em'], unique=False)
    op.create_index(op.f('ix_eventos_tipo'), 'eventos', ['tipo'], unique=False)
    op.create_table('textos_editados',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('nome', sa.String(length=80), nullable=False),
    sa.Column('partes', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('botoes', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('usuario', sa.String(length=60), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_textos_editados_nome'), 'textos_editados', ['nome'], unique=False)
    op.create_table('valores',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('chave', sa.String(length=60), nullable=False),
    sa.Column('valor', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('usuario', sa.String(length=60), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_valores_chave'), 'valores', ['chave'], unique=False)
    op.create_table('agendamentos',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('conversa_id', sa.Integer(), nullable=True),
    sa.Column('tipo', sa.String(length=60), nullable=False),
    sa.Column('fluxo', sa.String(length=20), nullable=True),
    sa.Column('quando', sa.DateTime(timezone=True), nullable=False),
    sa.Column('dados', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('feito_em', sa.DateTime(timezone=True), nullable=True),
    sa.Column('cancelado_em', sa.DateTime(timezone=True), nullable=True),
    sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['conversa_id'], ['conversas.id'], ),
    sa.PrimaryKeyConstraint('id')
    )
    op.create_index(op.f('ix_agendamentos_conversa_id'), 'agendamentos', ['conversa_id'], unique=False)
    op.create_index(op.f('ix_agendamentos_quando'), 'agendamentos', ['quando'], unique=False)
    op.create_table('mensagens',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('conversa_id', sa.Integer(), nullable=False),
    sa.Column('direcao', sa.String(length=7), nullable=False),
    sa.Column('autor', sa.String(length=14), nullable=False),
    sa.Column('tipo', sa.String(length=12), nullable=False),
    sa.Column('texto', sa.Text(), nullable=True),
    sa.Column('texto_fixo', sa.String(length=80), nullable=True),
    sa.Column('versao_texto', sa.String(length=40), nullable=True),
    sa.Column('botoes', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('dados', postgresql.JSONB(astext_type=sa.Text()), nullable=True),
    sa.Column('wamid', sa.String(length=120), nullable=True),
    sa.Column('usuario', sa.String(length=60), nullable=True),
    sa.Column('fora_do_modelo', sa.Boolean(), nullable=False),
    sa.Column('criada_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.ForeignKeyConstraint(['conversa_id'], ['conversas.id'], ),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('wamid')
    )
    op.create_index(op.f('ix_mensagens_conversa_id'), 'mensagens', ['conversa_id'], unique=False)
    op.create_index(op.f('ix_mensagens_criada_em'), 'mensagens', ['criada_em'], unique=False)
    op.create_table('pendencias',
    sa.Column('id', sa.Integer(), nullable=False),
    sa.Column('conversa_id', sa.Integer(), nullable=True),
    sa.Column('chave', sa.String(length=120), nullable=False),
    sa.Column('tipo', sa.String(length=40), nullable=False),
    sa.Column('descricao', sa.String(length=255), nullable=False),
    sa.Column('quem', sa.String(length=20), nullable=False),
    sa.Column('prazo', sa.DateTime(timezone=True), nullable=True),
    sa.Column('dados', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
    sa.Column('hamilton_id', sa.Integer(), nullable=True),
    sa.Column('aberta', sa.Boolean(), nullable=False),
    sa.Column('aberta_em', sa.DateTime(timezone=True), server_default=sa.text('now()'), nullable=False),
    sa.Column('fechada_em', sa.DateTime(timezone=True), nullable=True),
    sa.Column('resolucao', sa.String(length=255), nullable=True),
    sa.Column('resolvida_por', sa.String(length=60), nullable=True),
    sa.ForeignKeyConstraint(['conversa_id'], ['conversas.id'], ),
    sa.PrimaryKeyConstraint('id'),
    sa.UniqueConstraint('chave')
    )
    op.create_index(op.f('ix_pendencias_aberta'), 'pendencias', ['aberta'], unique=False)
    op.create_index(op.f('ix_pendencias_conversa_id'), 'pendencias', ['conversa_id'], unique=False)


def downgrade() -> None:
    """Downgrade schema."""
    op.drop_index(op.f('ix_pendencias_conversa_id'), table_name='pendencias')
    op.drop_index(op.f('ix_pendencias_aberta'), table_name='pendencias')
    op.drop_table('pendencias')
    op.drop_index(op.f('ix_mensagens_criada_em'), table_name='mensagens')
    op.drop_index(op.f('ix_mensagens_conversa_id'), table_name='mensagens')
    op.drop_table('mensagens')
    op.drop_index(op.f('ix_agendamentos_quando'), table_name='agendamentos')
    op.drop_index(op.f('ix_agendamentos_conversa_id'), table_name='agendamentos')
    op.drop_table('agendamentos')
    op.drop_index(op.f('ix_valores_chave'), table_name='valores')
    op.drop_table('valores')
    op.drop_index(op.f('ix_textos_editados_nome'), table_name='textos_editados')
    op.drop_table('textos_editados')
    op.drop_index(op.f('ix_eventos_tipo'), table_name='eventos')
    op.drop_index(op.f('ix_eventos_criado_em'), table_name='eventos')
    op.drop_index(op.f('ix_eventos_conversa_id'), table_name='eventos')
    op.drop_table('eventos')
    op.drop_index(op.f('ix_conversas_ultima_mensagem'), table_name='conversas')
    op.drop_table('conversas')
