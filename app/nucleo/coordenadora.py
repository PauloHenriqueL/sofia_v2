"""Chamada da coordenadora, crise e a conversa assumida ou devolvida (contratos.md, seção 3)."""

import asyncio
import logging
import time
from dataclasses import dataclass
from datetime import datetime, timedelta

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.whatsapp.api import COORDENADORA_NO_SIMULADOR, limpar_variavel, simulado
from app.db import sessao
from app.nucleo import duvida, valores
from app.nucleo.agenda import cancelar_agendamentos
from app.nucleo.conversas import (buscar_conversa, entrar_no_fluxo, fluxos, marcar_estado,
                                  sessao_de, trava)
from app.nucleo.envio import JanelaFechada, enviar_modelo_meta, enviar_texto_fixo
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
            "paciente_novo_sem_resposta", "duvida"}
A_QUALQUER_HORA = {"crise", "risco"}
TAMANHO_DO_TRECHO = 200
CONTATOS_VALEM = 3600

_contatos: tuple[float, list] = (0.0, [])
_em_andamento: set[asyncio.Task] = set()

usar_textos(*(f"motivo.{m}" for m in ("crise", "pedido_humano", "nao_e_paciente", "outro", "duvida",
                                      "duvida_sem_resposta",
                                      "pagamento_nao_aparece", "audio.sem_transcricao",
                                      "anexo.recebido", "falha.ia")),
            "coordenadora.chamado_modelo")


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
                              marcadores: dict | None = None,
                              destinatario: str | None = None) -> str:
    """Abre o chamado: a frase do motivo vai à coordenação (direto, com a janela aberta; senão
    pelo `alerta_thaina`, das 9h às 21h, menos crise e risco), ao painel (notificação) e à
    pendência. Os motivos que passam a conversa param a Sofia até a devolução. Em `marcadores`:
    os marcadores da frase (`quem`, o nome completo com o terapeuta entre parênteses; `trecho`,
    `idade`, `data e hora`, `terapeuta` como nome) e `paciente_id` e `terapeuta_id` (ids do
    Hamilton, para a pendência). `destinatario`: o telefone de quem recebe no lugar da
    coordenação. O chamado de uma conversa do simulador nunca vai a um número de verdade. O aviso
    sai numa tarefa à parte, que espera a trava da conversa de quem recebe sem segurar a desta; a
    notificação do painel é imediata. Devolve a chave da pendência."""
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
    chave = f"chamado:{conversa.id}:{motivo}:{agora():%Y%m%d%H%M%S}"
    await abrir_pendencia(conversa, chave, "coordenacao", agora(), {
                              "tipo": "chamado_coordenadora", "descricao": f"{quem} {frase}",
                              "motivo": motivo, "passa": passa,
                              "paciente": dados.get("paciente_id"),
                              "terapeuta": dados.get("terapeuta_id")})
    await _chamar(conversa, motivo, quem, frase, destinatario)
    return chave


async def _chamar(conversa: Conversa, motivo: str, quem: str, frase: str,
                  destinatario: str | None) -> None:
    """A notificação do painel e o aviso no WhatsApp, sem pendência."""
    await notificar(f"Chamado: {motivo}", f"{quem} {frase}", f"/painel/conversas/{conversa.id}")
    if simulado(conversa.telefone) and not simulado(destinatario or ""):
        destinatario = COORDENADORA_NO_SIMULADOR
    tarefa = asyncio.create_task(
        _avisar_coordenacao(destinatario, quem, frase, motivo in A_QUALQUER_HORA))
    _em_andamento.add(tarefa)
    tarefa.add_done_callback(_em_andamento.discard)


async def avisar_da_duvida(conversa: Conversa, chave: str, resumo: str) -> None:
    """O segundo aviso da dúvida que continua sem resposta: a pendência é a mesma. Não sai com a
    conversa já na coordenadora."""
    from app.nucleo.pendencias import listar_pendencias

    if not conversa.com_coordenadora and any(p.chave == chave for p in await listar_pendencias({"conversa_id": conversa.id})):
        frase = texto("motivo.duvida_sem_resposta").montar({"resumo": resumo})[0][0]
        await _chamar(conversa, "duvida_sem_resposta", quem_e(conversa), frase, None)


async def _enviar_chamado_direto(conversa: Conversa, quem: str, frase: str) -> bool:
    if not janela_aberta(conversa.ultima_mensagem_pessoa):
        return False
    await enviar_texto_fixo(conversa, "coordenadora.chamado_janela_aberta",
                            {"quem": quem, "motivo": frase})
    await sessao_de(conversa).commit()
    return True


def com_o_55(telefone: str) -> str:
    """O número escrito no painel como se fala ("31 7400-2976") ou já com o 55."""
    numero = digitos(telefone)
    return numero if len(numero) > 11 else f"55{numero}"


async def _telefones_da_coordenacao() -> list[str]:
    try:
        telefones = [digitos(c.whatsapp) for c in await coordenacao()]
    except hamilton.ErroHamilton as erro:
        log.warning("chamado: contatos do Hamilton indisponíveis (%s)", erro.status)
        telefones = []
    if not telefones:
        log.warning("chamado sem destinatário: nenhuma pessoa na coordenação do Hamilton")
    return telefones


async def _avisar_coordenacao(destinatario: str | None, quem: str, frase: str,
                              a_qualquer_hora: bool) -> None:
    telefones = [com_o_55(destinatario)] if destinatario else await _telefones_da_coordenacao()
    for telefone in telefones:
        try:
            await _avisar(telefone, quem, frase, a_qualquer_hora)
        except Exception:
            log.exception("chamado: o aviso a uma pessoa da coordenação não saiu")


