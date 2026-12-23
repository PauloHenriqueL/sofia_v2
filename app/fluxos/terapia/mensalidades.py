"""Mensalidades (terapia, seção 6): o Pix do mês no dia do vencimento, a mensalidade em aberto
em V + 7 para os três, e a tarefa diária do Pix Automático no Hamilton."""

import logging
from datetime import timedelta

from app.adaptadores.hamilton import api as hamilton
from app.adaptadores.whatsapp.api import BotaoModelo
from app.fluxos.terapia import avisos, equipe, estado, horario
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)


async def pix_do_mes() -> None:
    """De manhã, no dia do vencimento, para quem paga o Pix mês a mês. Só com o modelo aprovado."""
    hoje = nucleo.agora().date()
    await estado.uma_a_uma("pix_do_mes", [
        c for c in await hamilton.cobrancas_em_aberto()
        if c.forma == "pix_mes" and c.vencimento == hoje and c.link and "/i/" in c.link],
        _mandar_pix)


async def _mandar_pix(c: hamilton.CobrancaEmAberto) -> None:
    async with estado.conversa_por_id(int(c.conversa)) as conversa:
        await nucleo.enviar_modelo_meta(
            conversa.telefone, "pix_do_mes",
            [estado.primeiro_nome(conversa), estado.MESES[c.vencimento.month - 1]],
            botoes=[BotaoModelo(0, "url", c.link.split("/i/", 1)[1])])


async def em_aberto() -> None:
    """V + 7 sem pagamento: terapeuta, supervisor e coordenação, ao mesmo tempo, uma vez."""
    limite = nucleo.agora().date() - timedelta(days=nucleo.valor("mensalidade_em_aberto_dias"))
    await estado.uma_a_uma("mensalidades_em_aberto", [
        c for c in await hamilton.cobrancas_em_aberto()
        if c.vencimento <= limite and c.terapeuta_id is not None], _avisar_em_aberto)


async def _avisar_em_aberto(c: hamilton.CobrancaEmAberto) -> None:
    chave = f"mensalidade_em_aberto:{c.cobranca}"
    if await equipe.aviso_por_chave(chave):
        return
    async with estado.conversa_por_id(int(c.conversa)) as conversa:
        contatos = await horario.contatos_do_terapeuta(conversa, c.terapeuta_id)
        if contatos is None:
            return
        primeiro = c.paciente.split(" ")[0]
        destinos = [("terapeuta", contatos.terapeuta), ("supervisor", contatos.supervisor)] + \
            [("coordenacao", p) for p in contatos.coordenacao]
        for papel, contato in destinos:
            if not contato or not contato.whatsapp:
                continue
            terapeuta = "você" if papel == "terapeuta" else contatos.terapeuta.nome.split(" ")[0]
            await nucleo.enviar_modelo_meta(
                contato.whatsapp, "mensalidade_em_aberto",
                [contato.nome.split(" ")[0], c.paciente, c.vencimento.strftime("%d/%m"),
                 primeiro, terapeuta])
            await avisos.guardar(tipo="mensalidade_em_aberto",
                                 telefone=avisos.digitos(contato.whatsapp), papel=papel,
                                 conversa_id=conversa.id, chave=chave,
                                 dados={"paciente": c.paciente_id, "terapeuta": c.terapeuta_id,
                                        "paciente_nome": primeiro})
        await nucleo.abrir_pendencia(conversa, chave, "terapeuta", None,
                                     {"tipo": "mensalidade_em_aberto",
                                      "terapeuta": c.terapeuta_id, "paciente": c.paciente_id,
                                      "descricao": "mensalidade em aberto há uma semana"})


async def pix_automatico() -> None:
    log.info("Pix Automático: %d cobranças criadas", await hamilton.tarefa_pix_automatico())
