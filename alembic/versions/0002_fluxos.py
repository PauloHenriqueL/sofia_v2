"""fluxos: filas das faixas, avisos à equipe e pedidos de férias

Revision ID: 0002
Revises: 0001
Create Date: 2026-12-16 19:00:00-03:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '0002'
down_revision: Union[str, Sequence[str], None] = '0001'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'terapia_fila_faixa',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('conversa_id', sa.Integer(), nullable=False),
        sa.Column('faixa', sa.String(3), nullable=False),
        sa.Column('situacao', sa.String(10), nullable=False),
        sa.Column('reserva_ate', sa.DateTime(timezone=True)),
        sa.Column('desde', sa.DateTime(timezone=True), server_default=sa.func.now(),
                  nullable=False),
    )
    op.create_index('ix_terapia_fila_faixa_conversa_id', 'terapia_fila_faixa', ['conversa_id'])
    op.create_table(
        'terapia_avisos_equipe',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('tipo', sa.String(30), nullable=False),
        sa.Column('telefone', sa.String(20), nullable=False),
        sa.Column('papel', sa.String(15), nullable=False),
        sa.Column('conversa_id', sa.Integer(), nullable=False),
        sa.Column('chave', sa.String(120), nullable=False),
        sa.Column('dados', postgresql.JSONB(), nullable=False),
        sa.Column('aberto', sa.Boolean(), nullable=False),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.func.now(),
                  nullable=False),
    )
    for coluna in ('tipo', 'telefone', 'conversa_id', 'aberto'):
        op.create_index(f'ix_terapia_avisos_equipe_{coluna}', 'terapia_avisos_equipe', [coluna])
    op.create_table(
        'terapia_pedidos_ferias',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('telefone', sa.String(20), nullable=False),
        sa.Column('nome', sa.String(120)),
        sa.Column('inicio', sa.Date(), nullable=False),
        sa.Column('fim', sa.Date(), nullable=False),
        sa.Column('conversou_com_supervisor', sa.Boolean(), nullable=False),
        sa.Column('avisou_pacientes', sa.Boolean(), nullable=False),
        sa.Column('observacao', sa.Text()),
        sa.Column('situacao', sa.String(15), nullable=False),
        sa.Column('parecer', sa.Text()),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.func.now(),
                  nullable=False),
    )
    op.create_index('ix_terapia_pedidos_ferias_telefone', 'terapia_pedidos_ferias', ['telefone'])


def downgrade() -> None:
    op.drop_table('terapia_pedidos_ferias')
    op.drop_table('terapia_avisos_equipe')
    op.drop_table('terapia_fila_faixa')
