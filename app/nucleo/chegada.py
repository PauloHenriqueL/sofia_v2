"""Chegada (núcleo 2.1 e 2.2): grava, junta mensagens seguidas, marca como lida, passa pelos
portões, reconhece pelo Hamilton, decide o modo e entrega ao fluxo ou ao modelo."""

import asyncio
import logging
import re
from dataclasses import dataclass
from datetime import datetime, timedelta

from sqlalchemy import func, select

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.openai import api as openai
from app.adaptadores.whatsapp import api as whatsapp
from app.config import config
from app.db import sessao
from app.nucleo import duvida, montagem, valores
from app.nucleo.agenda import (agendar_lembrete_geral, cancelar_agendamentos, programar_retomada,
                               repetir_pergunta)
from app.nucleo.conversas import (fluxo_da, marcar_estado, numero_de_envio, obter_ou_criar,
                                  sessao_de, trava)
from app.nucleo.coordenadora import (acionar_crise, chamar_coordenadora, com_o_55,
                                     contatos_da_equipe, sinal_de_crise)
from app.nucleo.envio import enviar_texto_fixo
from app.nucleo.modelos import Conversa, Mensagem
from app.nucleo.tempo import agora
from app.nucleo.textos import usar_textos
from app.painel.api import notificar
from app.registros import telefone as final_do_telefone

log = logging.getLogger(__name__)

# Trava contra robô: mais do que isto em dois minutos, a Sofia para de responder.
LIMITE_DO_ROBO = 12
JANELA_DO_ROBO = timedelta(minutes=2)
STATUS_EM_ATENDIMENTO = {"ATIVO", "AGUARDANDO_INICIO"}
OUTRO_ASSUNTO = "Outro assunto"
PODE_FALAR = "Pode falar"
BOTOES_DA_RETOMADA = {"Vamos retomar", PODE_FALAR}
DIAS_DA_RETOMADA = {"Amanhã": "amanha", "Semana que vem": "semana_que_vem",
                    "Mês que vem": "mes_que_vem"}
usar_textos("falha.ia", "falha.ia_equipe", "reconhecimento.retomada",
            "reconhecimento.retomada_sem_nome", "conversa.na_coordenadora",
            "conversa.na_coordenadora_neuro")
_CPF = re.compile(r"\b\d{3}\.?\d{3}\.?\d{3}-?\d{2}\b")


@dataclass
class MensagemRecebida:
    telefone: str            # só dígitos, com 55
    wamid: str
    quando: datetime
    tipo: str                # texto | botao | lista | audio | imagem | documento | reacao | outro
    texto: str | None        # o texto, ou o título do botão/lista tocado
    botao_id: str | None
    midia_id: str | None
    mime: str | None
    nome_perfil: str | None
    resposta_a: str | None = None  # o wamid da mensagem em que a pessoa tocou, ou que citou


_fila: dict[str, list[MensagemRecebida]] = {}
_esperando: dict[str, asyncio.Task] = {}
_vistos: dict[str, None] = {}
VISTOS_GUARDADOS = 5000


def mascarar_cpf(texto: str | None) -> str | None:
    """A18: o CPF não fica no histórico (vai ao Hamilton pela ferramenta antes de mascarar)."""
    return _CPF.sub("***.***.***-**", texto) if texto else texto


