"""As notas e respostas do acompanhamento em `terapia_resultados`, para os relatórios da equipe
(decisão 44; `docs/resultados.md`). O fluxo segue pelo estado da conversa: a tabela é só a cópia
para consulta, sem nome, telefone nem texto livre."""

import logging

from sqlalchemy import delete, select, update
from sqlalchemy.exc import SQLAlchemyError

from app.db import sessao
from app.fluxos.terapia import estado, variante
from app.fluxos.terapia.modelos import Resultado
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)


async def anotar(conversa, **campos) -> None:
    """Grava os campos na linha da conversa, na mesma transação do turno. Um valor que a tabela não
    aceita fica só no estado: a pessoa nunca fica sem resposta por causa do relatório. O erro do
    banco traz os valores, e por isso o log leva só o tipo dele."""
    s = nucleo.sessao_de(conversa)
    t = estado.de(conversa)
    contexto = {"clinica": t.get("clinica"), "faixa": t.get("faixa"),
                "parceiro": variante.de(conversa).parceiro(conversa)}
    conversa_id = conversa.id
    try:
        async with s.begin_nested():
            linha = await s.scalar(select(Resultado).where(Resultado.conversa_id == conversa_id))
            if linha is None:
                linha = Resultado(conversa_id=conversa_id,
                                  teste=nucleo.numero_de_teste(conversa.telefone))
                s.add(linha)
            for campo, valor in {**contexto, **campos}.items():
                setattr(linha, campo, valor)
    except SQLAlchemyError as erro:
        log.error("conversa %s: resultado não gravado (%s): %s", conversa_id,
                  ", ".join(campos), type(erro).__name__)


async def soltar(conversa_id: int) -> None:
    """A conversa foi apagada: a linha de teste some, e a das outras fica sem o elo com ela."""
    async with sessao() as s:
        await s.execute(delete(Resultado).where(Resultado.conversa_id == conversa_id,
                                                Resultado.teste))
        await s.execute(update(Resultado).where(Resultado.conversa_id == conversa_id)
                        .values(conversa_id=None))
        await s.commit()
