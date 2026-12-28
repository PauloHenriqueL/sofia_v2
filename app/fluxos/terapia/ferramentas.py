"""As ferramentas que o modelo pode chamar em cada etapa da terapia (`regras/implementacao/
contratos.md`, seção 2; ficha da terapia, item 5). As gerais do núcleo são postas pelo núcleo."""

from app.fluxos.terapia.fora import FACULDADES


def _f(nome: str, descricao: str, propriedades: dict | None = None,
       obrigatorios: list[str] | None = None) -> dict:
    return {"name": nome, "description": descricao,
            "parameters": {"type": "object", "properties": propriedades or {},
                           "required": obrigatorios or []}}


HORA = {"pattern": "^([01][0-9]|2[0-3]):[0-5][0-9]$"}


def _texto(descricao: str) -> dict:
    return {"type": "string", "description": descricao}


def como_botao(botoes: list[str]) -> dict:
    return _f("como_botao", "Faz o que o toque no botão faria.",
              {"botao": {"type": "string", "enum": botoes},
               "escrito": _texto("o que ela escreveu no lugar do toque")}, ["botao", "escrito"])


OFERECER_ESCOLHA = _f("oferecer_escolha",
                      "Envia uma pergunta curta sua com os botões do passo pendente.",
                      {"texto": _texto("a pergunta")}, ["texto"])
ENVIAR_VALORES = _f("enviar_valores", "Envia o texto pronto com os valores que a pessoa viu.")
ENVIAR_MENSAGEM_PRECO = _f("enviar_mensagem_preco", "Envia a mensagem pronta de preço.")
REGISTRAR_CONDICAO = _f(
    "registrar_condicao",
    "Registra uma condição prática (período do dia, gênero ou abordagem de quem "
    "atende, a cidade onde a pessoa está), dizendo se é obrigatória ou só preferência; ou a "
    "data a partir da qual ela pode começar.",
    {"tipo": {"type": "string",
              "enum": ["periodo", "genero", "abordagem", "cidade", "outra",
                       "comeca_a_partir_de"]},
     "valor": _texto("a condição; para gênero, 'M' ou 'F'; para a data, AAAA-MM-DD"),
     "obrigatorio": {"type": "boolean", "description": "verdadeiro só se ela não aceita de outro "
                                                       "jeito (\"só com mulher\"); \"prefiro\" é "
                                                       "falso"}},
    ["tipo", "valor"])

REGISTRAR_DESCOBERTA = _f(
    "registrar_descoberta",
    "Atualiza o registro da descoberta, curto e sem rótulo clínico.",
    {"motivo": _texto("o que a trouxe agora"),
     "terapia_anterior": _texto("se já fez, o que funcionou e o que não"),
     "obrigatorio": _texto("o que ela faz questão, inclusive restrições práticas"),
     "comeca_a_partir_de": _texto("AAAA-MM-DD, quando só pode começar mais adiante"),
     "preferencias": _texto("o que seria bom"),
     "paciente": _texto("quando fala por outra pessoa: quem é, a idade e se sabe e topa"),
     "sinais": _texto("pressa, preço perguntado, só pelo horário, outro serviço")})
REGISTRAR_NOTA = _f("registrar_nota", "Registra uma nota de 1 a 10 escrita pela pessoa.",
                    {"nota": {"type": "integer", "minimum": 1, "maximum": 10},
                     "qual": {"type": "string", "enum": ["geral", "problema"]}},
                    ["nota", "qual"])
CONFIRMAR_FORMULACAO = _f("confirmar_formulacao",
                          "Envia a formulação com os botões É isso e Não é bem isso.",
                          {"texto": _texto("a formulação")}, ["texto"])
REGISTRAR_FORMULACAO = _f("registrar_formulacao",
                          "Registra a formulação confirmada por escrito ou as palavras dela.",
                          {"texto": _texto("a formulação"),
                           "status": {"type": "string",
                                      "enum": ["confirmada_de_primeira", "confirmada_na_segunda",
                                               "palavras_da_pessoa"]}},
                          ["texto", "status"])
ENVIAR_PONTE = _f("enviar_ponte", "Fecha a descoberta: o sistema manda a ponte e a apresentação.")

# Na ordem da lista das objeções da especificação (etapa 7), que é a dos grupos do banco.
TIPOS_DE_OBJECAO = [
    "preco", "pagar_antes", "quem_atende", "clinica_allos", "online", "vou_pensar",
    "funciona_para_mim", "confianca_crp", "horario_compromisso", "plano_reembolso_nota",
    "sigilo_dados_ia", "abordagem", "outra"]
