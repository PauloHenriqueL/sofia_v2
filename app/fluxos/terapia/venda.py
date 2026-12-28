"""A venda da terapia do aviso até a escolha: aviso, descoberta, apresentação, decisão com as
retomadas, objeções com o banco e o pitch, opções fora da Allos e faixas (etapas 3 a 8)."""

from datetime import date, datetime, timedelta

from app.fluxos.terapia import acompanhamento, estado, faixas, presencial, resultados, variante
from app.fluxos.terapia.ferramentas import TIPOS_DE_OBJECAO
from app.fluxos.terapia.estado import enviar_com_frase, enviar_texto_fixo
from app.nucleo import api as nucleo

BOTOES_DECISAO = ["Clínica Allos", "Clínica-escola", "Opções fora da Allos"]
FAIXAS = {"R$ 200 por mês": "200", "R$ 150 por mês": "150"}
# A35: fora da janela, a vaga aberta vai pelo `vaga_fila_atualizacao`, cujo primeiro botão é
# [Confirmar vaga], no lugar do [Quero começar] do texto.
MODELO_VAGA_ABERTA = "vaga_fila_atualizacao"
QUERO_COMECAR = ("Quero começar", "Confirmar vaga")

# Nunca vão ao modelo: só saem na sequência do valor (etapa 7, filtro do banco).
SO_NO_PITCH = {"custo_de_nao_fazer"}
# Os que falam da devolução da primeira mensalidade: quem ouviu um não ouve o outro (decisão 47).
DEVOLUCAO = {"sem_fidelidade", "garantia_sem_prazo"}
MAX_ARGUMENTOS = 3
LEVAM_A_ALLOS = {"clinica_allos_opcao", "garantia_clinica_allos", "quem_pode_financia"}
# Versões que o código escolhe; o modelo só vê o nome base.
JA_FEZ = "vinculo_ja_fez_terapia"
# O estado, na apresentação: a escolha das clínicas só sai depois de [Quero ver as opções].
SEM_VER_OPCOES = (
    "Ela AINDA NÃO VIU as duas clínicas nem os valores: responda à dúvida e, no lugar da pergunta "
    "da escolha, pergunte se ela quer ver as opções e os valores (o botão é [Quero ver as opções]). "
    "Não pergunte qual das duas ela prefere. Se ela perguntar o preço, ou achar que vai ser caro, "
    "enviar_valores; o caminho do valor só vale depois")
VERSOES = {"acompanhamento_sem_60_dias", "imposto_de_renda_outra_pessoa",
           "clinica_allos_opcao_outra_pessoa", JA_FEZ, "online_funciona_sem_videos"}


def outra(t: dict, nome: str) -> str:
    return nome if estado.para_si(t) else f"{nome}_outra_pessoa"


# ---------------------------------------------------------------- relógios da venda

async def agendar_retomadas(conversa) -> None:
    """Contadas da última mensagem da pessoa: a primeira 40 min depois; a segunda (ou o lembrete
    das objeções e do caminho do valor) pela regra das 23 horas. A que já passou (a
    coordenadora pôs a conversa na etapa bem depois da última mensagem) não sai. O fluxo que usa
    a etapa pode não ter retomadas (`variante.retomadas`)."""
    if not variante.de(conversa).retomadas:
        return
    base = conversa.ultima_mensagem_pessoa or nucleo.agora()
    await nucleo.cancelar_agendamentos(conversa, "retomada_venda")
    dados = {"etapa": conversa.etapa, "base": base.isoformat()}
    primeira = base + timedelta(minutes=nucleo.valor("retomada_1_minutos"))
    if conversa.etapa == "decisao" and not estado.de(conversa).get("retomada_1_feita") \
            and primeira > nucleo.agora():
        await nucleo.agendar(conversa, primeira, "retomada_venda", {**dados, "qual": 1})
    segunda = nucleo.regra_das_23_horas(base)
    if segunda > nucleo.agora():
        await nucleo.agendar(conversa, segunda, "retomada_venda", {**dados, "qual": 2})


