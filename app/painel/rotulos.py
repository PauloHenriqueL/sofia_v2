"""Rótulos do próprio painel e a arrumação dos dados do núcleo para as telas. Nenhum texto da
Sofia mora aqui: só os nomes que a equipe lê no painel."""

from datetime import date, datetime
from zoneinfo import ZoneInfo

from app.nucleo.api import agora

FUSO = ZoneInfo("America/Sao_Paulo")

MODOS = {"venda": "Venda", "paciente": "Paciente", "equipe": "Equipe"}

FLUXOS = {"terapia": "Terapia", "neuro": "Avaliação neuropsicológica", "parceiros": "Parceiros"}

ETAPAS = {
    "identificacao": "Identificação",
    "qual_atendimento": "Qual atendimento",
    "aviso": "Aviso",
    "descoberta": "Descoberta",
    "apresentacao": "Apresentação",
    "decisao": "Decisão",
    "objecoes": "Objeções",
    "fora": "Fora da Allos",
    "faixas": "Faixas de valor",
    "fila": "Fila da faixa",
    "pagamento": "Pagamento",
    "dados": "Dados",
    "horario": "Horário",
    "marcado": "Horário marcado",
    "pos_sessao": "Depois da primeira sessão",
    "sessenta": "Contato dos 60 dias",
    "em_terapia": "Em terapia",
    "neuro": "Avaliação neuropsicológica",
    "parceiros": "Parceiros",
}

O_QUE_FAZ = {
    "identificacao": "Entende o que a pessoa procura e leva ao fluxo certo.",
    "aviso": "Avisa que é uma IA e pergunta se a pessoa topa algumas perguntas ou prefere ir direto ao horário.",
    "descoberta": "Entende o que trouxe a pessoa, com as notas e a formulação do problema.",
    "apresentacao": "Apresenta a Allos e a nota do Google e pergunta se a pessoa quer ver as opções.",
    "decisao": "Mostra as duas clínicas, com os valores, para a pessoa escolher.",
    "objecoes": "Responde dúvidas e resistências com os Fatos da Allos e os argumentos.",
    "fora": "Diz que ajuda a achar a melhor opção, mesmo fora da Allos, e pergunta o motivo.",
    "faixas": "Pergunta qual valor cabe, entre as faixas, e confere se há vaga.",
    "pagamento": "Diz o valor, pergunta a forma de pagamento e manda o link.",
    "dados": "Pede o nome e a idade de quem vai fazer a terapia (e o responsável, se for menor).",
    "horario": "Pergunta a disponibilidade e oferece até três horários livres.",
    "neuro": "Explica a avaliação, tira dúvidas e convida para o encontro de apresentação com a diretora.",
    "parceiros": "Confirma o vínculo com a instituição parceira e apresenta o benefício.",
}

JANELA_FECHADA = {
    "mensagem": "Não foi enviada: a pessoa não escreve há mais de 24 horas, e o WhatsApp só deixa "
                "responder dentro dessa janela.",
    "etapa": "A Sofia não foi posta na etapa: a pessoa não escreve há mais de 24 horas, e o WhatsApp só "
             "deixa a Sofia escrever dentro dessa janela. Nada mudou na conversa.",
}

MOTIVOS = {
    "crise": "Crise",
    "pedido_humano": "Pediu uma pessoa",
    "nao_e_paciente": "Não procura atendimento",
    "outro": "Precisa da coordenadora",
    "duvida": "Dúvida da pessoa",
    "pagamento_nao_aparece": "Pagamento não aparece",
    "audio": "Áudio que não abriu",
    "anexo": "Arquivo",
    "falha": "Falha da Sofia",
    "devolucao": "Devolução",
    "risco": "Paciente em risco",
    "problema": "Problema no atendimento",
    "pagou_e_nao_terminou": "Pagou e não terminou",
    "confirmar_sessao": "Primeira sessão não resolvida",
    "nao_posso_atender": "Terapeuta não pode atender",
    "troca": "Troca de terapeuta",
    "horario": "Horário em três buscas",
    "neuro_reuniao": "Encontro da neuro",
    "neuro_voltou": "Voltou a perguntar da neuro",
    "assumida": "Assumida no painel",
}

QUEM = {"coordenadora": "Coordenadora", "coordenacao": "Coordenação", "terapeuta": "Terapeuta",
        "supervisor": "Supervisão", "encarregado": "Encarregado de dados", "equipe": "Equipe"}