async def receber(msg: MensagemRecebida) -> None:
    """Grava a mensagem (repetida da Meta é descartada) e espera a pessoa parar de escrever."""
    if msg.wamid in _vistos:
        return
    _vistos[msg.wamid] = None
    if len(_vistos) > VISTOS_GUARDADOS:
        del _vistos[next(iter(_vistos))]
    async with trava(msg.telefone), sessao() as s:
        if await s.scalar(select(Mensagem.id).where(Mensagem.wamid == msg.wamid)):
            return
        conversa = await obter_ou_criar(s, msg.telefone)
        s.add(Mensagem(conversa_id=conversa.id, direcao="entrada", autor="pessoa", tipo=msg.tipo,
                       texto=msg.texto, wamid=msg.wamid,
                       dados={"botao_id": msg.botao_id, "midia_id": msg.midia_id,
                              "mime": msg.mime, "resposta_a": msg.resposta_a}
                       if msg.midia_id or msg.botao_id else None))
        conversa.ultima_mensagem_pessoa = msg.quando
        conversa.ultima_mensagem = msg.quando
        conversa.nome_perfil = msg.nome_perfil or conversa.nome_perfil
        if msg.telefone != numero_de_envio(conversa):
            conversa.estado.setdefault("nucleo", {})["escreve_de"] = msg.telefone
            marcar_estado(conversa)
        await s.commit()
    if msg.tipo == "reacao":
        return
    if config.simular_digitacao and not whatsapp.simulado(msg.telefone):
        try:
            await whatsapp.marcar_lida(msg.wamid, digitando=True)
        except whatsapp.ErroWhatsApp:
            log.info("não deu para marcar como lida")
    _fila.setdefault(msg.telefone, []).append(msg)
    if tarefa := _esperando.get(msg.telefone):
        tarefa.cancel()
    _esperando[msg.telefone] = asyncio.create_task(_depois_da_pausa(msg.telefone))


def esquecer(telefone: str) -> None:
    """Descarta o que ainda espera a pausa para ser respondido (a conversa foi apagada)."""
    _fila.pop(telefone, None)
    if tarefa := _esperando.pop(telefone, None):
        tarefa.cancel()


async def _depois_da_pausa(telefone: str) -> None:
    await asyncio.sleep(config.debounce_segundos)
    _esperando.pop(telefone, None)
    mensagens = _fila.pop(telefone, [])
    if mensagens:
        await processar(telefone, mensagens)


async def processar(telefone: str, mensagens: list[MensagemRecebida]) -> None:
    async with trava(telefone), sessao() as s:
        conversa = await obter_ou_criar(s, telefone)
        conversa_id = conversa.id  # depois de um erro do banco, ler a conversa exige o rollback
        try:
            antes = await montagem.saidas(conversa)
            await _tratar(conversa, mensagens)
            if conversa.com_coordenadora and await montagem.saidas(conversa) == antes:
                await _avisar_na_coordenadora(conversa)
        except Exception:
            log.exception("conversa %s (%s): falha ao responder", conversa_id,
                          final_do_telefone(telefone))
            await s.rollback()
            await s.refresh(conversa)
            await _falha(conversa)
        await _mascarar_cpfs(conversa, mensagens)
        marcar_estado(conversa)
        await s.commit()


async def _mascarar_cpfs(conversa: Conversa, mensagens: list[MensagemRecebida]) -> None:
    """A18: o CPF só é lido pelo modelo na vez dele (vai ao Hamilton pela ferramenta) e sai do
    histórico logo depois."""
    wamids = [m.wamid for m in mensagens if m.texto and _CPF.search(m.texto)]
    if wamids:
        for gravada in (await sessao_de(conversa).scalars(
                select(Mensagem).where(Mensagem.wamid.in_(wamids)))).all():
            gravada.texto = mascarar_cpf(gravada.texto)


async def _falha(conversa: Conversa) -> None:
    """A pessoa nunca fica sem resposta: `falha.ia` e o chamado da coordenadora."""
    try:
        await enviar_texto_fixo(conversa, "falha.ia_equipe" if conversa.modo == "equipe"
                                else "falha.ia")
        await chamar_coordenadora(conversa, "falha.ia")
    except Exception:
        log.exception("conversa %s: nem a falha saiu", conversa.id)
        await notificar("Sofia sem resposta", "Uma conversa ficou sem resposta.",
                        f"/painel/conversas/{conversa.id}")