async def retomada(conversa, dados: dict) -> None:
    t = estado.de(conversa)
    if (conversa.etapa != dados["etapa"] or conversa.com_coordenadora or conversa.retomada_em
            or nucleo.parada_na_duvida(conversa)
            or conversa.nao_vai_seguir or t.get("lembrete_da_etapa") == conversa.etapa):
        return
    if conversa.ultima_mensagem_pessoa and \
            conversa.ultima_mensagem_pessoa.isoformat() > dados["base"]:
        await agendar_retomadas(conversa)
        return
    if dados["qual"] == 1:
        t["retomada_1_feita"] = True
        estado.salvar(conversa)
        if estado.primeiro_nome(conversa):  # o texto começa pelo nome
            await enviar_texto_fixo(conversa, "decisao.retomada_1")
        return
    t["lembrete_da_etapa"] = conversa.etapa
    t["botoes_de"] = "lembrete"
    estado.salvar(conversa)
    if conversa.etapa == "decisao":
        await enviar_com_frase(conversa, "decisao.retomada_2", "decisao.retomada_2_sem_frase")
    elif conversa.etapa == "objecoes" and not t.get("pitch_feito"):
        await enviar_com_frase(conversa, outra(t, "objecoes.lembrete"),
                               outra(t, "objecoes.lembrete_sem_frase"))
    elif conversa.etapa in ("fora", "objecoes"):
        await enviar_texto_fixo(conversa, "valor.lembrete_fechamento" if t.get("pitch_feito")
                                else "valor.lembrete_motivo")
    elif conversa.etapa == "faixas" and t.get("passo") == "faixas.pergunta":
        await enviar_texto_fixo(conversa, "valor.lembrete_faixas")


# ---------------------------------------------------------------- aviso e descoberta

async def comecar(conversa) -> None:
    """Etapa 3: o aviso da IA e a escolha."""
    await nucleo.mudar_etapa(conversa, "aviso")
    await enviar_texto_fixo(conversa, "aviso.ia")
    await enviar_texto_fixo(conversa, outra(estado.de(conversa), "aviso.escolha"))


async def escolha_do_aviso(conversa, botao: str, escrito: str | None = None) -> None:
    t = estado.de(conversa)
    if botao == "Não entendi":
        if t.get("nao_entendi"):
            return
        t["nao_entendi"] = True
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, outra(t, "aviso.nao_entendi"))
        return
    versao = nucleo.texto(variante.de(conversa).principal(conversa,
                                                          outra(t, "aviso.escolha"))).versao
    t["aviso"] = {"escolha": botao, "quando": nucleo.agora().isoformat(), "versao": versao,
                  "escrito": escrito}
    estado.salvar(conversa)
    await nucleo.registrar_evento(conversa, "aviso", {"botao": botao, "versao": versao,
                                                      "escrito": bool(escrito)})
    if botao == "Pode perguntar":
        await comecar_descoberta(conversa)
    else:
        await apresentar(conversa)


async def comecar_descoberta(conversa) -> None:
    t = estado.de(conversa)
    await nucleo.mudar_etapa(conversa, "descoberta")
    t["data_descoberta"] = nucleo.agora().date().isoformat()
    estado.salvar(conversa)
    if estado.para_si(t):
        await enviar_texto_fixo(conversa, "descoberta.nota_geral")


async def registrar_nota(conversa, nota: int, qual: str) -> None:
    t = estado.de(conversa)
    if conversa.etapa == "descoberta":
        t[f"nota_{qual}_antes"] = nota
        # Refeita depois de a pessoa dar as notas dos 60 dias, não é mais o "antes" delas.
        if "nota_geral_depois" not in t.get("sessenta", {}):
            await resultados.anotar(conversa, descoberta_em=date.fromisoformat(t["data_descoberta"]),
                                    **{f"nota_{qual}_antes": nota})
    estado.salvar(conversa)


async def registrar_formulacao(conversa, texto: str, status: str) -> dict:
    t = estado.de(conversa)
    ja_pedida = "formulacao" in t
    t["formulacao"], t["formulacao_status"] = texto, status
    estado.salvar(conversa)
    if estado.para_si(t) and not ja_pedida:
        await enviar_texto_fixo(conversa, "descoberta.nota_problema")
        return {"registrada": True}
    return {"registrada": True, "instrucao": "Agora feche a descoberta com enviar_ponte."}