TIPOS_MENSAGEM = {"audio": "áudio", "imagem": "imagem", "documento": "arquivo", "reacao": "reação",
                  "outro": "mensagem sem texto"}

TIPOS_TEXTO = {"texto": "Texto fixo", "argumento": "Argumento", "motivo": "Motivo do chamado", "prompt": "Prompt", "fatos": "Fatos da Allos", "novo": "Texto criado pela equipe"}

GRUPOS_PENDENCIA = {
    "Chamados da coordenadora": ("chamado_coordenadora",),
    "Presencial": ("presencial",),
    "Quem pagou e só pode começar mais tarde": ("comeca_mais_tarde",),
    "Pedidos de férias": ("pedido_ferias",),
    "Pendências da Sofia": (),
}

PERIODOS = {7: "7 dias", 30: "30 dias", 90: "90 dias", 365: "1 ano"}

_MESES = ["jan", "fev", "mar", "abr", "mai", "jun", "jul", "ago", "set", "out", "nov", "dez"]


# ---------------------------------------------------------------- filtros

def _sp(momento: datetime) -> datetime:
    return momento.astimezone(FUSO)


def telefone(numero: str | None) -> str:
    n = numero or ""
    if len(n) in (12, 13) and n.startswith("55"):
        return f"({n[2:4]}) {n[4:-4]}-{n[-4:]}"
    return n


def quando(momento: datetime | None) -> str:
    if not momento:
        return "—"
    m, hoje = _sp(momento), agora().date()
    hora = m.strftime("%H:%M")
    if m.date() == hoje:
        return f"hoje, {hora}"
    if (hoje - m.date()).days == 1:
        return f"ontem, {hora}"
    ano = "" if m.year == hoje.year else f" de {m.year}"
    return f"{m.day} {_MESES[m.month - 1]}{ano}, {hora}"


def dia(momento: datetime | None) -> str:
    if not momento:
        return ""
    d, hoje = _sp(momento).date(), agora().date()
    if d == hoje:
        return "Hoje"
    if (hoje - d).days == 1:
        return "Ontem"
    return f"{d.day} de {_MESES[d.month - 1]}" + ("" if d.year == hoje.year else f" de {d.year}")


def hora(momento: datetime | None) -> str:
    return _sp(momento).strftime("%H:%M") if momento else ""


def valor_legivel(v) -> str:
    if isinstance(v, bool):
        return "sim" if v else "não"
    if isinstance(v, datetime):
        return quando(v)
    if isinstance(v, date):
        return v.strftime("%d/%m/%Y")
    if isinstance(v, list):
        return ", ".join(valor_legivel(x) for x in v) or "—"
    if isinstance(v, dict):
        return "; ".join(f"{_nome_do_campo(k).lower()}: {valor_legivel(x)}" for k, x in v.items()) or "—"
    return "—" if v is None or v == "" else str(v)


CAMPOS = {
    "duvida": "Dúvida com a coordenadora", "clinica": "Clínica", "objecoes": "Objeções", "argumentos_usados": "Argumentos usados",
    "preferencias": "Preferências", "terapia_anterior": "Terapia anterior", "obrigatorio": "Obrigatório",
    "comeca_a_partir_de": "Começa a partir de", "horario": "Horário", "reserva_ate": "Reserva até",
    "aviso_60_dias": "Avisado dos 60 dias", "formulacao": "Formulação", "condicao": "Condição",
    "situacao_hamilton": "Situação no Hamilton", "passa": "Passa a conversa", "pedido": "Pedido", "nivel": "Nível", "inicio": "Início", "ate": "Até",
    "nucleo": "Núcleo", "terapia": "Terapia", "neuro": "Neuro", "parceiros": "Parceiros",
}


def _nome_do_campo(chave: str) -> str:
    if chave in CAMPOS:
        return CAMPOS[chave]
    texto = str(chave).replace("_", " ").strip()
    return texto[:1].upper() + texto[1:]


def legivel(dados: dict | None, sem: tuple | list = ()) -> list[tuple[str, str]]:
    return [(_nome_do_campo(k), valor_legivel(v)) for k, v in (dados or {}).items()
            if k not in sem and v not in (None, "", [], {})]


def fluxo(conversa) -> str:
    return FLUXOS.get(conversa.fluxo, conversa.fluxo) if conversa.fluxo else "A definir"


def _nome_da_etapa(etapa: str | None) -> str:
    return ETAPAS.get(etapa, _nome_do_campo(etapa)) if etapa else ETAPAS["identificacao"]


