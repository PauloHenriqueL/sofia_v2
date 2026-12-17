"""textos novos por etapa, criados no painel (decisão 36)

Revision ID: 0004
Revises: 0003
Create Date: 2026-12-17 12:00:00-03:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa
from sqlalchemy.dialects import postgresql

revision: str = '0004'
down_revision: Union[str, Sequence[str], None] = '0003'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'textos_novos',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('nome', sa.String(80), nullable=False, unique=True),
        sa.Column('etapas', postgresql.JSONB(astext_type=sa.Text()), nullable=False),
        sa.Column('quando', sa.Text(), nullable=False),
        sa.Column('usuario', sa.String(60)),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table('textos_novos')
