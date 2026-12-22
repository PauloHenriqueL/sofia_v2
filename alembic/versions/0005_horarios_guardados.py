"""terapia: horários reservados de quem ainda não pagou (decisão 39)

Revision ID: 0005
Revises: 0004
Create Date: 2026-12-22 12:00:00-03:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '0005'
down_revision: Union[str, Sequence[str], None] = '0004'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'terapia_horarios_guardados',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('conversa_id', sa.Integer(), nullable=False, unique=True),
        sa.Column('terapeuta', sa.Integer(), nullable=False),
        sa.Column('dia', sa.Integer(), nullable=False),
        sa.Column('hora', sa.String(5), nullable=False),
        sa.Column('ate', sa.DateTime(timezone=True), nullable=False),
        sa.UniqueConstraint('terapeuta', 'dia', 'hora'),
    )


def downgrade() -> None:
    op.drop_table('terapia_horarios_guardados')
