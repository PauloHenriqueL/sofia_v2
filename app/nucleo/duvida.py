"""A dúvida que a Sofia manda à coordenadora sem parar a conversa. Em
`estado["nucleo"]["duvida"]`, enquanto ela está aberta: a `fase` (`escolha`: a pessoa ainda não
disse se continua; `espera`; `segue`) e, na escolha, a `pergunta` que estava pendente antes. Em
`estado["nucleo"]["respostas_guardadas"]`, as respostas que chegaram com a janela fechada e saem
quando ela escrever."""

from datetime import timedelta

from app.db import sessao
from app.nucleo import valores
from app.nucleo.agenda import agendar, agendar_lembrete_geral, primeiro_nome
from app.nucleo.conversas import marcar_estado, trava
from app.nucleo.envio import enviar_texto_fixo
from app.nucleo.modelos import Conversa
from app.nucleo.tempo import agora, proximo_inicio
from app.nucleo.textos import texto, usar_textos

ENCAMINHADA, AINDA_ESPERA, RESPOSTA = ("duvida.encaminhada", "duvida.ainda_espera",
                                       "duvida.resposta")
CONTINUAR, ESPERAR = "Continuar o cadastro", "Esperar a resposta"
AVISAR_DE_NOVO = timedelta(hours=3)
usar_textos(ENCAMINHADA, AINDA_ESPERA, RESPOSTA)


def aberta(conversa: Conversa) -> dict | None:
    return conversa.estado.get("nucleo", {}).get("duvida")


def parada(conversa: Conversa) -> bool:
    """A conversa parou na dúvida: a pessoa não escolheu, ou espera a resposta."""
    return (aberta(conversa) or {}).get("fase") in ("escolha", "espera")


def _guardar(conversa: Conversa, d: dict | None) -> None:
    nucleo = conversa.estado.setdefault("nucleo", {})
    if d:
        nucleo["duvida"] = d
    else:
        nucleo.pop("duvida", None)
    marcar_estado(conversa)


def _devolver_pergunta(conversa: Conversa) -> None:
    if (conversa.pergunta_pendente or {}).get("texto_fixo") in (ENCAMINHADA, AINDA_ESPERA):
        conversa.pergunta_pendente = (aberta(conversa) or {}).get("pergunta")


async def encaminhar(conversa: Conversa, pergunta: dict | None) -> None:
    """O texto com a escolha. `pergunta`: a que estava pendente, que volta depois dela."""
    await enviar_texto_fixo(conversa, ENCAMINHADA)
    _guardar(conversa, {"fase": "escolha", "pergunta": pergunta})
    conversa.lembrete_enviado = False
    await agendar_lembrete_geral(conversa)


async def agendar_aviso(conversa: Conversa, chave: str, resumo: str) -> None:
    """O segundo aviso à coordenadora, no horário de envio, se a pendência ainda está aberta."""
    quando = proximo_inicio(agora() + AVISAR_DE_NOVO, valores.valor("horario_envio_inicio"),
                            valores.valor("horario_envio_fim"))
    await agendar(conversa, quando, "duvida_sem_resposta", {"chave": chave, "resumo": resumo})


async def lembrar(conversa: Conversa) -> None:
    """O lembrete de quem parou na dúvida: quem deve a resposta é a Allos."""
    d = aberta(conversa)
    pergunta = d.get("pergunta") if d["fase"] == "escolha" else conversa.pergunta_pendente
    await enviar_texto_fixo(conversa, AINDA_ESPERA, {"nome": primeiro_nome(conversa)})
    _guardar(conversa, {"fase": "escolha", "pergunta": pergunta})


def assinada(resposta: str) -> str:
    """O que a coordenadora escreveu, com a linha que diz de quem é."""
    return texto(RESPOSTA).montar({"resposta": resposta})[0][0]


def guardar_resposta(conversa: Conversa, resposta: str) -> None:
    encerrar(conversa)
    conversa.estado["nucleo"].setdefault("respostas_guardadas", []).append(resposta)
    marcar_estado(conversa)


async def entregar(conversa: Conversa) -> bool:
    """A pessoa escreveu: saem as respostas guardadas, mesmo com a conversa na coordenadora. False
    se não há."""
    respostas = conversa.estado["nucleo"].pop("respostas_guardadas", [])
    for r in respostas:
        await enviar_texto_fixo(conversa, RESPOSTA, {"resposta": r})
    return bool(respostas)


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