REGISTRAR_OBJECAO = _f(
    "registrar_objecao", "Registra o tipo da objeção.",
    {"tipo": {"type": "string", "enum": TIPOS_DE_OBJECAO},
     "resumo": _texto("em 'outra', um resumo curto, sem nada do que ela contou sobre si")},
    ["tipo"])


# Onde o preço se responde com os textos prontos (decisão 47).
REGISTRAR_OBJECAO_E_PRECO = _f(
    "registrar_objecao", "Registra o tipo da objeção. Em `preco`, o sistema responde sozinho, com os "
    "textos prontos. Risco de vida e pedido de falar com uma pessoa vêm antes: nesses casos, não "
    "registre, use a ferramenta deles.",
    {**REGISTRAR_OBJECAO["parameters"]["properties"],
     "tipo": {"type": "string", "enum": TIPOS_DE_OBJECAO,
              "description": "`preco`: ela acha caro, não pode pagar, está sem dinheiro ou sem "
                             "trabalho, ou pede desconto. Pergunta sobre o preço (por que custa isso, o "
                             "que inclui) é `outra`"},
     "trecho": _texto("em `preco`, se ela contou o que a trouxe: como isso aparece na vida dela, curto"),
     "outra_coisa": {"type": "boolean",
                     "description": "em `preco`: a mesma mensagem traz qualquer outra coisa além do "
                                    "preço (uma pergunta, um pedido, um dia para ser chamada)"}},
    ["tipo"])
AINDA_VERIFICANDO = _f("ainda_verificando", "A pessoa cobrou a resposta sobre a vaga, que ainda está "
                       "sendo conferida: manda o texto pronto que diz isso.")
DA_CIDADE = {
    "cidade": {"type": "string", "enum": list(FACULDADES),
               "description": "a cidade dela ou, se não está na lista, a mais próxima que está"},
    "cidade_dita": _texto("a cidade que ela disse")}
INDICAR_FACULDADES = _f(
    "indicar_faculdades",
    "Envia os contatos das clínicas-escola de faculdades perto da pessoa. Você só escolhe a cidade.",
    DA_CIDADE, ["cidade", "cidade_dita"])
INDICAR_FORA = _f(
    "indicar_fora",
    "Envia as indicações fora da Allos. No presencial, com a cidade e a `fala`, o sistema manda a fala "
    "e os contatos das clínicas-escola de faculdades perto da pessoa.",
    {"motivo": {"type": "string", "enum": ["presencial", "plano"]}, **DA_CIDADE,
     "fala": _texto("no presencial, a sua mensagem curta antes da lista: na Allos o presencial é só "
                    "na sede, em BH, e muitas faculdades têm clínica-escola aberta à comunidade, de "
                    "graça ou por um valor bem baixo")},
    ["motivo"])

PRESENCIAL = _f("presencial",
                "A pessoa pede ou pergunta pelo atendimento presencial; ou, depois da pergunta do "
                "sistema, diz em que dias pode ir à sede. O sistema manda os textos.",
                {"dias": _texto("os dias e horários em que pode ir à sede, como ela disse")})

CONFERIR_PAGAMENTO = _f("conferir_pagamento", "Confere no Asaas o pagamento que ela diz que fez.")
OUTRA_PESSOA_PAGA = {"type": "boolean",
                     "description": "se ela disse que quem paga é outra pessoa; o nome completo é "
                                    "o de quem paga"}
REGISTRAR_PAGADOR = _f(
    "registrar_pagador",
    "Registra quem vai pagar e gera o pagamento. Chame assim que ela mandar o CPF, sem pedir mais "
    "nada: se a mensagem pronta pediu só o CPF, o sistema já tem o nome.",
    {"nome_completo": _texto("nome completo de quem paga, só se a mensagem pronta pediu o nome"),
     "outra_pessoa_paga": OUTRA_PESSOA_PAGA,
     "cpf": _texto("o CPF, só os números")},
    ["cpf"])
REGISTRAR_DADOS = _f(
    "registrar_dados", "Registra os dados que a pessoa deu.",
    {"nome_completo": _texto("nome completo de quem vai fazer a terapia"),
     "outra_pessoa_paga": OUTRA_PESSOA_PAGA,
     "idade": {"type": "integer"},
     "genero": {"type": "string", "enum": ["F", "M"],
                "description": "de quem vai fazer a terapia, quando o nome ou o vínculo deixa claro"},
     "whatsapp_paciente": _texto("o WhatsApp do paciente, com DDD"),
     "responsavel_nome": _texto("menor de 18: nome completo do responsável"),
     "para_quem": {"type": "string", "enum": ["si", "outra_pessoa"],
                   "description": "só se ela disser agora que a terapia é para outra pessoa, ou "
                                  "que é para ela"}})
