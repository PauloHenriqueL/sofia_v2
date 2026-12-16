"""Chamada da coordenadora, crise e a conversa assumida ou devolvida (contratos.md, seção 3)."""

import asyncio
import logging
import time

from sqlalchemy import select

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.whatsapp.api import limpar_variavel
from app.db import sessao
from app.nucleo import valores
from app.nucleo.conversas import sessao_de, trava
from app.nucleo.envio import enviar_modelo_meta, enviar_texto_fixo
from app.nucleo.modelos import Conversa
from app.nucleo.pendencias import abrir_pendencia
from app.nucleo.tempo import agora, janela_aberta
from app.nucleo.textos import texto, usar_textos
from app.painel.api import notificar

log = logging.getLogger(__name__)

# Os que só avisam; os outros passam a conversa (no modo equipe, nenhum passa).
SO_AVISA = {"pagamento_nao_aparece", "risco", "problema", "pagou_e_nao_terminou",
            "equipe.nao_posso_atender", "iniciar_troca", "confirmar_sessao",
            "parou_na_marcacao_com_tudo_pago_pelo_parceiro_parceiros",
            "paciente_novo_sem_resposta"}
A_QUALQUER_HORA = {"crise", "risco"}
TAMANHO_DO_TRECHO = 200
CONTATOS_VALEM = 3600

_contatos: tuple[float, list] = (0.0, [])
_em_andamento: set[asyncio.Task] = set()

usar_textos(*(f"motivo.{m}" for m in ("crise", "pedido_humano", "nao_e_paciente", "outro",
                                      "pagamento_nao_aparece", "audio.sem_transcricao",
                                      "anexo.recebido", "falha.ia")))


async def contatos_da_equipe() -> list:
    """Os contatos do Hamilton, guardados por uma hora."""
    global _contatos
    if time.monotonic() - _contatos[0] > CONTATOS_VALEM:
        _contatos = (time.monotonic(), await hamilton.contatos_equipe())
    return _contatos[1]


def digitos(telefone: str | None) -> str:
    return "".join(c for c in telefone or "" if c.isdigit())


async def coordenacao() -> list:
    vistos, saida = set(), []
    for item in await contatos_da_equipe():
        for c in item.coordenacao:
            if c.whatsapp and digitos(c.whatsapp) not in vistos:
                vistos.add(digitos(c.whatsapp))
                saida.append(c)
    return saida


def quem_e(conversa: Conversa) -> str:
    return conversa.nome or conversa.nome_perfil or conversa.telefone


async def chamar_coordenadora(conversa: Conversa, motivo: str, resumo: str = "", *,
                              marcadores: dict | None = None) -> None:
    """Abre o chamado: a frase do motivo vai à coordenação (direto, com a janela aberta; senão
    pelo `alerta_thaina`, das 9h às 21h, menos crise e risco), ao painel (notificação) e à
    pendência. Os motivos que passam a conversa param a Sofia até a devolução. Em `marcadores`:
    os marcadores da frase (`quem`, o nome completo com o terapeuta entre parênteses; `trecho`,
    `idade`, `data e hora`, `terapeuta` como nome) e `paciente_id` e `terapeuta_id` (ids do
    Hamilton, para a pendência). O aviso à coordenação sai numa tarefa à parte, que espera a
    trava da conversa dela sem segurar a desta; a notificação do painel é imediata."""
    dados = {"resumo": resumo, **(marcadores or {})}
    nome_frase = f"motivo.{motivo}"
    frase = texto(nome_frase).montar(dados)[0][0]
    quem = dados.get("quem") or quem_e(conversa)
    passa = conversa.modo != "equipe" and motivo not in SO_AVISA
    if passa:
        conversa.com_coordenadora = True
        conversa.coordenadora_desde = agora()
        conversa.motivo_coordenadora = motivo
        conversa.aviso_coordenadora_enviado = False
        conversa.sofia_de_volta = False
    await sessao_de(conversa).commit()
    log.info("conversa %s: chamado %s (%s)", conversa.id, motivo, "passa" if passa else "avisa")
    await abrir_pendencia(conversa, f"chamado:{conversa.id}:{motivo}:{agora():%Y%m%d%H%M%S}",
                          "coordenacao", agora(), {
                              "tipo": "chamado_coordenadora", "descricao": f"{quem} {frase}",
                              "motivo": motivo, "passa": passa,
                              "paciente": dados.get("paciente_id"),
                              "terapeuta": dados.get("terapeuta_id")})
    url = f"/painel/conversas/{conversa.id}"
    await notificar(f"Chamado: {motivo}", f"{quem} {frase}", url)
    tarefa = asyncio.create_task(_avisar_coordenacao(quem, frase, motivo in A_QUALQUER_HORA))
    _em_andamento.add(tarefa)
    tarefa.add_done_callback(_em_andamento.discard)


