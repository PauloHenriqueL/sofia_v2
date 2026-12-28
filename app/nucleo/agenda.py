"""Agendador dentro do processo: agendamentos persistentes, lembrete geral, retomada combinada,
modelos que esperam o horário de envio, tarefas diárias dos fluxos e a checagem da OpenAI."""

import asyncio
import logging
from datetime import date, datetime, time, timedelta

from sqlalchemy import select

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.openai import api as openai
from app.adaptadores.whatsapp.api import BotaoModelo
from app.db import sessao
from app.nucleo import garantias, valores
from app.nucleo.conversas import fluxos, marcar_estado, sessao_de, trava
from app.nucleo.envio import enviar_fala, enviar_modelo_meta, enviar_texto_fixo
from app.nucleo.modelos import Agendamento, Conversa
from app.nucleo.tempo import (agora, dentro_do_horario, em_sp, janela_aberta, no_dia,
                              regra_das_23_horas)
from app.painel.api import notificar

log = logging.getLogger(__name__)

INTERVALO = 15
DIAS_DA_SEMANA = ["segunda", "terça", "quarta", "quinta", "sexta", "sábado", "domingo"]
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]
HORA_FORA_DO_HORARIO = time(18)


async def agendar(conversa: Conversa, quando: datetime, tipo: str, dados: dict) -> int:
    """Agenda uma tarefa da conversa. A tarefa volta ao fluxo em que a conversa está agora
    (`Fluxo.tarefa`), menos os tipos do núcleo (`lembrete_geral`, `retomada`)."""
    a = Agendamento(conversa_id=conversa.id, tipo=tipo, quando=quando, dados=dados or {},
                    fluxo=conversa.fluxo)
    s = sessao_de(conversa)
    s.add(a)
    await s.flush()
    return a.id


async def cancelar_agendamentos(conversa: Conversa, tipo: str | None = None) -> None:
    consulta = select(Agendamento).where(
        Agendamento.conversa_id == conversa.id, Agendamento.feito_em.is_(None),
        Agendamento.cancelado_em.is_(None))
    if tipo:
        consulta = consulta.where(Agendamento.tipo == tipo)
    for a in (await sessao_de(conversa).scalars(consulta)).all():
        a.cancelado_em = agora()


def hora_do_lembrete(conversa: Conversa) -> datetime:
    """A regra das 23 horas, contada da última mensagem da pessoa."""
    return regra_das_23_horas(conversa.ultima_mensagem_pessoa or agora())


def lembrete_pode_sair(conversa: Conversa) -> bool:
    """Quando o lembrete não sai: conversa na coordenadora, retomada combinada marcada, "não vou
    seguir", sem pergunta pendente (nem parada numa dúvida), lembrete já enviado ou janela
    fechada."""
    from app.nucleo import duvida

    return not (conversa.com_coordenadora or conversa.retomada_em or conversa.nao_vai_seguir
                or not (conversa.pergunta_pendente or duvida.parada(conversa))
                or conversa.lembrete_enviado
                or not janela_aberta(conversa.ultima_mensagem_pessoa))


async def agendar_lembrete_geral(conversa: Conversa) -> None:
    await cancelar_agendamentos(conversa, "lembrete_geral")
    await agendar(conversa, hora_do_lembrete(conversa), "lembrete_geral",
                  {"ultima": conversa.ultima_mensagem_pessoa.isoformat()})


async def repetir_pergunta(conversa: Conversa) -> None:
    """Manda de novo a pergunta em que a pessoa parou, com os botões dela."""
    pendente = conversa.pergunta_pendente or {}
    if pendente.get("texto_fixo"):
        await enviar_texto_fixo(conversa, pendente["texto_fixo"], pendente.get("marcadores"),
                                opcoes=pendente.get("opcoes"))
    elif pendente.get("fala"):
        await enviar_fala(conversa, pendente["fala"], botoes_de=pendente.get("botoes_de"))


def mandar_ao_responder(conversa: Conversa, nome: str, marcadores: dict) -> None:
    """O texto sai na próxima mensagem dela, no lugar da resposta (a janela estava fechada)."""
    conversa.pergunta_pendente = {"texto_fixo": nome, "marcadores": marcadores}
    conversa.estado.setdefault("nucleo", {})["ao_responder"] = True
    marcar_estado(conversa)


