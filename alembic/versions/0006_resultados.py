"""terapia: as notas e respostas do acompanhamento, uma linha por conversa (decisão 44)

Revision ID: 0006
Revises: 0005
Create Date: 2026-12-24 12:00:00-03:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '0006'
down_revision: Union[str, Sequence[str], None] = '0005'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'terapia_resultados',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('conversa_id', sa.Integer(), unique=True),
        sa.Column('teste', sa.Boolean(), nullable=False),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column('atualizado_em', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
        sa.Column('clinica', sa.String(10)),
        sa.Column('faixa', sa.String(3)),
        sa.Column('parceiro', sa.String(80)),
        sa.Column('descoberta_em', sa.Date()),
        sa.Column('nota_geral_antes', sa.Integer()),
        sa.Column('nota_problema_antes', sa.Integer()),
        sa.Column('primeira_sessao_em', sa.Date()),
        sa.Column('terapeuta_primeira_sessao', sa.Integer()),
        sa.Column('teve_problema', sa.Boolean()),
        sa.Column('decisao_terapeuta', sa.String(10)),
        sa.Column('nps', sa.Integer()),
        sa.Column('sessenta_em', sa.Date()),
        sa.Column('terapeuta_sessenta', sa.Integer()),
        sa.Column('situacao', sa.String(15)),
        sa.Column('nota_geral_depois', sa.Integer()),
        sa.Column('nota_problema_depois', sa.Integer()),
        sa.Column('outro_problema_antes', sa.Integer()),
        sa.Column('outro_problema_depois', sa.Integer()),
        sa.Column('melhorou', sa.Boolean()),
        sa.Column('terapia_fora', sa.Boolean()),
        sa.Column('motivo_saida', sa.String(20)),
        sa.Column('resposta_contato', sa.String(15)),
    )


def downgrade() -> None:
    op.drop_table('terapia_resultados')