async def _avisar(telefone: str, quem: str, frase: str, a_qualquer_hora: bool) -> None:
    async with trava(telefone), sessao() as s:
        conversa = await buscar_conversa(s, telefone)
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


def _soltar(conversa: Conversa) -> None:
    if conversa.com_coordenadora:
        conversa.sofia_de_volta = True
    if conversa.motivo_coordenadora == "crise":
        # Separa o risco já tratado do novo (`_recentes`). Com folga: o que chegou há menos de um
        # minuto pode ainda estar sem resposta, e a coordenadora pode não ter visto.
        conversa.estado.setdefault("nucleo", {})["crise_devolvida_em"] = (
            agora() - timedelta(minutes=1)).isoformat()
        marcar_estado(conversa)
    duvida.encerrar(conversa)
    conversa.com_coordenadora = False
    conversa.assumida_por = None
    conversa.coordenadora_desde = None
    conversa.motivo_coordenadora = None


async def _fechar_chamados(conversa_id: int, usuario: str, ate: datetime | None = None) -> None:
    """Os chamados abertos da conversa (os abertos até `ate`, quando dado) fecham."""
    from app.nucleo.pendencias import fechar_pendencia, listar_pendencias

    for p in await listar_pendencias({"conversa_id": conversa_id, "tipo": "chamado_coordenadora"}):
        if ate is None or p.aberta_em <= ate:
            await fechar_pendencia(p.chave, "A conversa voltou para a Sofia.", usuario)


async def devolver(conversa_id: int, usuario: str) -> None:
    """A conversa volta para a Sofia: a próxima resposta dela começa por
    `conversa.sofia_de_volta`. Os chamados abertos dela fecham."""
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            _soltar(conversa)
            await s.commit()
    await _fechar_chamados(conversa_id, usuario)
    log.info("conversa %s devolvida à Sofia", conversa_id)


IDENTIFICACAO = "identificacao"


@dataclass(frozen=True)
class Destino:
    chave: str               # "identificacao" ou "<fluxo>:<etapa>"
    fluxo: str | None
    etapa: str | None
    impedimento: str | None  # o que falta, para a coordenadora ler; None = pode
    atual: bool              # é onde a conversa está agora


def _opcoes(conversa: Conversa) -> list[tuple[Destino, bool]]:
    """Os destinos, cada um com "a entrada manda mensagem na hora"."""
    if conversa.modo != "venda":
        return []
    preso = next((m for f in fluxos().values() if (m := f.prende(conversa))), None)
    opcoes = [(Destino(IDENTIFICACAO, None, None, preso,
                       not conversa.fluxo and not conversa.etapa), False)]
    for nome, f in fluxos().items():
        for e in f.etapas(conversa):
            opcoes.append((Destino(f"{nome}:{e.nome}", nome, e.nome, e.impedimento,
                                   conversa.fluxo == nome and conversa.etapa == e.nome), e.fala))
    return opcoes


def destinos(conversa: Conversa) -> list[Destino]:
    """As etapas em que a coordenadora pode pôr a conversa, na ordem do roteiro: a identificação e
    as que cada fluxo diz. Só na venda."""
    return [d for d, _ in _opcoes(conversa)]


async def colocar_na_etapa(conversa_id: int, usuario: str, chave: str) -> None:
    """A conversa volta para a Sofia na etapa escolhida, e a Sofia retoma pela abertura dela (a
    mesma entrada de quando chega à etapa sozinha). Solta a pergunta pendente da etapa antiga; o
    que a pessoa já disse e fez fica, menos na identificação, que recomeça do zero (o estado dos
    fluxos fica). Na identificação nada sai agora: a Sofia retoma na próxima
    mensagem da pessoa. `JanelaFechada` antes de mudar qualquer coisa, se a entrada fala e a janela
    fechou; `ValueError` se o destino não existe ou está impedido. Um chamado que a própria entrada
    abre fica aberto, e a conversa volta à coordenadora."""
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            await s.refresh(conversa)
            momento = agora()
            destino, fala = next(((d, f) for d, f in _opcoes(conversa) if d.chave == chave),
                                 (None, False))
            if destino is None:
                raise ValueError("Essa etapa não existe para esta conversa.")
            if destino.impedimento:
                raise ValueError(destino.impedimento)
            if fala and not janela_aberta(conversa.ultima_mensagem_pessoa):
                raise JanelaFechada(f"conversa {conversa.id}")
            _soltar(conversa)
            conversa.pergunta_pendente = None
            conversa.lembrete_enviado = False
            nucleo = conversa.estado.setdefault("nucleo", {})
            nucleo.pop("retomada_chamada", None)
            await cancelar_agendamentos(conversa, "lembrete_geral")
            for f in fluxos().values():
                await f.largar_etapa(conversa)
            if fala and conversa.sofia_de_volta:
                await enviar_texto_fixo(conversa, "conversa.sofia_de_volta")
                conversa.sofia_de_volta = False
            if destino.fluxo is None:
                nucleo.pop("procura", None)
                nucleo.pop("identificacao", None)
                await entrar_no_fluxo(conversa, None, "coordenadora")
            else:
                entrando = conversa.fluxo != destino.fluxo
                if entrando:
                    await entrar_no_fluxo(conversa, destino.fluxo, "coordenadora")
                await fluxos()[destino.fluxo].ir_para(conversa, destino.etapa, entrando)
            marcar_estado(conversa)
            await s.commit()
    await _fechar_chamados(conversa_id, usuario, momento)
    log.info("conversa %s posta em %s por %s", conversa_id, chave, usuario)
