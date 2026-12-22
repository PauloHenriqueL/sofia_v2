"""Modo equipe e as mensagens à equipe depois da marcação: os toques em paciente novo, a
confirmação da primeira sessão nos três níveis, a mensalidade em aberto, os pedidos de férias
(decisão 22) e os registros que o modelo faz (`prompts/equipe.md`)."""

from datetime import date, datetime, timedelta

from sqlalchemy import select

from app.adaptadores.hamilton import api as hamilton
from app.db import sessao
from app.fluxos.terapia import acompanhamento, avisos, estado, horario, pagamento
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.fluxos.terapia.avisos import digitos
from app.fluxos.terapia.modelos import AvisoEquipe, PedidoFerias
from app.nucleo import api as nucleo

# O toque e o aviso que ele responde. O [Posso atender] de quem só respondeu depois do pagamento
# cai no aviso de paciente novo, que já saiu.
ANTES_E_DEPOIS = ("confirmar_horario", "paciente_novo")
TOQUES = {"Posso atender": ANTES_E_DEPOIS, "Não posso atender": ANTES_E_DEPOIS,
          "Vou chamar": "paciente_novo", "Já entrei em contato": "paciente_novo",
          "Aconteceu": "confirmacao", "Não aconteceu": "confirmacao",
          "Foi remarcada": "confirmacao", "Vou ver": "paciente_novo_sem_resposta",
          "Tô ciente": "mensalidade_em_aberto", "Já foi pago": "mensalidade_em_aberto"}


async def aviso_aberto(telefone: str, tipo: str | tuple | None = None,
                       tocado: AvisoEquipe | None = None) -> AvisoEquipe | None:
    """O aviso mais recente, ainda aberto, para quem escreve; com `tocado`, só o do mesmo paciente
    no mesmo horário."""
    async with sessao() as s:
        filtros = [AvisoEquipe.telefone == digitos(telefone), AvisoEquipe.aberto.is_(True)]
        if tipo:
            filtros.append(AvisoEquipe.tipo.in_([tipo] if isinstance(tipo, str) else tipo))
        if tocado:
            filtros += [AvisoEquipe.conversa_id == tocado.conversa_id,
                        AvisoEquipe.dados["vaga"] == tocado.dados["vaga"]]
        return await s.scalar(select(AvisoEquipe).where(*filtros)
                              .order_by(AvisoEquipe.criado_em.desc()).limit(1))


async def aviso_do_toque(conversa) -> AvisoEquipe | None:
    """O aviso, aberto ou não, da mensagem em que o terapeuta tocou, pela referência que a Meta
    manda (`resposta_a`)."""
    async with sessao() as s:
        ultima = await s.scalar(select(nucleo.Mensagem.dados).where(
            nucleo.Mensagem.conversa_id == conversa.id, nucleo.Mensagem.direcao == "entrada")
            .order_by(nucleo.Mensagem.id.desc()).limit(1))
        if not (ultima or {}).get("resposta_a"):
            return None
        tocada = await s.scalar(select(nucleo.Mensagem.dados).where(
            nucleo.Mensagem.wamid == ultima["resposta_a"]))
        if not (tocada or {}).get("variaveis"):
            return None
        return await s.scalar(select(AvisoEquipe).where(
            AvisoEquipe.dados["variaveis"] == tocada["variaveis"])
            .order_by(AvisoEquipe.id.desc()).limit(1))


async def avisos_de(telefone: str) -> list[AvisoEquipe]:
    async with sessao() as s:
        return list((await s.scalars(select(AvisoEquipe).where(
            AvisoEquipe.telefone == digitos(telefone), AvisoEquipe.aberto.is_(True)))).all())


async def cancelar_do_paciente(conversa_id: int, tipo: str) -> None:
    async with estado.conversa_por_id(conversa_id) as paciente:
        await nucleo.cancelar_agendamentos(paciente, tipo)


# ---------------------------------------------------------------- toques