async def enviar_ponte(conversa) -> None:
    t = estado.de(conversa)
    t["aviso_60_dias"] = estado.para_si(t)
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "descoberta.ponte")
    if t["aviso_60_dias"]:
        await acompanhamento.agendar_sessenta(conversa, nucleo.agora())
    await apresentar(conversa)


# ---------------------------------------------------------------- apresentação e decisão

async def apresentar(conversa) -> None:
    """Sem a pergunta das opções no fluxo que usa a etapa, a decisão vem em seguida."""
    await nucleo.mudar_etapa(conversa, "apresentacao")
    await enviar_texto_fixo(conversa, "apresentacao")
    if not await enviar_texto_fixo(conversa, "apresentacao.ver_opcoes"):
        await mostrar_decisao(conversa)


async def mostrar_decisao(conversa) -> None:
    t = estado.de(conversa)
    t["botoes_de"] = "decisao"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "decisao")
    await enviar_texto_fixo(conversa, "decisao.escolha" if nucleo.valor("frase_videos_ativa")
                            else "decisao.escolha_sem_videos")
    await agendar_retomadas(conversa)


async def opcoes_fora(conversa) -> None:
    """[Opções fora da Allos]: a frase do trabalho e a pergunta do motivo. Depois da segunda
    retomada ou do lembrete das objeções, sem a frase, que acabou de ser dita."""
    t = estado.de(conversa)
    await nucleo.mudar_etapa(conversa, "fora")
    if t.get("preco_dito") and not t.get("pitch_feito"):  # o motivo ela já disse
        await responder_preco(conversa, None)
        return
    t["pelo_botao"] = True
    if t.pop("botoes_de", None) == "lembrete":
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "fora.motivo_sem_frase")
    else:
        await enviar_com_frase(conversa, "fora.motivo", "fora.motivo_sem_frase")
    await agendar_retomadas(conversa)


# ---------------------------------------------------------------- objeções e pitch

def argumentos_para_o_modelo(conversa) -> list[str]:
    t = estado.de(conversa)
    usados = set(t.get("argumentos_usados", []))
    caminho_do_valor = conversa.etapa == "fora" or t.get("pitch_feito")
    ids = []
    for a in variante.argumentos(conversa):
        nome = a.nome
        if (nome in usados or nome in SO_NO_PITCH or nome in VERSOES or nome.endswith("_sem_e")
                or nome.startswith("custo_de_nao_fazer") or not a.disponivel
                or nome in DEVOLUCAO and usados & DEVOLUCAO):
            continue
        if nome == "escolha_pelo_que_contou" and not t.get("data_descoberta"):
            continue
        if (caminho_do_valor or conversa.etapa == "apresentacao") and nome in LEVAM_A_ALLOS:
            continue
        ids.append(nome)
    return ids


def argumentos_da_resposta(conversa) -> list[str]:
    """Os que o modelo pode pôr na resposta: os que ainda valem e, com o `vinculo`, a versão de
    quem traz nas objeções que já fez terapia e não deu certo."""
    ids = argumentos_para_o_modelo(conversa)
    return ids + [JA_FEZ] if "vinculo" in ids else ids


def versao_do_argumento(t: dict, nome: str, ja_fez: bool) -> str:
    if nome == "acompanhamento" and not t.get("aviso_60_dias"):
        return "acompanhamento_sem_60_dias"
    if nome in ("imposto_de_renda", "clinica_allos_opcao") and not estado.para_si(t):
        return f"{nome}_outra_pessoa"
    if nome == "vinculo" and ja_fez:
        return JA_FEZ
    if nome == "online_funciona" and not nucleo.valor("frase_videos_ativa"):
        return "online_funciona_sem_videos"
    return nome


def segue_outro_argumento(conversa) -> bool:
    """O argumento sai logo depois de outro, sem mensagem da pessoa no meio."""
    ultimo = estado.de(conversa).get("ultimo_argumento_em")
    return bool(ultimo) and (conversa.ultima_mensagem_pessoa is None or
                             datetime.fromisoformat(ultimo) > conversa.ultima_mensagem_pessoa)


