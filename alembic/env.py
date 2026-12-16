"""Migrações de todas as partes, sobre a mesma `Base` (docs/arquitetura.md)."""

import asyncio
import importlib
from logging.config import fileConfig
from pathlib import Path

from alembic import context
from sqlalchemy.ext.asyncio import create_async_engine

from app.config import config as configuracao
from app.db import Base

fileConfig(context.config.config_file_name)

APP = Path(__file__).resolve().parents[1] / "app"
for arquivo in sorted(APP.rglob("modelos.py")):
    importlib.import_module(".".join(arquivo.relative_to(APP.parent).with_suffix("").parts))

target_metadata = Base.metadata


def _migrar(conexao) -> None:
    context.configure(connection=conexao, target_metadata=target_metadata, compare_type=True)
    with context.begin_transaction():
        context.run_migrations()


async def _online() -> None:
    motor = create_async_engine(configuracao.database_url)
    async with motor.connect() as conexao:
        await conexao.run_sync(_migrar)
    await motor.dispose()


if context.is_offline_mode():
    context.configure(url=configuracao.database_url, target_metadata=target_metadata,
                      literal_binds=True)
    with context.begin_transaction():
        context.run_migrations()
else:
    asyncio.run(_online())