async def ao_tocar(conversa, botao: str) -> bool:
    await avisos.atualizar(conversa.telefone, conversa)
    aviso = await aviso_aberto(conversa.telefone, TOQUES.get(botao),
                               await aviso_do_toque(conversa))
    if aviso is None:
        return False
    nome_paciente = aviso.dados.get("paciente_nome", "o paciente")
    if aviso.tipo == "confirmar_horario" and botao == "Posso atender":
        quem = aviso.dados["quem"]
        await enviar_texto_fixo(conversa, "equipe.posso_atender", {
            "quem chamar": f"{quem}," if "," in quem else quem,
            "telefone": aviso.dados["telefone"]})
    elif aviso.tipo == "confirmar_horario" and botao == "Não posso atender":
        await avisos.fechar(aviso.chave, conversa)
        async with estado.conversa_por_id(aviso.conversa_id) as paciente:
            pago = await pagamento.terapeuta_nao_pode(paciente, aviso.dados["vaga"])
        if pago:  # o pagamento acabou de marcar este horário: vale o aviso de paciente novo
            return await ao_tocar(conversa, botao)
        await enviar_texto_fixo(conversa, "equipe.nao_posso_neste_horario")
    elif botao in ("Vou chamar", "Posso atender", "Já entrei em contato"):
        await avisos.fechar(aviso.chave, conversa)
        await nucleo.fechar_pendencia(aviso.chave)
        await cancelar_do_paciente(aviso.conversa_id, "paciente_novo_sem_resposta")
        await enviar_texto_fixo(conversa, "equipe.ja_entrei_em_contato"
                                if botao == "Já entrei em contato" else "equipe.vou_chamar",
                                {"paciente": nome_paciente})
    elif botao == "Não posso atender":
        await avisos.fechar(aviso.chave, conversa)
        await nucleo.fechar_pendencia(aviso.chave)
        await cancelar_do_paciente(aviso.conversa_id, "paciente_novo_sem_resposta")
        await cancelar_do_paciente(aviso.conversa_id, "confirmar_sessao")
        await enviar_texto_fixo(conversa, "equipe.nao_posso_atender")
        async with estado.conversa_por_id(aviso.conversa_id) as paciente:
            await nucleo.chamar_coordenadora(paciente, "equipe.nao_posso_atender")
    elif botao == "Vou ver":
        await enviar_texto_fixo(conversa, "equipe.vou_ver")
    elif botao == "Aconteceu":
        await sessao_aconteceu(conversa, aviso)
    elif botao == "Não aconteceu":
        await enviar_texto_fixo(conversa, "pos_sessao.nao_aconteceu")
    elif botao == "Foi remarcada":
        await enviar_texto_fixo(conversa, "pos_sessao.remarcada")
    elif botao == "Já foi pago":
        coordenadora = aviso.papel == "coordenacao"
        await enviar_texto_fixo(conversa, "mensalidade.ja_foi_pago_coordenadora" if coordenadora
                                else "mensalidade.ja_foi_pago")
        if not coordenadora:
            async with estado.conversa_por_id(aviso.conversa_id) as paciente:
                await nucleo.abrir_pendencia(paciente, f"ja_foi_pago:{aviso.chave}", "coordenacao",
                                             None, {"tipo": "mensalidade_ja_foi_pago",
                                                    "paciente": aviso.dados.get("paciente"),
                                                    "terapeuta": aviso.dados.get("terapeuta")})
    elif botao == "Tô ciente":
        await enviar_texto_fixo(conversa, "mensalidade.to_ciente")
    return True


# ---------------------------------------------------------------- paciente novo sem resposta

async def paciente_novo_sem_resposta(conversa, dados: dict) -> None:
    """24 horas sem toque: a coordenadora é avisada pelo núcleo, sem tirar a conversa do
    paciente da Sofia."""
    aviso = await aviso_por_chave(dados["chave"])
    if aviso is None or not aviso.aberto:
        return
    h = estado.de(conversa)["horario"]
    await nucleo.chamar_coordenadora(conversa, "paciente_novo_sem_resposta", marcadores={
        "terapeuta": horario.marcador_do_terapeuta(h),
        "paciente_id": aviso.dados.get("paciente"),
        "terapeuta_id": aviso.dados.get("terapeuta")})


async def aviso_por_chave(chave: str) -> AvisoEquipe | None:
    async with sessao() as s:
        return await s.scalar(select(AvisoEquipe).where(AvisoEquipe.chave == chave)
                              .order_by(AvisoEquipe.criado_em.desc()).limit(1))


# ---------------------------------------------------------------- confirmação da primeira sessão

