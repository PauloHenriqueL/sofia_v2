"""Modo paciente (terapia, seção 4): segunda via, troca da forma de pagar, valor e vencimento, e a
troca de terapeuta, que volta à escolha do horário."""

from app.adaptadores.hamilton import api as hamilton
from app.fluxos.terapia import estado, horario, pagamento, resultados
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo


def paciente_id(conversa) -> int | None:
    return estado.de(conversa).get("paciente_id") or \
        ((conversa.estado.get("nucleo") or {}).get("ficha") or {}).get("paciente_id")


async def segunda_via(conversa) -> dict:
    pid = paciente_id(conversa)
    if pid is None:
        return {"erro": "não achei a ficha da pessoa no Hamilton"}
    try:
        m = await hamilton.mensalidade_do_paciente(pid)
    except hamilton.NaoEncontrado:
        return {"erro": "a pessoa não tem mensalidade em vigor"}
    if m.cobranca is None or m.cobranca.pago or not m.cobranca.link:
        return {"erro": "não há mensalidade em aberto"}
    await enviar_texto_fixo(conversa, "paciente.segunda_via",
                            {"mês": estado.MESES[m.cobranca.vencimento.month - 1],
                             "link": m.cobranca.link})
    return {"enviado": True}


async def valor(conversa) -> dict:
    pid = paciente_id(conversa)
    if pid is None:
        return {"erro": "não achei a ficha da pessoa no Hamilton"}
    m = await hamilton.mensalidade_do_paciente(pid)
    t = estado.de(conversa)
    await enviar_texto_fixo(conversa, "paciente.valor" if estado.para_si(t)
                            else "paciente.valor_outra_pessoa",
                            {"valor": int(m.valor), "dia": m.dia_vencimento})
    return {"enviado": True}


async def perguntar_forma(conversa) -> dict:
    t = estado.de(conversa)
    t["passo"] = "paciente.forma"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "pagamento.forma")
    return {"enviado": True}


async def trocar_forma(conversa, botao: str) -> None:
    """Depois da pergunta da forma: o Hamilton troca e devolve o link da forma nova."""
    t = estado.de(conversa)
    forma = pagamento.FORMAS[botao]
    entrega = await hamilton.trocar_forma(paciente_id(conversa), forma)
    t["passo"] = None
    estado.salvar(conversa)
    await pagamento.entregar(conversa, entrega)


async def iniciar_troca(conversa, o_que_quer: str | None) -> dict:
    """Volta à escolha do horário; a coordenadora avisa o terapeuta anterior. No Hamilton, a troca
    é pedida agora, e o vínculo novo nasce na marcação. A conversa de teste só tem a terapeuta de
    teste, e o Hamilton recusa trocá-la por ela mesma: ali a troca fica só na conversa, aqui e em
    `horario.marcar`."""
    t = estado.de(conversa)
    pid = paciente_id(conversa)
    if pid is None:
        return {"erro": "não achei a ficha da pessoa no Hamilton"}
    if t.get("troca") and (t.get("lista_de") or [None])[0] == str(conversa.ultima_mensagem_pessoa):
        return {"feito": True, "instrucao": "a troca já tinha começado, e a lista de horários acabou "
                "de sair: não diga mais nada"}
    if not nucleo.numero_de_teste(conversa.telefone):
        await hamilton.pedir_troca(pid)
        anterior = (t.get("horario") or {}).get("terapeuta")
        if anterior:
            t.setdefault("excluir_terapeutas", []).append(anterior)
    if conversa.etapa == "pos_sessao":  # quem pede a troca por escrito não toca em [Quero trocar]
        await resultados.anotar(conversa, decisao_terapeuta="trocar")
    t["paciente_id"], t["troca"] = pid, {"o_que_quer": o_que_quer}
    for campo in ("busca", "buscas", "oferecidos", "opcoes"):
        t.pop(campo, None)
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "confirmar_sessao")
    await nucleo.chamar_coordenadora(conversa, "iniciar_troca", o_que_quer or "")
    await horario.perguntar_disponibilidade(conversa)
    return {"feito": True}