REGISTRAR_DISPONIBILIDADE = _f(
    "registrar_disponibilidade",
    "Registra os dias e períodos em que ela pode; cada chamada é uma busca de horários.",
    {"dias": {"type": "array", "items": {"type": "integer", "minimum": 0, "maximum": 6},
              "description": "0 = segunda … 6 = domingo; vazio = qualquer dia"},
     "periodos": {"type": "array", "items": {"type": "string",
                                              "enum": ["manha", "tarde", "noite"]},
                  "description": "vazio = qualquer período"},
     "depois_das": HORA | _texto("a hora mais cedo em que a sessão pode começar, se ela disse "
                          "(\"depois das 19h\" = \"19:00\")"),
     "termina_ate": HORA | _texto("a hora em que a sessão tem que ter terminado, se ela disse "
                           "(\"até as 20h\" = \"20:00\")"),
     "texto": _texto("o que ela disse")},
    ["texto"])
INICIAR_TROCA = _f("iniciar_troca", "Volta à escolha do horário com outra pessoa da equipe.",
                   {"o_que_quer_diferente": _texto("se disse")})

ENVIAR_SEGUNDA_VIA = _f("enviar_segunda_via", "Manda o link da mensalidade em aberto.")
TROCAR_FORMA = _f("trocar_forma_pagamento", "Pergunta a nova forma de pagar.")

REGISTRAR_PRIMEIRA_SESSAO = _f(
    "registrar_primeira_sessao", "Registra a data e a hora combinadas da primeira sessão.",
    {"quando": _texto("AAAA-MM-DDTHH:MM")}, ["quando"])
CONFIRMAR_SESSAO = _f(
    "confirmar_sessao", "Registra a resposta sobre a primeira sessão.",
    {"situacao": {"type": "string", "enum": ["aconteceu", "remarcada", "nao_resolvida"]},
     "nova_data": _texto("AAAA-MM-DDTHH:MM, na remarcada"),
     "resumo": _texto("na não resolvida, uma linha")},
    ["situacao"])
RESOLVER_PENDENCIA = _f("resolver_pendencia", "Registra o que ficou de uma pendência.",
                        {"resumo": _texto("uma linha"), "fecha": {"type": "boolean"}},
                        ["resumo", "fecha"])
REGISTRAR_PEDIDO_FERIAS = _f(
    "registrar_pedido_ferias", "Registra o pedido de férias.",
    {"inicio": _texto("AAAA-MM-DD"), "fim": _texto("AAAA-MM-DD"),
     "conversou_com_supervisor": {"type": "boolean"},
     "avisou_pacientes": {"type": "boolean"}, "observacao": _texto("opcional")},
    ["inicio", "fim", "conversou_com_supervisor", "avisou_pacientes"])

PULAR_PERGUNTA = _f("pular_pergunta", "A pessoa não respondeu à pergunta pendente: o contato segue "
                    "sem esse dado, e a pergunta não se repete.")
REGISTRAR_PROBLEMA = _f("registrar_problema", "Registra o problema contado depois da sessão.",
                        {"descricao": _texto("uma linha, sem dado de saúde"),
                         "atrapalha_agora": {"type": "boolean"}},
                        ["descricao", "atrapalha_agora"])
REGISTRAR_MOTIVO_SAIDA = _f(
    "registrar_motivo_saida", "Registra por que a pessoa parou a terapia na Allos.",
    {"palavras": _texto("as palavras dela, curtas"),
     "categoria": {"type": "string", "enum": ["terapeuta", "valor", "horario",
                                              "ja_estava_melhor", "outro"]},
     "ja_fechou": {"type": "boolean", "description": "se você respondeu e já fechou o contato"}},
    ["palavras", "categoria", "ja_fechou"])
ENVIAR_FORMULACAO_ANTIGA = _f("enviar_formulacao_antiga",
                              "Envia a formulação de antes, no passado; o sistema manda a nota.",
                              {"texto": _texto("a formulação no passado")}, ["texto"])
OUTRO_ASSUNTO = _f("outro_assunto", "Fecha o contato e passa a mensagem adiante.")
CHAMAR_COORDENADORA = _f(
    "chamar_coordenadora", "Passa a conversa para a coordenadora da clínica, e você para de "
    "responder. Só quando não dá para seguir sem uma pessoa: ela pediu para falar com alguém, quer a "
    "devolução, ou é um caso que a etapa manda passar. A dúvida que você não sabe responder vai por "
    "`mandar_duvida`, quando ela está na lista.",
    {"motivo": {"type": "string", "enum": ["pedido_humano", "devolucao", "outro"]},
     "resumo": _texto("uma linha, com a primeira letra minúscula")}, ["motivo"])