NIVEIS = {"terapeuta": ("supervisor", "confirmacao_terapeuta_horas", "hours"),
          "supervisor": ("coordenacao", "confirmacao_supervisor_dias", "days"),
          "coordenacao": (None, None, None)}


async def confirmar_sessao(conversa, dados: dict) -> None:
    """Duas horas depois do horário, ao terapeuta; sem resposta em 24 horas, ao supervisor; em
    três dias, à coordenadora (pelo núcleo). Não sai se o Hamilton já registra a sessão."""
    t = estado.de(conversa)
    if t.get("sessao_confirmada") or not t.get("horario"):
        return
    if (await hamilton.vinculo(t["paciente_id"])).primeira_sessao_realizada:
        await sessao_aconteceu_paciente(conversa)
        return
    nivel = dados["nivel"]
    proximo, prazo, unidade = NIVEIS[nivel]
    if nivel == "coordenacao":
        quando = datetime.fromisoformat(dados["quando"])
        await nucleo.chamar_coordenadora(conversa, "confirmar_sessao", marcadores={
            "data e hora": f"{quando.strftime('%d/%m')}, às {horario.hora(quando.strftime('%H:%M'))}",
            "paciente_id": t["paciente_id"], "terapeuta_id": t["horario"]["terapeuta"]})
        return
    contatos = await horario.contatos_do_terapeuta(t["horario"]["terapeuta"])
    contato = contatos and (contatos.terapeuta if nivel == "terapeuta" else contatos.supervisor)
    quando = datetime.fromisoformat(dados["quando"])
    if contato and contato.whatsapp:
        chave = f"confirmacao:{t['paciente_id']}:{dados['quando']}"
        terapeuta = "você" if nivel == "terapeuta" else contatos.terapeuta.nome.split(" ")[0]
        data_hora = f"{quando.strftime('%d/%m')}, às {horario.hora(quando.strftime('%H:%M'))}"
        await nucleo.enviar_modelo_meta(contato.whatsapp, "confirmacao_primeira_sessao",
                                        [contato.nome.split(" ")[0], t["dados"]["nome_completo"],
                                         terapeuta, data_hora])
        await avisos.guardar(tipo="confirmacao", telefone=digitos(contato.whatsapp), papel=nivel,
                            conversa_id=conversa.id, chave=chave,
                            dados={"paciente": t["paciente_id"], "quando": dados["quando"],
                                   "paciente_nome": t["dados"]["nome_completo"]})
    await nucleo.agendar(conversa, nucleo.agora() + timedelta(**{unidade: nucleo.valor(prazo)}),
                         "confirmar_sessao", {"nivel": proximo, "quando": dados["quando"]})


async def sessao_aconteceu(conversa, aviso: AvisoEquipe) -> None:
    await avisos.fechar(aviso.chave, conversa)
    await cancelar_do_paciente(aviso.conversa_id, "confirmar_sessao")
    await enviar_texto_fixo(conversa, "pos_sessao.aconteceu")
    async with estado.conversa_por_id(aviso.conversa_id) as paciente:
        await hamilton.registrar_primeira_sessao(aviso.dados["paciente"],
                                                 datetime.fromisoformat(aviso.dados["quando"]))
        await sessao_aconteceu_paciente(paciente)


async def sessao_aconteceu_paciente(paciente) -> None:
    """A sessão aconteceu: a pessoa passa a paciente, recebe o contato depois da sessão e, se o
    contato dos 60 dias esperava por ela, ele passa a contar daqui."""
    t = estado.de(paciente)
    if t.get("sessao_confirmada"):
        return
    t["sessao_confirmada"] = True
    estado.salvar(paciente)
    paciente.modo = "paciente"
    await acompanhamento.comecar_pos_sessao(paciente)
    await acompanhamento.depois_da_espera(paciente, nucleo.agora())


# ---------------------------------------------------------------- ferramentas do modo equipe