def etapa(conversa) -> str:
    """Sem fluxo, a conversa está na identificação; com fluxo e sem etapa (paciente, equipe), não há
    etapa do roteiro."""
    if not conversa.etapa and conversa.fluxo:
        return "—"
    return _nome_da_etapa(conversa.etapa)


def etapa_trocada(conversa) -> str | None:
    """O aviso depois de pôr a Sofia numa etapa, pelo estado em que a conversa ficou: se a abertura
    da etapa devolveu a conversa à coordenadora, não há aviso (a faixa de situação explica)."""
    if conversa.com_coordenadora or conversa.assumida_por:
        return None
    if not conversa.fluxo:
        return "A Sofia volta pela identificação quando a pessoa escrever."
    return f"A Sofia retomou em {etapa(conversa)}."


FILTROS = {"telefone": telefone, "quando": quando, "dia": dia, "hora": hora, "legivel": legivel,
           "fluxo": fluxo, "etapa": etapa}


# ---------------------------------------------------------------- conversa

def destinos(lista) -> list[tuple[str, list[tuple]]]:
    """Os destinos do núcleo agrupados por fluxo, cada um com o nome e o que a Sofia faz ali."""
    grupos: dict[str, list] = {}
    for d in lista:
        titulo = FLUXOS.get(d.fluxo, d.fluxo) if d.fluxo else ETAPAS["identificacao"]
        chave = d.etapa or "identificacao"
        grupos.setdefault(titulo, []).append((d, _nome_da_etapa(d.etapa), O_QUE_FAZ.get(chave)))
    return list(grupos.items())


def estado(conversa) -> dict:
    """O card do estado: as colunas do núcleo e os campos de cada fluxo."""
    nucleo = [
        ("Nome", valor_legivel(conversa.nome)),
        ("Nome no WhatsApp", valor_legivel(conversa.nome_perfil)),
        ("Modo", MODOS.get(conversa.modo, conversa.modo)),
        ("Fluxo", fluxo(conversa)),
        ("Etapa", etapa(conversa)),
        ("Origem", valor_legivel(conversa.origem)),
        ("Última mensagem da pessoa", quando(conversa.ultima_mensagem_pessoa)),
        ("Com a coordenadora", MOTIVOS.get(conversa.motivo_coordenadora, conversa.motivo_coordenadora or "sim")
         if conversa.com_coordenadora else "não"),
        ("Lembrete da etapa", "enviado" if conversa.lembrete_enviado else "não enviado"),
        ("Retomada combinada", quando(conversa.retomada_em) if conversa.retomada_em else "—"),
        ("Disse que não vai seguir", quando(conversa.nao_vai_seguir) if conversa.nao_vai_seguir else "não"),
        ("Pediu para apagar", valor_legivel(conversa.apagar)),
        ("Fichas no Hamilton", str(len(conversa.fichas or []))),
    ]
    fluxos = [(_nome_do_campo(nome), legivel(campos if isinstance(campos, dict) else {"valor": campos}))
              for nome, campos in (conversa.estado or {}).items()]
    return {"estado_nucleo": nucleo, "estado_fluxos": fluxos}


def duvida_aberta(p) -> bool:
    """A dúvida que a coordenadora responde no painel sem a Sofia parar."""
    return bool(p.aberta and p.conversa_id and p.dados.get("motivo") == "duvida")


def grupo_da_pendencia(p) -> str:
    for titulo, tipos in GRUPOS_PENDENCIA.items():
        if p.tipo in tipos:
            return titulo
    return "Pendências da Sofia"


CRIADOS_PELA_EQUIPE = "Criados pela equipe"
DONOS = {"nucleo": "Núcleo", "terapia": "Terapia", "neuro": "Neuro", "parceiros": "Parceiros"}


def grupo_do_texto(t) -> str:
    if t.tipo == "novo":
        return CRIADOS_PELA_EQUIPE
    if t.tipo == "prompt":
        dono = t.nome.split("/")[0]
        return f"Prompts · {DONOS.get(dono, dono)}"
    if t.tipo == "argumento":
        return "Banco de argumentos"
    if t.tipo == "fatos":
        return "Fatos da Allos"
    dono = t.arquivo.split("/")[-2]
    if t.tipo == "motivo":
        return f"Motivos do chamado · {DONOS.get(dono, dono)}"
    return f"Textos fixos · {DONOS.get(dono, dono)}"


# ---------------------------------------------------------------- configuração

