import asyncio
import logging
from contextlib import asynccontextmanager

from fastapi import FastAPI

from app import fluxos, registros
from app.adaptadores.whatsapp.rotas import router as rotas_whatsapp
from app.nucleo import agenda, textos, valores
from app.painel.rotas import router as rotas_painel

log = logging.getLogger(__name__)


@asynccontextmanager
async def lifespan(_: FastAPI):
    registros.configurar()
    fluxos.registrar()
    await valores.carregar()
    for aviso in await textos.carregar():
        log.warning("textos: %s", aviso)
    tarefas = [asyncio.create_task(t()) for t in
               (agenda.laco, agenda.checar_openai, agenda.atualizar_equipe)]
    yield
    for t in tarefas:
        t.cancel()


app = FastAPI(title="Sofia", lifespan=lifespan, docs_url=None, redoc_url=None, openapi_url=None)
app.include_router(rotas_whatsapp)
app.include_router(rotas_painel)