async def _tratar(conversa: Conversa, mensagens: list[MensagemRecebida]) -> None:
    nucleo = conversa.estado.setdefault("nucleo", {})
    simulada = whatsapp.simulado(conversa.telefone)  # quem testa escreve depressa: sem a trava
    if nucleo.get("robo") and not simulada:
        return
    if not simulada and await _parece_robo(conversa):
        nucleo["robo"] = True
        log.warning("conversa %s: travada como robô", conversa.id)
        await notificar("Conversa travada", "Mensagens demais em pouco tempo: a Sofia parou de "
                        "responder.", f"/painel/conversas/{conversa.id}")
        return
    await _reconhecer_equipe(conversa)
    if conversa.com_coordenadora:
        textos = [m.texto for m in mensagens if m.texto]
        if conversa.motivo_coordenadora != "crise" and any(sinal_de_crise(t) for t in textos):
            await acionar_crise(conversa, " ".join(textos))
        else:
            await duvida.entregar(conversa)
            await _com_a_coordenadora(conversa)
        return
    nota = montagem.DUVIDA_CONTINUAR if duvida.seguir(conversa) else None
    for m in mensagens:
        if m.tipo == "audio" and not await _transcrever(conversa, m):
            await enviar_texto_fixo(conversa, "audio.sem_transcricao")
            await chamar_coordenadora(conversa, "audio.sem_transcricao")
            return
    textos = [m.texto for m in mensagens if m.texto]
    if any(sinal_de_crise(t) for t in textos):
        await acionar_crise(conversa, " ".join(textos))
        return
    imagem = None
    for m in mensagens:
        if m.tipo in ("imagem", "documento"):
            seguir, imagem = await _anexo(conversa, m)
            if not seguir:
                return
        if m.tipo == "outro":
            await enviar_texto_fixo(conversa, "mensagem.sem_texto")
            return
    if conversa.sofia_de_volta:
        await enviar_texto_fixo(conversa, "conversa.sofia_de_volta")
        conversa.sofia_de_volta = False
    if nucleo.pop("ao_responder", None):
        await repetir_pergunta(conversa)
        return
    if await duvida.entregar(conversa):
        nota = montagem.DUVIDA_RESPONDIDA
    if not conversa.fluxo and not conversa.reconhecida_em and await _reconhecer(conversa):
        return
    toque = next((m for m in reversed(mensagens) if m.tipo in ("botao", "lista")), None)
    if toque and await _tocou(conversa, toque.botao_id or toque.texto or ""):
        return
    # [Continuar o cadastro], ou o [Pode falar] que abre a resposta guardada, sem nada escrito junto
    retomando = bool(nota) and all(
        m.tipo in ("botao", "lista") and (m.botao_id or m.texto) in (duvida.CONTINUAR, PODE_FALAR)
        for m in mensagens)
    if nucleo.pop("saudacao", None):
        await enviar_texto_fixo(conversa, *_saudacao(conversa))
    await montagem.responder(conversa, imagem, nota, retomando)
    if not conversa.fluxo and conversa.pergunta_pendente:
        await agendar_lembrete_geral(conversa)


async def retomar_da_duvida(conversa_id: int) -> None:
    """A coordenadora respondeu a dúvida, e a conversa estava parada nela: a Sofia retoma. Se a
    pessoa escreveu antes, a resposta a ela já é a retomada."""
    async with sessao() as s:
        conversa = await s.get(Conversa, conversa_id)
        async with trava(conversa.telefone):
            await s.refresh(conversa)
            if not duvida.parada(conversa) or conversa.com_coordenadora:
                duvida.encerrar(conversa)
                await s.commit()
                return
            try:
                duvida.encerrar(conversa)
                if conversa.fluxo:  # as etapas têm o lembrete delas
                    await cancelar_agendamentos(conversa, "lembrete_geral")
                await montagem.responder(conversa, nota=montagem.DUVIDA_RESPONDIDA, retomando=True)
            except Exception:
                log.exception("conversa %s: falha ao retomar da dúvida", conversa_id)
                await s.rollback()
                await s.refresh(conversa)
                await _falha(conversa)
            marcar_estado(conversa)
            await s.commit()