async def mandar_argumento(conversa, nome: str, extra: dict | None = None) -> None:
    """Fora da sequência, sai a versão sem o "E" do começo, quando ela existe (D-011)."""
    t = estado.de(conversa)
    t.setdefault("argumentos_usados", []).append(nome)
    envio = nome
    if not segue_outro_argumento(conversa) and estado.existe(f"{nome}_sem_e"):
        envio = f"{nome}_sem_e"
    t["ultimo_argumento_em"] = nucleo.agora().isoformat()
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, envio, extra)
    await nucleo.registrar_evento(conversa, "argumento", {"id": nome})


async def usar_argumento(conversa, nome: str) -> dict:
    """Até três argumentos por resposta (etapa 7, "Até três argumentos no pitch")."""
    ja_fez = nome == JA_FEZ
    if ja_fez:
        nome = "vinculo"
    if nome not in argumentos_para_o_modelo(conversa):
        return {"enviado": False, "erro": "argumento já usado ou fora da lista"}
    t = estado.de(conversa)
    resposta = str(conversa.ultima_mensagem_pessoa)
    if t.get("argumentos_na_resposta", [None])[0] != resposta:
        t["argumentos_na_resposta"] = [resposta, 0]
    if t["argumentos_na_resposta"][1] >= MAX_ARGUMENTOS:
        return {"enviado": False, "erro": "já foram três argumentos nesta resposta"}
    t["argumentos_na_resposta"][1] += 1
    versao = versao_do_argumento(t, nome, ja_fez)
    if versao != nome:
        t.setdefault("argumentos_usados", []).append(nome)
    await mandar_argumento(conversa, versao)
    return {"enviado": True}


async def fechar_pitch(conversa) -> None:
    t = estado.de(conversa)
    t["botoes_de"] = "fechamento"
    estado.salvar(conversa)
    if t.get("pelo_botao"):
        await enviar_texto_fixo(conversa, "valor.fechamento")
    else:
        await enviar_com_frase(conversa, "valor.fechamento_com_frase", "valor.fechamento")
    await agendar_retomadas(conversa)


async def responder_preco(conversa, trecho: str | None) -> None:
    """Quem acha caro ou não pode pagar ouve sempre os mesmos textos prontos, um passo por mensagem
    dela (decisão 47): a devolução e a escolha; depois, a sequência do valor; depois, as faixas. O
    primeiro passo não sai para quem já ouviu a devolução nem para quem veio pelo botão. `trecho`:
    como o que a trouxe aparece na vida dela, para quem conversou na descoberta."""
    t = estado.de(conversa)
    if t.get("valor_respondido_a") == str(conversa.ultima_mensagem_pessoa):
        return
    t["valor_respondido_a"] = str(conversa.ultima_mensagem_pessoa)
    if t.get("pitch_feito"):
        await perguntar_faixas(conversa)
        return
    if not (t.get("pelo_botao") or DEVOLUCAO & set(t.get("argumentos_usados", []))):
        t["preco_dito"] = True
        await nucleo.mudar_etapa(conversa, "objecoes")
        await mandar_argumento(conversa, "sem_fidelidade")
        await enviar_texto_fixo(conversa, "valor.escolha")
        await agendar_retomadas(conversa)
        return
    t["pitch_feito"] = True
    await nucleo.mudar_etapa(conversa, "objecoes")
    sem_descoberta = not t.get("data_descoberta") or not trecho
    nome = "custo_de_nao_fazer" + ("_sem_descoberta" if sem_descoberta else "")
    if not estado.para_si(t):
        nome += "_outra_pessoa"
    await mandar_argumento(conversa, nome, None if sem_descoberta else {"o que ela contou": trecho})
    if "tabela_honorarios" not in t.get("argumentos_usados", []):
        await mandar_argumento(conversa, "tabela_honorarios")
    await fechar_pitch(conversa)


def botoes_da_escolha(conversa) -> str:
    """O texto cujos botões vão com a pergunta do modelo: os do aviso; os da apresentação; nas
    faixas, os da mensagem em que ela parou; nas outras, os da decisão ou, depois do pitch, os do
    fechamento."""
    t = estado.de(conversa)
    v = variante.de(conversa)
    if conversa.etapa == "aviso":
        return v.principal(conversa, outra(t, "aviso.escolha"))
    if conversa.etapa == "apresentacao":
        return "apresentacao.ver_opcoes"
    if conversa.etapa in ("faixas", "fila"):
        return estado.texto_do_passo(t)
    return "valor.fechamento" if t.get("pitch_feito") else v.principal(conversa, "decisao.escolha")


