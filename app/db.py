from sqlalchemy.ext.asyncio import async_sessionmaker, create_async_engine
from sqlalchemy.orm import DeclarativeBase

from app.config import config

engine = create_async_engine(config.database_url, pool_pre_ping=True)
sessao = async_sessionmaker(engine, expire_on_commit=False)


class Base(DeclarativeBase):
    pass
