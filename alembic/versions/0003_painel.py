"""painel: usuários, registro de acesso e inscrições de notificação

Revision ID: 0003
Revises: 0002
Create Date: 2026-12-16 20:00:00-03:00

"""
from typing import Sequence, Union

from alembic import op
import sqlalchemy as sa

revision: str = '0003'
down_revision: Union[str, Sequence[str], None] = '0002'
branch_labels: Union[str, Sequence[str], None] = None
depends_on: Union[str, Sequence[str], None] = None


def upgrade() -> None:
    op.create_table(
        'painel_usuarios',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('login', sa.String(60), nullable=False, unique=True),
        sa.Column('nome', sa.String(120), nullable=False),
        sa.Column('senha_hash', sa.String(100), nullable=False),
        sa.Column('papel', sa.String(20), nullable=False),
        sa.Column('ativo', sa.Boolean(), nullable=False),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )
    op.create_table(
        'painel_acessos',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('usuario_id', sa.Integer(), sa.ForeignKey('painel_usuarios.id'), nullable=False),
        sa.Column('conversa_id', sa.Integer(), nullable=False, index=True),
        sa.Column('motivo', sa.Text()),
        sa.Column('quando', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False, index=True),
    )
    op.create_table(
        'painel_inscricoes_push',
        sa.Column('id', sa.Integer(), primary_key=True),
        sa.Column('usuario_id', sa.Integer(), sa.ForeignKey('painel_usuarios.id'), nullable=False),
        sa.Column('endpoint', sa.Text(), nullable=False, unique=True),
        sa.Column('p256dh', sa.String(200), nullable=False),
        sa.Column('auth', sa.String(100), nullable=False),
        sa.Column('criado_em', sa.DateTime(timezone=True), server_default=sa.func.now(), nullable=False),
    )


def downgrade() -> None:
    op.drop_table('painel_inscricoes_push')
    op.drop_table('painel_acessos')
    op.drop_table('painel_usuarios')