async def registrar_primeira_sessao(conversa, quando_texto: str) -> dict:
    aviso = await aviso_aberto(conversa.telefone, "paciente_novo") or \
        await aviso_aberto(conversa.telefone, "confirmacao")
    if aviso is None:
        return {"erro": "não há paciente novo aberto para quem escreve"}
    quando = datetime.fromisoformat(quando_texto).replace(tzinfo=nucleo.agora().tzinfo)
    gravado = await hamilton.registrar_primeira_sessao(aviso.dados["paciente"], quando)
    async with estado.conversa_por_id(aviso.conversa_id) as paciente:
        await nucleo.cancelar_agendamentos(paciente, "confirmar_sessao")
        await nucleo.agendar(paciente, gravado + timedelta(
            hours=nucleo.valor("confirmacao_depois_da_sessao_horas")), "confirmar_sessao",
            {"nivel": "terapeuta", "quando": gravado.isoformat()})
    return {"registrada": gravado.isoformat()}


async def resposta_confirmacao(conversa, situacao: str, nova_data: str | None,
                               resumo: str | None) -> dict:
    aviso = await aviso_aberto(conversa.telefone, "confirmacao")
    if aviso is None:
        return {"erro": "não há confirmação aberta para quem escreve"}
    if situacao == "aconteceu":
        await sessao_aconteceu(conversa, aviso)
        return {"registrado": True}
    await avisos.fechar(aviso.chave, conversa)
    if situacao == "remarcada" and nova_data:
        await registrar_primeira_sessao(conversa, nova_data)
        await enviar_texto_fixo(conversa, "pos_sessao.remarcada_data")
        return {"registrado": True}
    async with estado.conversa_por_id(aviso.conversa_id) as paciente:
        await nucleo.cancelar_agendamentos(paciente, "confirmar_sessao")
        if aviso.papel != "coordenacao":
            quando = datetime.fromisoformat(aviso.dados["quando"])
            await nucleo.chamar_coordenadora(
                paciente, "confirmar_sessao", resumo or "",
                marcadores={"data e hora": f"{quando:%d/%m}, às {horario.hora(f'{quando:%H:%M}')}",
                            "paciente_id": aviso.dados.get("paciente"),
                            "terapeuta_id": (estado.de(paciente).get("horario") or {}).get(
                                "terapeuta")})
    return {"registrado": True}


async def resolver_pendencia(conversa, resumo: str, fecha: bool) -> dict:
    avisos = await avisos_de(conversa.telefone)
    if not avisos:
        return {"erro": "não há pendência aberta para quem escreve"}
    aviso = avisos[-1]
    if fecha:
        await avisos.fechar(aviso.chave, conversa)
        await nucleo.fechar_pendencia(aviso.chave)
    async with estado.conversa_por_id(aviso.conversa_id) as paciente:
        await nucleo.registrar_evento(paciente, "pendencia", {"chave": aviso.chave,
                                                             "fecha": fecha, "resumo": resumo})
    return {"registrado": True}


async def registrar_pedido_ferias(conversa, args: dict) -> dict:
    """Um pedido aguardando parecer é atualizado, não vira outro (decisão 22)."""
    try:
        inicio, fim = date.fromisoformat(args["inicio"]), date.fromisoformat(args["fim"])
    except ValueError:
        return {"erro": "datas inválidas: peça o dia de início e o de fim"}
    if fim < inicio or inicio < nucleo.agora().date():
        return {"erro": "o período está no passado ou termina antes de começar"}
    async with sessao() as s:
        pedido = await s.scalar(select(PedidoFerias).where(
            PedidoFerias.telefone == digitos(conversa.telefone),
            PedidoFerias.situacao == "aguardando"))
        if pedido is None:
            pedido = PedidoFerias(telefone=digitos(conversa.telefone))
            s.add(pedido)
        pedido.nome = conversa.nome or conversa.nome_perfil
        pedido.inicio, pedido.fim = inicio, fim
        pedido.conversou_com_supervisor = args["conversou_com_supervisor"]
        pedido.avisou_pacientes = args["avisou_pacientes"]
        pedido.observacao = args.get("observacao")
        await s.commit()
        pedido_id = pedido.id
    await avisos.atualizar(conversa.telefone, conversa)
    await nucleo.abrir_pendencia(conversa, f"ferias:{pedido_id}", "coordenacao", None,
                                 {"tipo": "pedido_ferias", "local": True, "pedido": pedido_id,
                                  "descricao": f"pedido de férias de {inicio:%d/%m} a {fim:%d/%m}"})
    return {"registrado": True, "pedido": pedido_id}