async def _lembrete_geral(conversa: Conversa, dados: dict) -> None:
    from app.nucleo import duvida

    if not lembrete_pode_sair(conversa) or \
            datetime.fromisoformat(dados["ultima"]) != conversa.ultima_mensagem_pessoa:
        return
    if duvida.parada(conversa):
        await duvida.lembrar(conversa)
        conversa.lembrete_enviado = True
        return
    pendente = conversa.pergunta_pendente  # o texto do lembrete, sem pergunta, a apagaria
    if conversa.nome:
        await enviar_texto_fixo(conversa, "lembrete.geral", {"nome": primeiro_nome(conversa)})
    else:
        await enviar_texto_fixo(conversa, "lembrete.geral_sem_nome")
    conversa.pergunta_pendente = pendente
    await repetir_pergunta(conversa)
    conversa.lembrete_enviado = True


def primeiro_nome(conversa: Conversa) -> str:
    return (conversa.nome or conversa.nome_perfil or "").split(" ")[0]


# ---------------------------------------------------------------- retomada combinada

def dia_da_retomada(opcao: str, data_escrita: date | None, base: datetime) -> datetime:
    """Amanhã; semana que vem (mesmo dia da semana); mês que vem (dia 10); ou o dia escrito.
    Fim de semana só quando a própria pessoa escreveu o dia. No horário em que ela respondeu;
    fora do horário de envio, às 18h."""
    base = em_sp(base)
    if opcao == "data" and data_escrita:
        dia = data_escrita
    elif opcao == "semana_que_vem":
        dia = base.date() + timedelta(days=7)
    elif opcao == "mes_que_vem":
        dia = (base.date().replace(day=1) + timedelta(days=32)).replace(day=10)
    else:
        dia = base.date() + timedelta(days=1)
    if opcao != "data":
        while dia.weekday() >= 5:
            dia += timedelta(days=1)
    momento = no_dia(dia, base.time().replace(second=0, microsecond=0))
    inicio, fim = valores.valor("horario_envio_inicio"), valores.valor("horario_envio_fim")
    return momento if dentro_do_horario(momento, inicio, fim) else no_dia(dia, HORA_FORA_DO_HORARIO)


def quando_por_extenso(momento: datetime, base: datetime) -> str:
    """O {{quando}} de `retomada.combinado`: "amanhã", "na terça, dia 15", "no dia 11 de
    janeiro"."""
    dia, hoje = em_sp(momento).date(), em_sp(base).date()
    if dia == hoje + timedelta(days=1):
        return "amanhã"
    if (dia - hoje).days < 7:
        semana = DIAS_DA_SEMANA[dia.weekday()]
        return f"{'no' if dia.weekday() >= 5 else 'na'} {semana}, dia {dia.day}"
    return f"no dia {dia.day} de {MESES[dia.month - 1]}"


async def programar_retomada(conversa: Conversa, opcao: str, data_escrita: date | None) -> None:
    quando = dia_da_retomada(opcao, data_escrita, conversa.ultima_mensagem_pessoa or agora())
    await cancelar_agendamentos(conversa, "retomada")
    conversa.retomada_em = quando
    await agendar(conversa, quando, "retomada", {})
    await enviar_texto_fixo(conversa, "retomada.combinado",
                            {"quando": quando_por_extenso(quando, agora())})


async def _retomada(conversa: Conversa, dados: dict) -> None:
    conversa.retomada_em = None
    if conversa.com_coordenadora:
        return
    conversa.estado.setdefault("nucleo", {})["retomada_chamada"] = True
    if janela_aberta(conversa.ultima_mensagem_pessoa):
        await enviar_texto_fixo(conversa, "retomada.chamada", {"nome": primeiro_nome(conversa)})
    else:
        # A33: fora da janela, a retomada vai pelo `inicio_contato_allos` ([Pode falar]).
        await enviar_modelo_meta(conversa.telefone, "inicio_contato_allos",
                                 [primeiro_nome(conversa)])