async def _parece_robo(conversa: Conversa) -> bool:
    recentes = await sessao_de(conversa).scalar(select(func.count(Mensagem.id)).where(
        Mensagem.conversa_id == conversa.id, Mensagem.direcao == "entrada",
        Mensagem.criada_em >= agora() - JANELA_DO_ROBO))
    return recentes > LIMITE_DO_ROBO


async def _avisar_na_coordenadora(conversa: Conversa) -> None:
    """`conversa.na_coordenadora` (ou a versão da neuro), uma vez só, antes de ela escrever: na
    mesma vez do chamado, se a pessoa não recebeu nada (D-009), ou na próxima mensagem dela."""
    if not conversa.aviso_coordenadora_enviado and not conversa.assumida_por \
            and conversa.modo != "equipe":
        await enviar_texto_fixo(conversa, "conversa.na_coordenadora_neuro"
                                if conversa.motivo_coordenadora in ("neuro_reuniao", "neuro_voltou")
                                else "conversa.na_coordenadora")
        conversa.aviso_coordenadora_enviado = True


async def _com_a_coordenadora(conversa: Conversa) -> None:
    await _avisar_na_coordenadora(conversa)
    await notificar("Mensagem nova", f"{conversa.nome or 'Uma pessoa'} escreveu numa conversa que "
                    "está com a coordenação.", f"/painel/conversas/{conversa.id}")


async def _transcrever(conversa: Conversa, m: MensagemRecebida) -> bool:
    if not config.transcrever_audio or not m.midia_id:
        return False
    try:
        audio, mime = await whatsapp.baixar_midia(m.midia_id)
        texto = await openai.transcrever(audio, mime)
    except (whatsapp.ErroWhatsApp, openai.FalhaIA):
        log.warning("conversa %s: áudio não transcrito", conversa.id)
        return False
    if not texto:
        return False
    m.texto = texto
    gravada = await sessao_de(conversa).scalar(select(Mensagem).where(Mensagem.wamid == m.wamid))
    gravada.texto = texto
    return True


async def _anexo(conversa: Conversa, m: MensagemRecebida) -> tuple[bool, tuple | None]:
    """Com cobrança aberta, o fluxo trata o arquivo como possível comprovante: `executar(conversa,
    "anexo", {"midia_id", "mime"})` devolve {"tratado": True}, com "respondido": True se ele
    mesmo já respondeu, ou "imagem": True para o modelo ver a imagem nesta vez. Sem isso,
    `anexo.recebido` e o chamado. Devolve (seguir para o modelo, imagem)."""
    f = fluxo_da(conversa)
    if f is not None:
        resultado = await f.executar(conversa, "anexo", {"midia_id": m.midia_id, "mime": m.mime})
        if resultado.get("tratado"):
            if resultado.get("respondido"):
                return False, None
            if resultado.get("imagem") and m.midia_id:
                return True, await whatsapp.baixar_midia(m.midia_id)
            return True, None
    await enviar_texto_fixo(conversa, "anexo.recebido")
    await chamar_coordenadora(conversa, "anexo.recebido")
    return False, None


async def _reconhecer_equipe(conversa: Conversa) -> None:
    """Terapeuta, supervisor ou coordenação pelo telefone: modo equipe (fluxo de terapia)."""
    if conversa.modo == "equipe":
        return
    if conversa.telefone in whatsapp.EQUIPE_NO_SIMULADOR \
            or any(whatsapp.mesmo_numero(conversa.telefone, n) for n in await _numeros_da_equipe()):
        conversa.modo = "equipe"
        conversa.fluxo = "terapia"


async def _numeros_da_equipe() -> list[str]:
    """Os contatos do Hamilton e a coordenadora da neuro, que pode não estar nele."""
    neuro = com_o_55(valores.valor("contato_coordenadora_neuro"))
    try:
        contatos = await contatos_da_equipe()
    except hamilton.ErroHamilton as erro:
        log.warning("contatos da equipe indisponíveis (%s)", erro.status)
        return [neuro]
    return [neuro, *(p.whatsapp for item in contatos for p in
                     [item.terapeuta, item.supervisor, *item.coordenacao] if p and p.whatsapp)]