ROTULOS = {
    "horario_envio_inicio": ("Começa às", "hora"),
    "horario_envio_fim": ("Termina às", "hora"),
    "lembrete_horas": ("Lembrete da etapa", "horas"),
    "retomada_1_minutos": ("Primeira retomada", "minutos"),
    "verificacao_faixa_minutos": ("Resposta da vaga na faixa", "minutos"),
    "reconferencia_pagamento_minutos": ("Nova conferência do pagamento", "minutos"),
    "pedido_dados_dias": ("Resposta a pedido sobre os dados", "dias"),
    "paciente_novo_horas": ("Terapeuta tocar no aviso de paciente novo", "horas"),
    "confirmacao_depois_da_sessao_horas": ("Confirmação depois da sessão", "horas"),
    "confirmacao_terapeuta_horas": ("Confirmação pelo terapeuta", "horas"),
    "confirmacao_supervisor_dias": ("Confirmação pela supervisão", "dias"),
    "mensalidade_em_aberto_dias": ("Aviso de mensalidade em aberto", "dias depois do vencimento"),
    "valor_visto_dias": ("Validade do valor que a pessoa viu", "dias"),
    "contato_sessenta_dias": ("Contato de acompanhamento", "dias"),
    "comeca_mais_tarde_dias": ("Adiar a cobrança quando começa depois de", "dias"),
    "ligacao_devolucao_dias": ("Ligação depois da devolução", "dias; vazio = sem prazo"),
    "checagem_openai_minutos": ("Checagem da OpenAI", "minutos"),
    "link_detalhes": ("Página de detalhes dos dados", None),
    "link_google": ("Google: deixar avaliação", None),
    "link_google_notas": ("Google: página com as notas", None),
    "link_tabela_honorarios": ("Tabela de honorários", None),
    "link_crp": ("Consulta do CRP", None),
    "link_playlist": ("Playlist de atendimentos simulados", None),
    "contato_coordenadora_neuro": ("WhatsApp da coordenadora da neuro", None),
    "frase_google_ativa": ("Frase do Google", None),
    "frase_videos_ativa": ("Frase dos vídeos", None),
    "frase_fila_ativa": ("Frase da fila (“costuma andar bem rápido”)", None),
    "parceiros_no_ar": ("Fluxo de parceiros no ar", None),
    "neuro_no_ar": ("Fluxo da neuro no ar", None),
    "numeros_teste": ("Números de teste", "um por linha, só dígitos com 55"),
    "terapeuta_teste": ("Terapeuta de teste", "id no Hamilton"),
    "sinais_crise": ("Sinais de crise", "uma expressão por linha"),
    "destino_estagio": ("Estágio e formação", None),
    "destino_parceria": ("Parceria", None),
    "destino_fornecedor": ("Fornecedor", None),
    "destino_imprensa": ("Imprensa", None),
    "modelos_aprovados": ("Modelos da Meta aprovados", "um por linha"),
    "idioma_modelos": ("Idioma dos modelos da Meta", None),
    "botao_lista": ("Botão das mensagens de lista", "até 20 caracteres"),
}

AJUDAS = {
    "numeros_teste": ("Conversa de número de teste só marca com a terapeuta de teste. Com o modo "
                      "lista ligado, só estes números falam com a Sofia nova."),
    "sinais_crise": "Mensagem com uma destas expressões tem o mesmo efeito da crise.",
    "frase_fila_ativa": "Desligada, a mensagem da fila sai sem a frase.",
    "parceiros_no_ar": ("Desligado, só o simulador e os números de teste entram no fluxo; as outras "
                        "pessoas vão para a coordenadora."),
    "neuro_no_ar": ("Desligado, só o simulador e os números de teste entram no fluxo; as outras "
                    "pessoas vão para a coordenadora da clínica."),
    "modelos_aprovados": "O que depende de um modelo fora desta lista não sai.",
}

GRUPOS = [
    ("Horário de envio", "relogio", "Mensagens que a Sofia inicia só saem neste horário (menos crise e risco).",
     lambda c: c.startswith("horario_envio")),
    ("Prazos", "historico", None, lambda c: c.endswith(("_horas", "_minutos", "_dias"))),
    ("Links e contatos", "seta", None, lambda c: c.startswith(("link_", "contato_"))),
    ("Frases", "textos", "Liga e desliga trechos que as mensagens podem ter.", lambda c: c.startswith("frase_")),
    ("Quem não procura atendimento", "conversas", "Um link ou um contato. Vazio: a coordenadora.",
     lambda c: c.startswith("destino_")),
    ("Testes", "simulador", None, lambda c: c in ("numeros_teste", "terapeuta_teste")),
    ("Crise", "alerta", None, lambda c: c == "sinais_crise"),
    ("Outros", "configuracao", None, lambda c: True),
]