async def _duvida_sem_resposta(conversa: Conversa, dados: dict) -> None:
    from app.nucleo.coordenadora import avisar_da_duvida

    await avisar_da_duvida(conversa, dados["chave"], dados["resumo"])


# ---------------------------------------------------------------- o laço

NUCLEO = {"lembrete_geral": _lembrete_geral, "retomada": _retomada,
          "duvida_sem_resposta": _duvida_sem_resposta}


async def _rodar(a: Agendamento) -> None:
    if a.tipo == "modelo_meta":
        await enviar_modelo_meta(a.dados["telefone"], a.dados["modelo"], a.dados["variaveis"],
                                 a_qualquer_hora=True, botoes=[
                                     BotaoModelo(**b) for b in a.dados.get("botoes", [])])
        return
    if a.tipo.startswith("diaria:"):
        await fluxos()[a.fluxo].rodar_tarefa_diaria(a.tipo.removeprefix("diaria:"))
        return
    async with sessao() as s:
        conversa = await s.get(Conversa, a.conversa_id)
        async with trava(conversa.telefone):
            await s.refresh(conversa)
            if a.tipo in NUCLEO:
                await NUCLEO[a.tipo](conversa, a.dados)
            else:
                await fluxos()[a.fluxo].tarefa(conversa, a.tipo, a.dados)
            marcar_estado(conversa)
            await s.commit()


async def _vencidos() -> list[Agendamento]:
    async with sessao() as s:
        vencidos = (await s.scalars(select(Agendamento).where(
            Agendamento.quando <= agora(), Agendamento.feito_em.is_(None),
            Agendamento.cancelado_em.is_(None))
            .order_by(Agendamento.quando, Agendamento.id))).all()
        for a in vencidos:
            a.feito_em = agora()
        await s.commit()
    return list(vencidos)


async def _agendar_diarias() -> None:
    """Cada tarefa diária dos fluxos tem sempre um agendamento para a próxima vez."""
    async with sessao() as s:
        for nome_fluxo, f in fluxos().items():
            for nome, hora in f.tarefas_diarias():
                tipo = f"diaria:{nome}"
                existe = await s.scalar(select(Agendamento.id).where(
                    Agendamento.tipo == tipo, Agendamento.fluxo == nome_fluxo,
                    Agendamento.feito_em.is_(None), Agendamento.cancelado_em.is_(None)))
                if existe is None:
                    momento = no_dia(agora().date(), hora)
                    if momento <= agora():
                        momento += timedelta(days=1)
                    s.add(Agendamento(tipo=tipo, quando=momento, fluxo=nome_fluxo, dados={}))
        await s.commit()


async def laco() -> None:
    while True:
        try:
            await _agendar_diarias()
            for a in await _vencidos():
                try:
                    await _rodar(a)
                except Exception:
                    log.exception("agendamento %s (%s) falhou", a.id, a.tipo)
                    await notificar("Tarefa da Sofia falhou", f"O agendamento {a.id} ({a.tipo}) "
                                    "não rodou.", "/painel/pendencias")
        except Exception:
            log.exception("agendador")
        await asyncio.sleep(INTERVALO)


async def checar_openai() -> None:
    """Checagem da OpenAI de 30 em 30 minutos (fica): avisa a equipe quando ela não responde."""
    while True:
        if not await openai.checar():
            log.error("OpenAI não respondeu à checagem")
            await notificar("OpenAI fora do ar", "A Sofia não está conseguindo responder.",
                            "/painel")
        await asyncio.sleep(valores.valor("checagem_openai_minutos") * 60)


async def atualizar_equipe() -> None:
    """Os nomes da equipe que não chegam ao paciente (garantias), a cada hora."""
    from app.nucleo.coordenadora import contatos_da_equipe

    while True:
        try:
            nomes = set()
            for item in await contatos_da_equipe():
                pessoas = [item.terapeuta] + ([item.supervisor] if item.supervisor else [])
                nomes.update(p.nome for p in pessoas + item.coordenacao if " " in p.nome)
                nomes.update(p.nome.split(" ")[0] for p in item.coordenacao)
            garantias.definir_equipe(nomes)
        except hamilton.ErroHamilton as erro:
            log.warning("nomes da equipe não atualizados (%s)", erro.status)
        await asyncio.sleep(3600)
