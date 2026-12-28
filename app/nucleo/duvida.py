"""A dúvida que a Sofia manda à coordenadora sem parar a conversa. Em
`estado["nucleo"]["duvida"]`, enquanto ela está aberta: a `fase` (`escolha`: a pessoa ainda não
disse se continua; `espera`; `segue`) e, na escolha, a `pergunta` que estava pendente antes."""

from app.db import sessao
from app.nucleo.agenda import agendar_lembrete_geral
from app.nucleo.conversas import marcar_estado, trava
from app.nucleo.envio import enviar_texto_fixo
from app.nucleo.modelos import Conversa
from app.nucleo.textos import usar_textos

ENCAMINHADA = "duvida.encaminhada"
CONTINUAR, ESPERAR = "Continuar o cadastro", "Esperar a resposta"
usar_textos(ENCAMINHADA)


def aberta(conversa: Conversa) -> dict | None:
    return conversa.estado.get("nucleo", {}).get("duvida")


def parada(conversa: Conversa) -> bool:
    """A conversa parou na dúvida: a pessoa não escolheu, ou espera a resposta."""
    return (aberta(conversa) or {}).get("fase") in ("escolha", "espera")


def esperando(conversa: Conversa) -> bool:
    return (aberta(conversa) or {}).get("fase") == "espera"


def _guardar(conversa: Conversa, d: dict | None) -> None:
    nucleo = conversa.estado.setdefault("nucleo", {})
    if d:
        nucleo["duvida"] = d
    else:
        nucleo.pop("duvida", None)
    marcar_estado(conversa)


def _devolver_pergunta(conversa: Conversa) -> None:
    if (conversa.pergunta_pendente or {}).get("texto_fixo") == ENCAMINHADA:
        conversa.pergunta_pendente = (aberta(conversa) or {}).get("pergunta")


async def encaminhar(conversa: Conversa, pergunta: dict | None) -> None:
    """O texto com a escolha. `pergunta`: a que estava pendente, que volta depois dela."""
    await enviar_texto_fixo(conversa, ENCAMINHADA)
    _guardar(conversa, {"fase": "escolha", "pergunta": pergunta})


def seguir(conversa: Conversa) -> bool:
    """A pessoa escreveu ou tocou: a conversa segue. True se ela estava parada na dúvida."""
    if not parada(conversa):
        return False
    _devolver_pergunta(conversa)
    _guardar(conversa, {"fase": "segue"})
    return True


async def esperar(conversa: Conversa) -> bool:
    """A pessoa prefere esperar. False se a dúvida já não está aberta."""
    if not aberta(conversa):
        return False
    pergunta = conversa.pergunta_pendente
    await enviar_texto_fixo(conversa, "duvida.esperar")
    conversa.pergunta_pendente = pergunta
    _guardar(conversa, {"fase": "espera"})
    await agendar_lembrete_geral(conversa)
    return True


def encerrar(conversa: Conversa) -> None:
    _devolver_pergunta(conversa)
    _guardar(conversa, None)


async def resolvida(conversa_id: int) -> None:
    """A equipe resolveu a dúvida sem responder por ela: a conversa fica com quem estava."""
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            await s.refresh(conversa)
            encerrar(conversa)
            await s.commit()