async def _enviar_chamado_direto(conversa: Conversa, quem: str, frase: str) -> bool:
    if not janela_aberta(conversa.ultima_mensagem_pessoa):
        return False
    await enviar_texto_fixo(conversa, "coordenadora.chamado_janela_aberta",
                            {"quem": quem, "motivo": frase})
    await sessao_de(conversa).commit()
    return True


async def _avisar_coordenacao(quem: str, frase: str, a_qualquer_hora: bool) -> None:
    try:
        destinos = await coordenacao()
    except hamilton.ErroHamilton as erro:
        log.warning("chamado: contatos do Hamilton indisponíveis (%s)", erro.status)
        destinos = []
    if not destinos:
        log.warning("chamado sem destinatário: nenhuma pessoa na coordenação do Hamilton")
    for c in destinos:
        try:
            await _avisar(digitos(c.whatsapp), quem, frase, a_qualquer_hora)
        except Exception:
            log.exception("chamado: o aviso a uma pessoa da coordenação não saiu")


async def _avisar(telefone: str, quem: str, frase: str, a_qualquer_hora: bool) -> None:
    async with trava(telefone), sessao() as s:
        conversa = await s.scalar(select(Conversa).where(Conversa.telefone == telefone))
        if conversa is not None and await _enviar_chamado_direto(conversa, quem, frase):
            return
    await enviar_modelo_meta(telefone, "alerta_thaina",
                             [limpar_variavel(quem, 200), limpar_variavel(frase, 900)],
                             a_qualquer_hora=a_qualquer_hora)


async def acionar_crise(conversa: Conversa, trecho: str) -> None:
    """Crise (ferramenta ou lista de sinais): a mensagem fixa com o CVV, o SAMU e o 190, e o
    chamado com o motivo `crise`, a qualquer hora; a conversa passa para a coordenadora."""
    log.warning("conversa %s: crise", conversa.id)
    await enviar_texto_fixo(conversa, "crise.pessoa")
    await chamar_coordenadora(conversa, "crise", marcadores={
        "trecho": limpar_variavel(trecho, TAMANHO_DO_TRECHO)})


def sinal_de_crise(mensagem: str | None) -> bool:
    """A lista SINAIS_CRISE do painel (vazia até a equipe preencher: duvidas.md)."""
    minusculas = (mensagem or "").lower()
    return any(s.lower() in minusculas for s in valores.valor("sinais_crise"))


# ---------------------------------------------------------------- painel

async def assumir(conversa_id: int, usuario: str) -> None:
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            conversa.com_coordenadora = True
            conversa.assumida_por = usuario
            conversa.coordenadora_desde = conversa.coordenadora_desde or agora()
            conversa.motivo_coordenadora = conversa.motivo_coordenadora or "assumida"
            await s.commit()


async def devolver(conversa_id: int, usuario: str) -> None:
    """A conversa volta para a Sofia: a próxima resposta dela começa por
    `conversa.sofia_de_volta`. Os chamados abertos dela fecham."""
    from app.nucleo.pendencias import fechar_pendencia, listar_pendencias

    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            if conversa.com_coordenadora:
                conversa.sofia_de_volta = True
            conversa.com_coordenadora = False
            conversa.assumida_por = None
            conversa.coordenadora_desde = None
            conversa.motivo_coordenadora = None
            await s.commit()
    for p in await listar_pendencias({"conversa_id": conversa_id, "tipo": "chamado_coordenadora"}):
        await fechar_pendencia(p.chave, "A conversa voltou para a Sofia.", usuario)
    log.info("conversa %s devolvida à Sofia", conversa_id)