async def _reconhecer(conversa: Conversa) -> bool:
    """Fichas pelo telefone. Uma: retoma pelo nome (na frente da resposta do modelo). Mais de uma:
    a pergunta sobre o atendimento. Devolve True quando a vez acabou."""
    conversa.reconhecida_em = agora()
    try:
        fichas = await hamilton.buscar_pacientes(conversa.telefone)
    except hamilton.ErroHamilton as erro:
        log.warning("reconhecimento indisponível (%s)", erro.status)
        return False
    conversa.fichas = [{"paciente_id": f.paciente_id, "nome": f.nome,
                        "status": f.status_atendimento} for f in fichas]
    if len(fichas) == 1:
        _usar_ficha(conversa, conversa.fichas[0])
        conversa.estado["nucleo"]["saudacao"] = True
        return False
    if len(fichas) > 1:
        conversa.etapa = "qual_atendimento"
        await enviar_texto_fixo(conversa, "reconhecimento.qual_atendimento", opcoes=[
            f["nome"].split(" ")[0] for f in conversa.fichas] + [OUTRO_ASSUNTO])
        return True
    return False


def _usar_ficha(conversa: Conversa, ficha: dict) -> None:
    conversa.estado["nucleo"]["ficha"] = ficha
    if ficha["status"] in STATUS_EM_ATENDIMENTO:
        conversa.modo = "paciente"
        conversa.fluxo = "terapia"


def _saudacao(conversa: Conversa) -> tuple:
    """`reconhecimento.retomada` pelo nome de quem tem o número na ficha; sem ele, "Oi!"."""
    ficha = conversa.estado["nucleo"].get("ficha") or {}
    nome = (ficha.get("nome") or "").split(" ")[0]
    if nome:
        return "reconhecimento.retomada", {"nome": nome}
    return ("reconhecimento.retomada_sem_nome",)


async def escolher_ficha(conversa: Conversa, botao: str) -> bool:
    """Toque (ou resposta escrita, `como_botao`) na pergunta sobre o atendimento."""
    if conversa.etapa != "qual_atendimento":
        return False
    conversa.etapa = None
    if botao != OUTRO_ASSUNTO:
        ficha = next((f for f in conversa.fichas
                      if f["nome"].split(" ")[0].lower() == botao.strip().lower()), None)
        if ficha is None:
            conversa.etapa = "qual_atendimento"
            return False
        _usar_ficha(conversa, ficha)
    marcar_estado(conversa)
    return True


async def _tocou(conversa: Conversa, botao: str) -> bool:
    """Toque em botão: os do núcleo (atendimento, retomada) e os do fluxo. True se tratou sem o
    modelo."""
    nucleo = conversa.estado["nucleo"]
    if botao == duvida.CONTINUAR:
        return False
    if botao == duvida.ESPERAR:
        return await duvida.esperar(conversa)
    if conversa.etapa == "qual_atendimento" and await escolher_ficha(conversa, botao):
        return False
    if nucleo.pop("retomada_chamada", None) and botao in BOTOES_DA_RETOMADA | {"Agora não"}:
        if botao == "Agora não":
            await enviar_texto_fixo(conversa, "retomada.agora_nao")
            return True
        f = fluxo_da(conversa)
        if f is None or not await f.ao_tocar(conversa, "Vamos retomar"):
            await repetir_pergunta(conversa)
        return True
    f = fluxo_da(conversa)
    if f is not None and await f.ao_tocar(conversa, botao):
        return True
    if botao == "Me chama depois":
        await enviar_texto_fixo(conversa, "retomada.quando")
        return True
    if botao in DIAS_DA_RETOMADA:
        await programar_retomada(conversa, DIAS_DA_RETOMADA[botao], None)
        return True
    return False