async def registrar_objecao(conversa, tipo: str, resumo: str | None, trecho: str | None = None,
                            outra_coisa: bool = False) -> dict:
    """O resultado diz ao modelo e ao núcleo com que argumentos responder: os que ainda valem no
    grupo da objeção (os grupos do banco têm o número dela na lista). O preço se responde aqui, só
    com textos prontos (`responder_preco`), e o turno acaba, a não ser que a mensagem traga
    `outra_coisa`. Onde o preço não tem esse caminho (a apresentação, parceiros), quem responde é o
    modelo."""
    if conversa.etapa in ("decisao", "fora"):
        await nucleo.mudar_etapa(conversa, "objecoes")
    await nucleo.registrar_evento(conversa, "objecao", {"tipo": tipo, "resumo": resumo})
    estado.de(conversa)["duvida_de"] = str(conversa.ultima_mensagem_pessoa)
    estado.salvar(conversa)
    await agendar_retomadas(conversa)
    if tipo == "preco" and conversa.etapa == "objecoes" and variante.de(conversa).retomadas:
        await responder_preco(conversa, trecho)
        return {"registrado": True, "instrucao": "os textos prontos do preço já saíram, com a "
                "pergunta e os botões: trate só do resto da mensagem dela, com a ferramenta do pedido ou "
                "em uma frase"} if outra_coisa else {nucleo.ENCERRA: True}
    grupo = variante.de(conversa).grupo_da_objecao(tipo, TIPOS_DE_OBJECAO)
    return {"registrado": True, "responda_com": [] if tipo == "preco" else [
        n for n in argumentos_da_resposta(conversa) if nucleo.texto(n).grupo.startswith(grupo)]}


async def mensagem_preco(conversa) -> None:
    """A pessoa pergunta o preço na identificação, no aviso ou na descoberta: a conversa segue na
    etapa. Na apresentação, a versão de lá e a decisão."""
    if conversa.etapa == "apresentacao":
        await enviar_valores(conversa)
    else:
        await enviar_texto_fixo(conversa, "preco.antes_da_apresentacao")


async def enviar_valores(conversa) -> None:
    """Durante a apresentação, o preço e logo a decisão; depois, os valores que a pessoa viu."""
    t = estado.de(conversa)
    if conversa.etapa == "apresentacao":
        await enviar_texto_fixo(conversa, "preco.na_apresentacao")
        await mostrar_decisao(conversa)
    elif t.get("faixa") in estado.FAIXAS:
        await enviar_texto_fixo(conversa, "preco.valores_faixa",
                                {"faixa": estado.valor_da_escolha(t),
                                 "sessão da faixa": estado.sessao_da_escolha(t)})
    else:
        await enviar_texto_fixo(conversa, "preco.valores")


# ---------------------------------------------------------------- faixas

async def perguntar_faixas(conversa) -> None:
    t = estado.de(conversa)
    t["passo"] = "faixas.pergunta"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "faixas")
    await enviar_texto_fixo(conversa, "faixas.pergunta")
    await agendar_retomadas(conversa)


async def escolher_valor(conversa, clinica: str, faixa: str | None) -> None:
    """A clínica e a faixa. Quando mudam, caem a conferência da vaga e o horário achado na sede."""
    t = estado.de(conversa)
    if (t.get("clinica"), t.get("faixa")) != (clinica, faixa):
        await nucleo.cancelar_agendamentos(conversa, "verificar_faixa")
        await presencial.refazer(conversa)
    t["clinica"], t["faixa"] = clinica, faixa
    estado.salvar(conversa)


