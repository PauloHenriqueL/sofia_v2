"""O fluxo de terapia, pela porta do núcleo (`docs/arquitetura.md`): venda, modo paciente e
modo equipe (`regras/fluxos/terapia/`)."""

from datetime import date, datetime, time

from app.fluxos import ficha
from app.fluxos.terapia import (acompanhamento, atalhos, avisos, equipe, estado, faixas, fora, horario,
                                mensalidades, paciente, pagamento, presencial, resultados, venda)
from app.fluxos.terapia import ferramentas as f
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo

VOZ = "terapia/voz-da-terapia"
PROMPT_DA_ETAPA = {
    "aviso": "terapia/aviso", "descoberta": "terapia/descoberta",
    "apresentacao": "terapia/objecoes", "decisao": "terapia/objecoes",
    "objecoes": "terapia/objecoes", "fora": "terapia/objecoes",
    "faixas": "terapia/faixas", "fila": "terapia/faixas",
}
ACOMPANHAMENTO = ("pos_sessao", "sessenta")
BOTOES_DO_AVISO = ["Pode perguntar", "Só pelo horário", "Não entendi"]
BOTOES_DAS_FAIXAS = ["R$ 200 por mês", "R$ 150 por mês", "Até R$ 100 por mês", "Fico na fila",
                     "R$ 250, sem fila", "Opções fora da Allos", *venda.QUERO_COMECAR,
                     "Agora não dá", "Não preciso mais", "Clínica-escola"]
# Tocados por quem já pagou (numa mensagem antiga), não cobram de novo nem mudam a clínica.
DA_ESCOLHA = {"Clínica Allos", "Clínica-escola", "R$ 250, sem fila", *venda.FAIXAS,
              *pagamento.FORMAS}
BOTOES_DO_PASSO = {
    "pagamento.forma": list(pagamento.FORMAS), "pagamento.dados_pagador": list(pagamento.FORMAS),
    "pagamento.link": list(pagamento.FORMAS), "paciente.forma": list(pagamento.FORMAS),
    "dados.resumo": ["Tudo certo", "Corrigir"], "dados.quem_chama": ["Falar comigo"],
    "pagamento.recebido": ["Vamos lá"],
}
# A abertura de cada etapa: a mesma entrada de quando a conversa chega a ela sozinha.
ENTRADAS = {
    "aviso": venda.comecar, "descoberta": venda.comecar_descoberta,
    "apresentacao": venda.apresentar, "decisao": venda.mostrar_decisao,
    "objecoes": lambda conversa: nucleo.mudar_etapa(conversa, "objecoes"),
    "fora": venda.opcoes_fora, "faixas": venda.perguntar_faixas,
    "pagamento": pagamento.cobrar, "dados": pagamento.pedir_dados,
    "horario": horario.perguntar_disponibilidade,
}

# Os textos cujo nome o código escolhe na hora (versões e expressões condicionais): assim eles
# entram na conferência da subida.
nucleo.usar_textos(
    "acompanhamento_sem_60_dias", "aviso.escolha", "aviso.escolha_outra_pessoa",
    "aviso.nao_entendi", "aviso.nao_entendi_outra_pessoa", "clinica_allos_opcao_outra_pessoa",
    "comprovante.em_conferencia", "comprovante.em_conferencia_paciente",
    "custo_de_nao_fazer_outra_pessoa", "custo_de_nao_fazer_sem_descoberta",
    "custo_de_nao_fazer_sem_descoberta_outra_pessoa", "dados.abertura",
    "dados.abertura_nome_e_idade", "dados.abertura_so_nome", "dados.abertura_outra_pessoa",
    "dados.abertura_outra_pessoa_so_nome", "dados.lembrete", "dados.lembrete_outra_pessoa",
    "dados.pago_idade", "dados.pago_nome", "dados.pago_nome_e_idade", "dados.pago_outra_pessoa",
    "dados.pago_outra_pessoa_so_nome", "dados.responsavel", "dados.responsavel_outra_pessoa", "decisao.escolha",
    "decisao.escolha_sem_videos", "decisao.retomada_2", "decisao.retomada_2_sem_frase",
    "descoberta.formulacao", "equipe.menor_de_idade", "equipe.paciente_novo", "equipe.paciente_novo_sem_pagamento",
    "faixas.sem_vaga", "faixas.sem_vaga_fila_desligada", "faixas.vaga_aberta_agora_nao",
    "faixas.vaga_aberta_nao_preciso", "fora.motivo", "fora.presencial_instituicao_cidade",
    "fora.presencial_instituicao_cidade_sem_sede", "fora.presencial_nenhuma_1",
    "fora.presencial_nenhuma_1_sem_sede", "fora.presencial_pessoa_cidade",
    "fora.presencial_pessoa_cidade_sem_sede", "fora.presencial_pessoa_e_instituicao_cidade",
    "fora.presencial_pessoa_e_instituicao_cidade_sem_sede", "horario.disponibilidade",
    "horario.disponibilidade_outra_pessoa", "horario.lembrete_disponibilidade",
    "horario.lembrete_disponibilidade_outra_pessoa", "horario.lembrete_lista",
    "horario.preenchido_pago", "horario.reservado", "horario.reservado_outro_adulto",
    "imposto_de_renda_outra_pessoa", "mensalidade.ja_foi_pago",
    "mensalidade.ja_foi_pago_coordenadora", "objecoes.lembrete", "objecoes.lembrete_outra_pessoa",
    "objecoes.lembrete_sem_frase", "objecoes.lembrete_sem_frase_outra_pessoa",
    "online_funciona_sem_videos", "paciente.valor", "paciente.valor_outra_pessoa",
    "pagamento.dados_pagador", "pagamento.dados_pagador_nome_completo",
    "pagamento.dados_pagador_sem_nome", "pagamento.espera_cpf", "pagamento.espera_forma",
    "pagamento.espera_link", "pagamento.espera_link_pix_automatico", "pagamento.link_cartao",
    "pagamento.link_pix_automatico_sem_link", "pagamento.link_pix_mes", "pagamento.recebido",
    "pagamento.valor", "pagamento.valor_com_horario", "presencial.achamos",
    "presencial.como_funciona", "presencial.na_fila", "presencial.nao_achamos",
    "presencial.pago_na_fila", "presencial.primeiro_pedido", "presencial.vou_esperar",
    "valor.fechamento_com_frase", "valor.lembrete_fechamento", "valor.lembrete_motivo",
    "vinculo_ja_fez_terapia",
)