PRECOS = {"clinica_allos": "Clínica Allos", "clinica_escola": "Clínica-escola",
          "faixa_1": "Primeira faixa", "faixa_2": "Segunda faixa", "faixa_3": "Faixa das indicações"}


def rotulo(chave: str) -> str:
    return ROTULOS.get(chave, (_nome_do_campo(chave), None))[0]


def _tipo(chave: str, semente) -> str:
    if isinstance(semente, bool):
        return "interruptor"
    if isinstance(semente, list):
        return "lista"
    if semente is None or isinstance(semente, int):
        return "numero"
    return "link" if chave.startswith("link_") else "texto"


def converter(semente, bruto):
    """O que veio do formulário no tipo do valor (interruptor desmarcado não vem)."""
    if isinstance(semente, bool):
        return bruto is not None
    texto = str(bruto or "").replace("\r\n", "\n").strip()
    if isinstance(semente, list):
        return [linha.strip() for linha in texto.split("\n") if linha.strip()]
    if semente is None or isinstance(semente, int):
        return int(texto) if texto else None
    return texto


def configuracao(valores: list[dict]) -> dict:
    por_chave = {}
    for v in valores:
        rot, unidade = ROTULOS.get(v["chave"], (_nome_do_campo(v["chave"]), None))
        por_chave[v["chave"]] = {**v, "rotulo": rot, "unidade": unidade, "ajuda": AJUDAS.get(v["chave"]),
                                 "tipo": _tipo(v["chave"], v["semente"])}
    precos, usados = [], set()
    for chave in por_chave:
        if not chave.startswith("sessao_"):
            continue
        nome = chave.removeprefix("sessao_")
        mensal = por_chave.get(f"mensalidade_{nome}") or por_chave.get(f"teto_{nome}")
        if mensal:
            precos.append({"rotulo": PRECOS.get(nome, _nome_do_campo(nome)), "mensal": mensal,
                           "sessao": por_chave[chave],
                           "rotulo_mensal": "Teto por mês" if mensal["chave"].startswith("teto_") else "Por mês"})
            usados |= {mensal["chave"], chave}
    grupos = []
    restantes = [c for c in por_chave if c not in usados]
    for titulo, icone, ajuda, pertence in GRUPOS:
        chaves = [c for c in restantes if pertence(c)]
        restantes = [c for c in restantes if c not in chaves]
        if chaves:
            itens = [por_chave[c] for c in chaves]
            grupos.append({"titulo": titulo, "icone": icone, "ajuda": ajuda, "valores": itens,
                           "campos": ",".join(chaves),
                           "so_interruptores": all(i["tipo"] == "interruptor" for i in itens)})
    return {"precos": precos, "precos_campos": ",".join(sorted(usados)), "grupos": grupos}


# ---------------------------------------------------------------- funil

def funil(linhas: list[dict]) -> dict:
    """As linhas do núcleo ({fluxo, etapa, conversas}) por fluxo, na ordem em que vieram."""
    fluxos: dict[str, list] = {}
    for linha in linhas:
        fluxos.setdefault(linha["fluxo"] or "sem fluxo", []).append(linha)
    blocos = []
    for nome, etapas in fluxos.items():
        maior = max((e["conversas"] for e in etapas), default=0) or 1
        blocos.append({"fluxo": _nome_do_campo(nome), "etapas": [{**e, "largura": round(100 * e["conversas"] / maior)} for e in etapas]})
    return {"fluxos": blocos, "periodos": PERIODOS}


def etapas_de_texto(chaves: list[str]) -> list[tuple[str, list[tuple[str, str, str | None]]]]:
    """As etapas de um texto novo agrupadas por fluxo, como os destinos: chave, nome e o que a
    Sofia faz ali."""
    grupos: dict[str, list] = {}
    for chave in chaves:
        fluxo_, _, nome = chave.rpartition("/")
        titulo = FLUXOS.get(fluxo_, fluxo_) if fluxo_ else ETAPAS["identificacao"]
        grupos.setdefault(titulo, []).append((chave, _nome_da_etapa(nome), O_QUE_FAZ.get(nome)))
    return list(grupos.items())


def prompt_da_fala(m) -> str | None:
    """O prompt mais específico que o modelo tinha quando escreveu a fala (o último da lista)."""
    return (m.dados or {}).get("prompts", [None])[-1] \
        if m.autor == "sofia" and not m.texto_fixo else None