async def escolher_faixa(conversa, faixa: str) -> bool:
    """R$ 200 ou R$ 150: `faixas.verificando`, e a resposta depois do tempo do painel. Quem só
    pode começar mais adiante passa antes ao modelo (False), sem conferir a vaga. Quem pede de novo a
    mesma faixa espera a conferência que já corre."""
    t = estado.de(conversa)
    if (t.get("faixa"), t.get("passo")) == (faixa, "faixas.verificando") \
            and t.get("resposta_da_vaga", "") > nucleo.agora().isoformat():
        await enviar_texto_fixo(conversa, "faixas.verificando")
        return True
    await escolher_valor(conversa, "escola", faixa)
    if await estado.desviar_para_depois(conversa):
        return False
    quando = nucleo.agora() + timedelta(minutes=nucleo.valor("verificacao_faixa_minutos"))
    if conversa.etapa in presencial.DEPOIS_DA_CLINICA:  # a reserva venceu: daqui, valem os botões das faixas
        await nucleo.mudar_etapa(conversa, "faixas")
    t["passo"], t["resposta_da_vaga"] = "faixas.verificando", quando.isoformat()
    estado.salvar(conversa)
    await nucleo.cancelar_agendamentos(conversa, "retomada_venda")
    await enviar_texto_fixo(conversa, "faixas.verificando")
    await nucleo.cancelar_agendamentos(conversa, "verificar_faixa")
    await nucleo.agendar(conversa, quando, "verificar_faixa", {"faixa": faixa})
    return True


async def responder_vaga(conversa, faixa: str, comecar_pagamento) -> None:
    t = estado.de(conversa)
    if await faixas.tem_vaga(faixa, nucleo.numero_de_teste(conversa.telefone)):
        t["reserva_ate"] = (await faixas.entrar(conversa.id, faixa, "reserva")).isoformat()
        t["passo"] = None
        estado.salvar(conversa)
        await enviar_texto_fixo(conversa, "faixas.tem_vaga", {"faixa": estado.valor_da_escolha(t)})
        await comecar_pagamento(conversa)
        return
    await faixas.entrar(conversa.id, faixa, "fila")
    t["passo"] = "faixas.sem_vaga"
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "faixas.sem_vaga", {"faixa": estado.valor_da_escolha(t)})


async def fico_na_fila(conversa) -> None:
    t = estado.de(conversa)
    t["passo"] = "faixas.fila"
    estado.salvar(conversa)
    await nucleo.mudar_etapa(conversa, "fila")
    await enviar_texto_fixo(conversa, "faixas.fico_na_fila")


async def sem_fila(conversa, comecar_pagamento) -> bool:
    """[R$ 250, sem fila]: sai da fila e paga o valor normal da clínica-escola."""
    t = estado.de(conversa)
    await faixas.sair(conversa.id)
    t["passo"] = None
    await escolher_valor(conversa, "escola", None)
    return await comecar_pagamento(conversa)


async def vaga_aberta(conversa, faixa: str) -> None:
    """A vaga abriu para a fila inteira: a reserva vai até as 21h do dia seguinte. Com a janela
    fechada, só pelo modelo da Meta; sem o modelo aprovado (decisão 17), a pessoa fica na fila."""
    t = estado.de(conversa)
    marc = {"faixa": estado.valor_da_escolha(t)}
    if estado.janela_aberta(conversa):
        await enviar_texto_fixo(conversa, "faixas.vaga_aberta", marc)
    elif not await nucleo.enviar_modelo_meta(
            conversa.telefone, MODELO_VAGA_ABERTA,
            [estado.primeiro_nome(conversa), str(marc["faixa"])]):
        await nucleo.abrir_pendencia(conversa, f"vaga_aberta:{conversa.id}:{faixa}",
                                     "coordenacao", None, {
                                         "tipo": "vaga_aberta",
                                         "descricao": f"abriu vaga na faixa de R$ {faixa} para "
                                                      "quem está na fila, com a janela fechada"})
        return
    t["reserva_ate"] = (await faixas.entrar(conversa.id, faixa, "reserva")).isoformat()
    t["passo"] = "faixas.vaga_aberta"
    estado.salvar(conversa)


async def resposta_vaga_aberta(conversa, botao: str, comecar_pagamento) -> bool:
    t = estado.de(conversa)
    if botao in QUERO_COMECAR:
        t["passo"] = None
        estado.salvar(conversa)
        return await comecar_pagamento(conversa)
    await faixas.sair(conversa.id)
    t["passo"] = None
    estado.salvar(conversa)
    await acompanhamento.depois_da_espera(conversa, nucleo.agora())
    await enviar_texto_fixo(conversa, "faixas.vaga_aberta_agora_nao" if botao == "Agora não dá"
                            else "faixas.vaga_aberta_nao_preciso")
    return True