def _da_identificacao(conversa) -> dict:
    ident = (conversa.estado.get("nucleo") or {}).get("identificacao") or {}
    dados = {"para_quem": ident.get("para_quem", "si")}
    if ident.get("paciente") or ident.get("nome_paciente") or ident.get("idade") is not None:
        dados["paciente"] = {"como_chamar": ident.get("paciente"),
                             "nome": ident.get("nome_paciente"), "idade": ident.get("idade")}
    if ident.get("presencial"):
        dados["quer_presencial"] = True
    return dados


class Terapia:
    nome = "terapia"

    def entra(self) -> str:
        return ficha.entra("terapia")

    def pronto(self) -> bool:
        return nucleo.texto(VOZ).disponivel

    async def ao_entrar(self, conversa, origem: str) -> None:
        """A venda começa pelo aviso."""
        self.preparar(conversa)
        if conversa.modo == "venda":
            await venda.comecar(conversa)

    def preparar(self, conversa) -> None:
        """Os dados da identificação passam ao estado da terapia."""
        t, novos = estado.de(conversa), _da_identificacao(conversa)
        if t.get("para_quem", novos["para_quem"]) != novos["para_quem"]:
            t.pop("dados", None)  # os dados eram de outra pessoa
        t.update(novos)
        estado.salvar(conversa)

    # ------------------------------------------------------------ a coordenadora escolhe a etapa

    def etapas(self, conversa) -> list[nucleo.Etapa]:
        """As etapas do roteiro da venda. Impedida só a que cobraria o que a pessoa não escolheu,
        cobraria de novo (inclusive as da venda, cujos botões de clínica e faixa levam ao
        pagamento), marcaria sem pagamento ou sem os dados, ou marcaria de novo. Vindo de
        fora da terapia, como ficará depois do `preparar` de `ir_para`."""
        t = conversa.estado.get("terapia") or {}
        if conversa.fluxo != self.nome:
            t = {**t, **_da_identificacao(conversa)}
        idade = estado.idade_paciente(t)
        ja_pagou = self.prende(conversa)
        reserva = t.get("reserva_ate")
        sem_pagamento = None if ja_pagou else "o pagamento ainda não foi confirmado"
        marcado = "o horário já foi marcado" if t.get("horario") else None
        sem_dados = None if (t.get("dados") or {}).get("nome_completo") and idade is not None \
            else "faltam o nome completo e a idade de quem vai ser atendido"
        if ja_pagou:
            cobranca = ja_pagou
        elif not t.get("clinica"):
            cobranca = "a pessoa ainda não escolheu a clínica"
        elif t.get("faixa") in estado.FAIXAS and not (
                reserva and datetime.fromisoformat(reserva) > nucleo.agora()):
            cobranca = "a faixa escolhida não tem vaga reservada"
        else:
            cobranca = None
        espera = estado.comeca_mais_adiante(t) and not t.get("desvio_feito")
        return [
            nucleo.Etapa("aviso", ja_pagou, True),
            nucleo.Etapa("descoberta", ja_pagou, estado.para_si(t)),
            nucleo.Etapa("apresentacao", ja_pagou, True),
            nucleo.Etapa("decisao", ja_pagou, True),
            nucleo.Etapa("objecoes", ja_pagou, False),
            nucleo.Etapa("fora", ja_pagou, True),
            nucleo.Etapa("faixas", ja_pagou, True),
            nucleo.Etapa("pagamento", cobranca, not espera),
            nucleo.Etapa("dados", sem_pagamento or marcado, True),
            nucleo.Etapa("horario", sem_pagamento or sem_dados or marcado, True),
        ]

    def prende(self, conversa) -> str | None:
        """Quem já pagou não volta à venda nem à identificação (decisão do Victor)."""
        t = conversa.estado.get("terapia") or {}
        if (t.get("pagamento") or {}).get("confirmado"):
            return "o pagamento já foi confirmado"
        if t.get("comprovante_em_conferencia"):
            return "o comprovante do pagamento está em conferência"
        return None

    async def largar_etapa(self, conversa) -> None:
        """A pergunta pendente da etapa sai: o passo, as opções e os botões dela, a formulação
        à espera do [É isso] e os relógios da etapa. A escolha, a reserva e o pagamento ficam."""
        t = estado.de(conversa)
        for campo in ("passo", "opcoes", "botoes_de", "formulacao_proposta"):
            t.pop(campo, None)
        estado.salvar(conversa)
        for tipo in ("retomada_venda", "verificar_faixa", "lembrete_pagamento", "pagou_e_parou",
                     "espera_pagamento"):
            await nucleo.cancelar_agendamentos(conversa, tipo)

    async def ir_para(self, conversa, etapa: str, entrando: bool) -> None:
        if entrando:
            self.preparar(conversa)
        await ENTRADAS[etapa](conversa)

    # ------------------------------------------------------------ o que o modelo recebe

    def prompts(self, conversa) -> list[str]:
        if conversa.modo == "equipe":
            return ["terapia/equipe"]
        t = estado.de(conversa)
        if conversa.etapa in ACOMPANHAMENTO:
            return [VOZ, "terapia/acompanhamento"]
        if conversa.modo == "paciente" and not t.get("troca") and \
                t.get("passo") != "paciente.forma":
            return [VOZ, "terapia/paciente"]
        return [VOZ, PROMPT_DA_ETAPA.get(conversa.etapa, "terapia/pagamento-dados-horario")]

    def ferramentas(self, conversa) -> list[dict]:
        if conversa.modo == "equipe":
            return [f.como_botao(list(equipe.TOQUES)), f.REGISTRAR_PRIMEIRA_SESSAO,
                    f.CONFIRMAR_SESSAO, f.RESOLVER_PENDENCIA, f.REGISTRAR_PEDIDO_FERIAS]
        t = estado.de(conversa)
        saida = self._da_etapa(conversa)
        if conversa.modo != "venda" or conversa.etapa in ACOMPANHAMENTO or t.get("horario"):
            return saida
        if t.get("presencial"):
            botoes = presencial.botoes(t) + [b for x in saida if x["name"] == "como_botao"
                                             for b in x["parameters"]["properties"]["botao"]["enum"]]
            saida = [x for x in saida if x["name"] not in ("como_botao", "indicar_fora")] + [
                f.como_botao(list(dict.fromkeys(botoes))), f.INDICAR_FORA]
        return saida + [f.PRESENCIAL]

    def _da_etapa(self, conversa) -> list[dict]:
        t = estado.de(conversa)
        etapa = conversa.etapa
        if etapa in ACOMPANHAMENTO:
            return [f.como_botao(acompanhamento.botoes(conversa)), f.REGISTRAR_NOTA,
                    f.PULAR_PERGUNTA, f.REGISTRAR_PROBLEMA, f.REGISTRAR_MOTIVO_SAIDA,
                    f.ENVIAR_FORMULACAO_ANTIGA, f.CONFIRMAR_FORMULACAO, f.REGISTRAR_FORMULACAO,
                    f.INICIAR_TROCA, f.OUTRO_ASSUNTO]
        if conversa.modo == "paciente" and not t.get("troca") and \
                t.get("passo") != "paciente.forma":
            return [f.INICIAR_TROCA, f.ENVIAR_SEGUNDA_VIA, f.TROCAR_FORMA, f.CONFERIR_PAGAMENTO,
                    f.ENVIAR_VALORES, f.CHAMAR_COORDENADORA]
        if etapa == "aviso":
            return [f.como_botao(BOTOES_DO_AVISO), f.OFERECER_ESCOLHA, f.ENVIAR_MENSAGEM_PRECO]
        if etapa == "descoberta":
            return [f.REGISTRAR_DESCOBERTA, f.REGISTRAR_NOTA, f.CONFIRMAR_FORMULACAO,
                    f.REGISTRAR_FORMULACAO, f.ENVIAR_PONTE, f.REGISTRAR_CONDICAO,
                    f.ENVIAR_MENSAGEM_PRECO]
        if etapa == "apresentacao":  # ainda não viu as clínicas: nada que peça para escolher
            return [f.REGISTRAR_OBJECAO, f.ENVIAR_VALORES, f.REGISTRAR_CONDICAO, f.INDICAR_FORA,
                    f.como_botao(["Quero ver as opções"])]
        if etapa in ("decisao", "objecoes", "fora"):
            return [f.REGISTRAR_OBJECAO, f.PITCH_DO_VALOR, f.FECHAR_PITCH, f.ENVIAR_VALORES,
                    f.REGISTRAR_CONDICAO, f.INDICAR_FORA,
                    f.como_botao(venda.BOTOES_DECISAO + ["Quero outras opções", "Me relembra"])]
        if etapa in ("faixas", "fila"):
            return [f.como_botao(BOTOES_DAS_FAIXAS), f.OFERECER_ESCOLHA, f.ENVIAR_VALORES,
                    f.REGISTRAR_CONDICAO]
        botoes = BOTOES_DO_PASSO.get(t.get("passo"), []) + \
            [horario.botao(o) for o in t.get("opcoes", [])] + ["Clínica Allos", "Clínica-escola"]
        return [f.como_botao(botoes), f.OFERECER_ESCOLHA, f.ENVIAR_VALORES,
                f.CONFERIR_PAGAMENTO, f.REGISTRAR_PAGADOR, f.REGISTRAR_DADOS,
                f.REGISTRAR_DISPONIBILIDADE, f.REGISTRAR_CONDICAO, f.INICIAR_TROCA,
                f.CHAMAR_COORDENADORA]

    def escolhas(self, conversa) -> tuple[list[str], str | None]:
        """Nas etapas das objeções, os argumentos e a pergunta com os botões da escolha vão na
        resposta do modelo, na ordem (o `usar_argumento` e o `oferecer_escolha` do prompt)."""
        if f.REGISTRAR_OBJECAO not in self.ferramentas(conversa):
            return [], None
        return venda.argumentos_da_resposta(conversa), venda.botoes_da_escolha(conversa)

    def resumo(self, conversa) -> str:
        if conversa.modo == "equipe":
            return avisos.resumo(conversa)
        if conversa.etapa in ACOMPANHAMENTO:
            return acompanhamento.resumo(conversa)
        t = estado.de(conversa)
        linhas = [f"Terapia para: {'quem escreve' if estado.para_si(t) else estado.paciente(t)}"]
        if estado.idade_paciente(t) is not None:
            linhas.append(f"Idade de quem vai ser atendido: {estado.idade_paciente(t)}")
        for chave, rotulo in (("clinica", "Clínica escolhida"), ("faixa", "Faixa"),
                              ("passo", "Pergunta pendente"), ("comeca_a_partir_de",
                                                               "Só começa a partir de"),
                              ("cidade", "Cidade"), ("disponibilidade", "Disponibilidade dita")):
            if t.get(chave):
                linhas.append(f"{rotulo}: {t[chave]}")
        if t.get("condicoes"):
            linhas.append("Condições: " + "; ".join(
                f"{k} = {v['valor']} ({'obrigatória' if v.get('obrigatorio') else 'preferência'})"
                for k, v in t["condicoes"].items()))
        if conversa.etapa == "apresentacao":
            linhas.append(venda.SEM_VER_OPCOES)
        if conversa.etapa in PROMPT_DA_ETAPA:
            linhas.append(f"Pitch do valor já feito: {'sim' if t.get('pitch_feito') else 'não'}")
            linhas.append("Descoberta feita: " + ("sim" if t.get("data_descoberta") else "não"))
        pago = t.get("pagamento") or {}
        if pago:
            linhas.append(f"Pagamento: {pago.get('forma')}, "
                          f"{'confirmado' if pago.get('confirmado') else 'aguardando'}")
        if t.get("presencial"):
            p = t["presencial"]
            linhas.append(f"Pediu presencial; dias para a sede: {p.get('dias') or 'ainda não disse'}"
                          + ("; a coordenadora está procurando" if p.get("pendencia") else ""))
        if t.get("horario"):
            h = t["horario"]
            linhas.append(f"Horário reservado: {horario.DIAS[h['dia']]}, {horario.hora(h['hora'])}"
                          f", com {h['nome']}, primeira sessão em {h['data']}")
        if nota := horario.ocupado(conversa):
            linhas.append(nota)
        return "\n".join(linhas)

    # ------------------------------------------------------------ botões

    async def ao_tocar(self, conversa, botao: str, escrito: str | None = None) -> bool:
        """`escrito`: o que a pessoa escreveu, quando o modelo faz o toque por ela."""
        if conversa.modo == "equipe":
            return await equipe.ao_tocar(conversa, botao)
        if conversa.etapa == "pos_sessao":
            return await acompanhamento.tocou_pos_sessao(conversa, botao)
        if conversa.etapa == "sessenta":
            return await acompanhamento.tocou_sessenta(conversa, botao)
        t = estado.de(conversa)
        etapa, passo = conversa.etapa, t.get("passo")
        if botao in DA_ESCOLHA and passo != "paciente.forma" and self.prende(conversa):
            return False
        if t.get("presencial"):
            tratado = await self.tocou_presencial(conversa, botao)
            if tratado is not None:
                return tratado
        if etapa == "aviso" and botao in BOTOES_DO_AVISO:
            segundo = botao == "Não entendi" and t.get("nao_entendi")
            await venda.escolha_do_aviso(conversa, botao, escrito)
            return not segundo
        if etapa == "descoberta" and botao in nucleo.texto("descoberta.nota_geral").lista:
            await venda.registrar_nota(conversa, int(botao),
                                       "problema" if t.get("formulacao") else "geral")
            return False
        if botao == "É isso" and t.get("formulacao_proposta"):
            status = "confirmada_na_segunda" if t.get("nao_e_bem_isso") else \
                "confirmada_de_primeira"
            await venda.registrar_formulacao(conversa, t.pop("formulacao_proposta"), status)
            return estado.para_si(t)
        if botao == "Não é bem isso":
            t["nao_e_bem_isso"] = True
            estado.salvar(conversa)
            return False
        if botao == "Quero ver as opções" or botao == "Me relembra":
            await venda.mostrar_decisao(conversa)
            return True
        if botao in ("Clínica Allos", "Clínica-escola"):
            await venda.escolher_valor(
                conversa, "allos" if botao == "Clínica Allos" else "escola", None)
            await faixas.sair(conversa.id)
            return await pagamento.comecar(conversa)
        if botao == "Opções fora da Allos":
            if passo == "faixas.sem_vaga":
                await fora.ate_100(conversa)
            else:
                await venda.opcoes_fora(conversa)
            return True
        if botao == "Quero outras opções":
            await venda.perguntar_faixas(conversa)
            return True
        if botao == "O valor":
            if t.get("pitch_feito"):
                await venda.perguntar_faixas(conversa)
                return True
            await nucleo.mudar_etapa(conversa, "fora")
            return False
        if botao == "Outra coisa":
            await nucleo.mudar_etapa(conversa, "objecoes")
            await enviar_texto_fixo(conversa, "valor.lembrete_outra_coisa")
            return True
        if botao in venda.FAIXAS:
            return await venda.escolher_faixa(conversa, venda.FAIXAS[botao])
        if botao == "Até R$ 100 por mês":
            await fora.ate_100(conversa)
            return True
        if botao == "Fico na fila":
            await venda.fico_na_fila(conversa)
            return True
        if botao == "R$ 250, sem fila":
            return await venda.sem_fila(conversa, pagamento.comecar)
        if botao in (*venda.QUERO_COMECAR, "Agora não dá", "Não preciso mais") and \
                passo == "faixas.vaga_aberta":
            return await venda.resposta_vaga_aberta(conversa, botao, pagamento.comecar)
        if botao in pagamento.FORMAS:
            if passo == "paciente.forma":
                await paciente.trocar_forma(conversa, botao)
            else:
                await pagamento.escolher_forma(conversa, botao)
            return True
        if botao == "Vamos lá" and passo == "pagamento.recebido":
            t["passo"] = None
            await pagamento.seguir(conversa)
            return True
        if botao == "Tudo certo" and passo == "dados.resumo":
            # Numa mensagem de antes de 22/12, quando os dados eram conferidos num resumo.
            await pagamento.seguir(conversa)
            return True
        if passo == "dados.quem_chama" and (botao.startswith("Chamar") or botao == "Falar comigo"):
            await pagamento.escolher_quem_chama(conversa, botao)
            return True
        # a lista pode sair já no pagamento
        escolhendo = etapa == "horario" or t.get("opcoes") or t.get("passo") == "horario.lista"
        if escolhendo and horario.e_horario(botao) and (t.get("troca") or not t.get("horario")):
            if pagamento.faltam_dados(conversa):
                await pagamento.voltar_aos_dados(conversa)
                return True
            resultado = await horario.escolher(conversa, botao)
            if "erro" not in resultado and t.get("presencial"):
                await presencial.seguir_online(conversa)
            return "erro" not in resultado
        if botao == "Vamos retomar":
            return await self.retomar(conversa)
        return False

    async def tocou_presencial(self, conversa, botao: str) -> bool | None:
        """Os botões dos textos `presencial.*`. None: o botão não é deles."""
        t = estado.de(conversa)
        p = t["presencial"]
        if botao == "Prefiro presencial":
            await presencial.dizer(conversa, presencial.COMO_FUNCIONA)
        elif botao in ("Vou esperar", "Continuar na fila"):
            if not p.get("pendencia"):
                await presencial.abrir_pendencia(conversa)
            await presencial.dizer(conversa, "presencial.vou_esperar")
        elif botao == "Serve" and p.get("achado"):
            if await presencial.aceitar(conversa) and not await self.depois_da_escolha(conversa):
                return False
            return not horario.ocupado(conversa)
        elif botao == "Quero a devolução":
            await self.executar(conversa, "chamar_coordenadora", {"motivo": "devolucao"})
        elif botao in presencial.ONLINE:
            antes = await presencial.seguir_online(conversa)
            if antes and conversa.etapa not in presencial.DEPOIS_DA_CLINICA:
                return False
            pergunta = antes.get("pergunta") or {}
            if pergunta.get("fala") or estado.existe(pergunta.get("texto_fixo")):
                conversa.pergunta_pendente = pergunta
                await nucleo.repetir_pergunta(conversa)
            elif antes.get("passo") == "pagamento.link":
                await pagamento.dizer_o_que_falta(conversa)
            else:
                return await self.depois_da_escolha(conversa)
        else:
            return None
        return True

    async def depois_da_escolha(self, conversa) -> bool:
        """A cobrança; nas faixas, com a reserva já vencida, a vaga é conferida antes."""
        if await self.faixa_vencida(conversa):
            return await venda.escolher_faixa(conversa, estado.de(conversa)["faixa"])
        return await pagamento.comecar(conversa)

    async def faixa_vencida(self, conversa) -> bool:
        return bool(estado.de(conversa).get("faixa")) and not self.prende(conversa) \
            and not await faixas.reserva_valida(conversa.id)

    async def retomar(self, conversa) -> bool:
        """[Vamos retomar]: antes da escolha, `decisao.vamos_retomar`; quem só esperava a data,
        direto ao que viria depois da escolha; nas outras etapas, o modelo volta à pergunta."""
        t = estado.de(conversa)
        if t.get("desvio_feito") and (t.get("clinica") or t.get("faixa")):
            if t.get("faixa"):
                return await venda.escolher_faixa(conversa, t["faixa"])
            return await pagamento.comecar(conversa)
        if conversa.etapa in ("decisao", "objecoes", "fora") and not t.get("pitch_feito"):
            await enviar_texto_fixo(conversa, "decisao.vamos_retomar")
            return True
        if t.get("pitch_feito") and conversa.etapa in ("objecoes", "fora"):
            await venda.fechar_pitch(conversa)
            return True
        return False

    # ------------------------------------------------------------ ferramentas

    async def executar(self, conversa, nome: str, args: dict) -> dict:
        t = estado.de(conversa)
        if nome == "anexo":
            return await self.anexo(conversa)
        if nome == "como_botao" and args["botao"] in ("Clínica Allos", "Clínica-escola") \
                and t.pop("duvida_de", None) == str(conversa.ultima_mensagem_pessoa):
            # o modelo já escolheu a clínica por quem só perguntou; a segunda chamada vale
            estado.salvar(conversa)
            return {"feito": False, "instrucao": "você registrou uma dúvida nesta mesma mensagem. Se "
                    "ela disse com todas as letras que quer essa clínica, chame de novo; se não, "
                    "responda à dúvida e devolva a escolha com os botões"}
        if nome == "como_botao":
            await nucleo.registrar_evento(conversa, "botao_escrito", {"botao": args["botao"]})
            tratado = await self.ao_tocar(conversa, args["botao"], args.get("escrito"))
            if nota := horario.ocupado(conversa):
                return {"feito": False, "instrucao": nota}
            if conversa.etapa == "sessenta":
                return acompanhamento.resultado(conversa, tratado)
            return {"feito": True} if tratado else {"feito": True, "instrucao": "siga a conversa"}
        if conversa.modo == "equipe":
            return await self.executar_equipe(conversa, nome, args)
        if conversa.etapa in ACOMPANHAMENTO:
            resultado = await self.executar_acompanhamento(conversa, nome, args)
            if resultado is not None:
                return resultado
        if nome == "oferecer_escolha":
            await nucleo.enviar_fala(conversa, args["texto"], botoes_de=(
                venda.botoes_da_escolha(conversa) if conversa.etapa in PROMPT_DA_ETAPA
                else estado.texto_do_passo(t)))
            return {"enviado": True}
        if nome == "registrar_descoberta":
            t.setdefault("descoberta", {}).update({k: v for k, v in args.items() if v})
            if args.get("comeca_a_partir_de"):
                t["comeca_a_partir_de"] = args["comeca_a_partir_de"]
            estado.salvar(conversa)
            return {"registrado": True}
        if nome == "registrar_nota":
            await venda.registrar_nota(conversa, args["nota"], args["qual"])
            return {"registrado": True}
        if nome == "confirmar_formulacao":
            t["formulacao_proposta"] = args["texto"]
            estado.salvar(conversa)
            await nucleo.enviar_fala(conversa, args["texto"], botoes_de="descoberta.formulacao")
            return {"enviado": True}
        if nome == "registrar_formulacao":
            return await venda.registrar_formulacao(conversa, args["texto"], args["status"])
        if nome == "enviar_ponte":
            await venda.enviar_ponte(conversa)
            return {"enviado": True}
        if nome == "registrar_condicao":
            return await self.registrar_condicao(conversa, args)
        if nome == "registrar_objecao":
            return await venda.registrar_objecao(conversa, args["tipo"], args.get("resumo"))
        if nome == "fixo":
            return await venda.usar_argumento(conversa, args["nome"])
        if nome == "pitch_do_valor":
            return await venda.pitch_do_valor(conversa, args.get("trecho"))
        if nome == "fechar_pitch":
            await venda.fechar_pitch(conversa)
            return {"enviado": True}
        if nome == "indicar_fora":
            return await fora.indicar_fora(conversa, args["motivo"])
        if nome == "enviar_mensagem_preco":
            await venda.mensagem_preco(conversa)
            return {"enviado": True}
        if nome == "enviar_valores":
            if conversa.modo == "paciente" and not t.get("troca"):
                return await paciente.valor(conversa)
            await venda.enviar_valores(conversa)
            return {"enviado": True}
        if nome == "registrar_pagador" and await self.faixa_vencida(conversa):
            await self.depois_da_escolha(conversa)
            return {"erro": "a reserva da faixa venceu, e o pagamento não foi gerado"}
        if nome == "registrar_pagador":
            return await pagamento.registrar_pagador(conversa, args.get("nome_completo"),
                                                     args["cpf"],
                                                     bool(args.get("outra_pessoa_paga")))
        if nome == "conferir_pagamento":
            resultado = await pagamento.conferir_pagamento(
                conversa, ja_paciente=conversa.modo == "paciente")
            nota = horario.ocupado(conversa)
            return {**resultado, "instrucao": nota} if nota else resultado
        if nome == "registrar_dados":
            return await pagamento.registrar_dados(conversa, args)
        if nome == "presencial":
            return await self.presencial(conversa, args.get("dias"))
        if nome == "registrar_disponibilidade" and t.get("passo") in presencial.ESPERA_DIAS:
            return await self.presencial(conversa, args["texto"])
        if nome == "registrar_disponibilidade":
            horario.anotar_disponibilidade(conversa, args)
            if pagamento.faltam_dados(conversa):
                return await pagamento.guardar_os_dias(conversa)
            resultado = await horario.procurar(conversa)
            if resultado.get("horarios") and not t.get("troca"):
                await pagamento.agendar_sem_resposta(conversa)
            return resultado
        if nome == "iniciar_troca":
            return await paciente.iniciar_troca(conversa, args.get("o_que_quer_diferente"))
        if nome == "chamar_coordenadora":
            if args["motivo"] == "devolucao":
                await enviar_texto_fixo(conversa, "paciente.devolucao")
                await presencial.fechar_pendencia(conversa, "A pessoa pediu a devolução.")
                t.pop("presencial", None)
            await nucleo.chamar_coordenadora(conversa, args["motivo"], args.get("resumo", ""))
            return {"chamada": True}
        if nome == "enviar_segunda_via":
            return await paciente.segunda_via(conversa)
        if nome == "trocar_forma_pagamento":
            return await paciente.perguntar_forma(conversa)
        return {"erro": f"ferramenta desconhecida: {nome}"}

    async def presencial(self, conversa, dias: str | None) -> dict:
        resultado = await presencial.registrar(conversa, dias)
        if resultado is None:
            await pagamento.comecar(conversa)
        return resultado or presencial.JA_FOI

    async def anexo(self, conversa) -> dict:
        """Com a cobrança aberta, o arquivo é tratado como comprovante: o código confere o
        pagamento e responde."""
        pago = estado.de(conversa).get("pagamento") or {}
        if not pago.get("mensalidade") or pago.get("confirmado"):
            return {"tratado": False}
        await pagamento.conferir_pagamento(conversa, ja_paciente=conversa.modo == "paciente")
        return {"tratado": True, "respondido": not horario.ocupado(conversa)}

    async def registrar_condicao(self, conversa, args: dict) -> dict:
        t = estado.de(conversa)
        if args["tipo"] == "comeca_a_partir_de":
            try:
                date.fromisoformat(args["valor"])
            except ValueError:
                return {"erro": "data inválida: use AAAA-MM-DD"}
            t["comeca_a_partir_de"] = args["valor"]
        elif args["tipo"] == "cidade":
            t["cidade"] = args["valor"]
        else:
            t.setdefault("condicoes", {})[args["tipo"]] = {
                "valor": args["valor"], "obrigatorio": bool(args.get("obrigatorio"))}
        estado.salvar(conversa)
        pago = (t.get("pagamento") or {}).get("confirmado")
        if args["tipo"] == "comeca_a_partir_de" and estado.comeca_mais_adiante(t) and pago:
            await nucleo.abrir_pendencia(conversa, f"comeca_mais_tarde:{conversa.id}",
                                         "coordenacao", None, {
                                             "tipo": "comeca_mais_tarde",
                                             "paciente": t.get("paciente_id"),
                                             "descricao": "pagou e só pode começar a partir de "
                                                          f"{date.fromisoformat(args['valor']):%d/%m}"})
        if args["tipo"] == "comeca_a_partir_de" and estado.comeca_mais_adiante(t) and not pago:
            return {"registrado": True, "instrucao": "A data está a mais de duas semanas: "
                    "combine o dia de chamá-la perto dela com programar_retomada."}
        if horario.derrubar_lista(conversa):
            return {"registrado": True, "instrucao": "a lista que está na tela dela foi feita sem "
                    "isso e não vale mais: busque de novo com registrar_disponibilidade, nos mesmos "
                    "dias, e diga em meia frase que aquela não vale"}
        return {"registrado": True}

    async def executar_acompanhamento(self, conversa, nome: str, args: dict) -> dict | None:
        """As ferramentas próprias dos contatos; as outras seguem o caminho de sempre."""
        if nome == "registrar_nota" and \
                estado.de(conversa).get("passo") == acompanhamento.PERGUNTA_A_MAIS:
            return await acompanhamento.resposta_a_mais(conversa, args["nota"])
        if nome == "registrar_nota" and conversa.etapa == "sessenta":
            return acompanhamento.resultado(
                conversa, await acompanhamento.nota(conversa, args["nota"]))
        if nome == "pular_pergunta":
            return await acompanhamento.pular(conversa)
        if nome == "registrar_problema":
            return await acompanhamento.registrar_problema(conversa, args["descricao"],
                                                           args["atrapalha_agora"])
        if nome == "registrar_motivo_saida":
            return await acompanhamento.motivo_saida(conversa, args)
        if nome == "enviar_formulacao_antiga":
            return await acompanhamento.formulacao_antiga(conversa, args["texto"])
        if nome == "registrar_formulacao" and conversa.etapa == "sessenta":
            return await acompanhamento.nova_formulacao(conversa, args["texto"])
        if nome == "outro_assunto":
            return await acompanhamento.outro_assunto(conversa)
        return None

    async def executar_equipe(self, conversa, nome: str, args: dict) -> dict:
        await avisos.atualizar(conversa.telefone, conversa)
        if nome == "registrar_primeira_sessao":
            return await equipe.registrar_primeira_sessao(conversa, args["quando"])
        if nome == "confirmar_sessao":
            return await equipe.resposta_confirmacao(conversa, args["situacao"],
                                                     args.get("nova_data"), args.get("resumo"))
        if nome == "resolver_pendencia":
            return await equipe.resolver_pendencia(conversa, args["resumo"], args["fecha"])
        if nome == "registrar_pedido_ferias":
            return await equipe.registrar_pedido_ferias(conversa, args)
        return {"erro": f"ferramenta desconhecida: {nome}"}

    # ------------------------------------------------------------ a pendência do presencial, no painel

    async def opcoes_da_pendencia(self, conversa) -> list[tuple[str, str]]:
        return await presencial.horarios(conversa)

    async def responder_pendencia(self, conversa, chave: str, opcao: str | None,
                                  usuario: str) -> None:
        await presencial.responder(conversa, chave, opcao, usuario)

    # ------------------------------------------------------------ os atalhos do simulador

    def atalhos(self, conversa) -> list[nucleo.Atalho]:
        return atalhos.lista(conversa)

    async def usar_atalho(self, conversa, chave: str) -> None:
        await atalhos.usar(conversa, chave)

    # ------------------------------------------------------------ relógios

    async def tarefa(self, conversa, tipo: str, dados: dict) -> None:
        if tipo == "retomada_venda":
            await venda.retomada(conversa, dados)
        elif tipo == "verificar_faixa":
            await venda.responder_vaga(conversa, dados["faixa"], pagamento.comecar)
        elif tipo == "lembrete_pagamento":
            await pagamento.lembrete(conversa, dados)
        elif tipo == "espera_pagamento":
            await pagamento.espera(conversa)
        elif tipo == "olhar_pagamento":
            await pagamento.olhar_pagamento(conversa)
        elif tipo == "reconferir_pagamento":
            await pagamento.reconferir(conversa)
        elif tipo == "pagou_e_parou":
            await pagamento.pagou_e_parou(conversa, dados)
        elif tipo == "paciente_novo_sem_resposta":
            await equipe.paciente_novo_sem_resposta(conversa, dados)
        elif tipo == "sessenta":
            await acompanhamento.sessenta(conversa)
        elif tipo == "confirmar_sessao":
            await equipe.confirmar_sessao(conversa, dados)

    def tarefas_diarias(self) -> list[tuple[str, time]]:
        return [("pix_automatico", time(6)), ("pix_do_mes", time(9)),
                ("mensalidades_em_aberto", time(10)), ("filas_manha", time(10, 30)),
                ("filas_tarde", time(15)), ("sessenta_que_nao_saiu", time(10, 15))]

    async def rodar_tarefa_diaria(self, nome: str) -> None:
        if nome == "pix_automatico":
            await mensalidades.pix_automatico()
        elif nome == "pix_do_mes":
            await mensalidades.pix_do_mes()
        elif nome == "mensalidades_em_aberto":
            await mensalidades.em_aberto()
        elif nome == "sessenta_que_nao_saiu":
            await acompanhamento.sessenta_que_nao_saiu()
        elif nome.startswith("filas"):
            await faixas.limpar_reservas_vencidas()
            await estado.uma_a_uma(nome, [
                (conversa_id, faixa) for faixa, conversas in
                (await faixas.filas_que_abriram()).items() for conversa_id in conversas],
                self._avisar_vaga)

    async def _avisar_vaga(self, da_fila: tuple[int, str]) -> None:
        conversa_id, faixa = da_fila
        async with estado.conversa_por_id(conversa_id) as conversa:
            await venda.vaga_aberta(conversa, faixa)

    async def ao_apagar(self, conversa_id: int) -> None:
        await faixas.sair(conversa_id)
        await avisos.apagar_do_paciente(conversa_id)
        await resultados.soltar(conversa_id)
