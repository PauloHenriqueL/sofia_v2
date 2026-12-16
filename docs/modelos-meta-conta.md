# Modelos de mensagem na conta da Meta

Levantamento só de leitura (Graph API v23.0, `GET /<WHATSAPP_WABA_ID>/message_templates`), feito
em 16/12/2026 pelo construtor 3. Texto de cada modelo exatamente como está na Meta. Os exemplos
das variáveis cadastrados na Meta ficaram de fora. Para atualizar, refaça a mesma consulta.

Os nomes que a Sofia nova usa vêm de `regras/implementacao/modelos-meta.md` e das decisões A25,
A33 a A36 e 17 (`docs/decisoes-da-equipe.md`). Modelo que não está APPROVED não sai (decisão 17).

Total na conta: 43 modelos, todos em `pt_BR` menos o `hello_world` (`en_US`).

## Resumo

### Em uso pela Sofia nova

| Modelo | Situação | Categoria | Variáveis | Botões |
|---|---|---|---|---|
| `alerta_thaina` | APPROVED | UTILITY | 2 | 0 |
| `inicio_contato_allos` | APPROVED | UTILITY | 1 | 1 |
| `pagamento_recebido` | APPROVED | UTILITY | 1 | 1 |
| `pos_primeira_sessao` | APPROVED | UTILITY | 1 | 2 |
| `pix_do_mes` | APPROVED | UTILITY | 2 | 1 |
| `paciente_novo` | APPROVED | UTILITY | 7 | 2 |
| `paciente_novo_sem_pagamento` | APPROVED | UTILITY | 7 | 2 |
| `paciente_novo_sem_resposta` | PENDING | UTILITY | 8 | 1 |
| `confirmacao_primeira_sessao` | APPROVED | UTILITY | 4 | 3 |
| `mensalidade_em_aberto` | APPROVED | UTILITY | 5 | 2 |
| `vaga_fila_atualizacao` | PENDING | UTILITY | 2 | 3 |
| `sessenta_dias_acompanhamento` | PENDING | UTILITY | 1 | 0 |

### Não usados (A33–A36 e `modelos-meta.md`, "Sai")

| Modelo | Situação | Categoria | Variáveis | Botões |
|---|---|---|---|---|
| `retomada_combinada` | APPROVED | MARKETING | 1 | 2 |
| `chamado_coordenadora` | APPROVED | MARKETING | 2 | 0 |
| `vaga_aberta` | APPROVED | MARKETING | 2 | 3 |
| `sessenta_dias` | APPROVED | MARKETING | 1 | 0 |
| `sessenta_dias_lembrete` | APPROVED | MARKETING | 1 | 2 |
| `convite_pesquisa_allos` | APPROVED | UTILITY | 0 | 1 |

### Outros da conta (Sofia de hoje; a Sofia nova não usa)

| Modelo | Situação | Categoria | Variáveis | Botões |
|---|---|---|---|---|
| `contato_informacao_atendimento` | APPROVED | MARKETING | 1 | 1 |
| `contato_sessoes_paradas` | APPROVED | MARKETING | 1 | 1 |
| `contato_avaliacao_neuro` | APPROVED | MARKETING | 1 | 1 |
| `contato_documento_atendimento` | APPROVED | UTILITY | 1 | 1 |
| `contato_troca_terapeuta` | APPROVED | UTILITY | 1 | 1 |
| `contato_pagamento_sessoes` | APPROVED | UTILITY | 1 | 1 |
| `contato_agenda_terapia` | APPROVED | UTILITY | 1 | 1 |
| `contato_horario_sessao` | APPROVED | UTILITY | 1 | 1 |
| `contato_cadastro_pendente` | APPROVED | UTILITY | 1 | 1 |
| `contato_inicio_terapia` | APPROVED | MARKETING | 1 | 1 |
| `contato_vaga_terapia` | APPROVED | MARKETING | 1 | 1 |
| `inicio_contato_recado` | APPROVED | MARKETING | 0 | 1 |
| `inicio_contato_atendimento` | APPROVED | MARKETING | 0 | 1 |
| `encaminhamento_terapeuta_v2` | APPROVED | UTILITY | 7 | 2 |
| `proposta_horario_paciente` | APPROVED | UTILITY | 3 | 2 |
| `encaminhamento_terapeuta` | APPROVED | UTILITY | 7 | 2 |
| `agenda_do_dia_terapeuta_v3` | APPROVED | UTILITY | 3 | 2 |
| `lembrete_semana_terapeuta` | APPROVED | UTILITY | 6 | 1 |
| `agenda_do_dia_terapeuta_v2` | APPROVED | MARKETING | 3 | 2 |
| `pendencias_semana_terapeuta` | APPROVED | UTILITY | 6 | 0 |
| `agenda_do_dia_terapeuta` | APPROVED | UTILITY | 3 | 0 |
| `lembrete_sessao_terapeuta` | APPROVED | UTILITY | 3 | 0 |
| `cobranca_pagamento` | APPROVED | UTILITY | 3 | 0 |
| `lembrete_sessao_paciente` | APPROVED | UTILITY | 3 | 0 |
| `hello_world` | APPROVED | UTILITY | 0 | 0 |

## Observações

- `alerta_thaina` (chamado da coordenadora, A33) está APPROVED, UTILITY. Duas variáveis:
  {{1}} = o paciente, {{2}} = o motivo. Sem botões.
- `inicio_contato_allos` (retomada combinada, A33) está APPROVED, UTILITY. Uma variável ({{1}} =
  nome), rodapé "Associação Allos" e um botão de resposta, [Pode falar].
- `pix_do_mes` tem botão de link `https://www.asaas.com/i/{{1}}`: a variável do botão é o final do
  link da fatura (o que vem depois de `/i/`), mandado como `BotaoModelo(indice=0, tipo="url", ...)`.
- Ainda PENDING: `paciente_novo_sem_resposta`, `vaga_fila_atualizacao` e
  `sessenta_dias_acompanhamento`. Não saem até a aprovação.
- Os botões de resposta rápida dos modelos voltam no webhook como mensagem `button`, com o
  texto do botão (`MensagemRecebida.texto`) e o payload (`botao_id`). Sem payload mandado no
  envio, a Meta devolve o próprio texto do botão como payload.

## Texto de cada modelo

### `alerta_thaina`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Atenção: paciente {{1}} precisa da sua atenção no painel da Sofia. Motivo: {{2}}. Acesse para responder.

### `inicio_contato_allos`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, retornando o contato que você pediu.
>
> Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `pagamento_recebido`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Recebi o seu pagamento. Agora só faltam uns dados, e aí a gente acha o seu horário.

**Botões:** [Vamos lá]

### `pos_primeira_sessao`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Vi que a primeira sessão aconteceu e queria saber se eu e a equipe fizemos tudo certo até aqui. Teve algum problema comigo, com o pagamento, com a marcação ou com demora pra te responderem?

**Botões:** [Tudo certo] [Teve, sim]

### `pix_do_mes`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. A mensalidade de {{2}} vence hoje. É só pagar no Pix, pelo botão abaixo. O pagamento se confirma sozinho, sem você precisar mandar comprovante.

**Botões:** [Pagar com Pix] (link `https://www.asaas.com/i/{{1}}`)

### `paciente_novo`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. {{2}} vai começar terapia com você e já pagou a primeira mensalidade. Reservei o seu horário de {{3}}, às {{4}}, e a primeira sessão seria {{5}}. Chama {{6}} no WhatsApp, pelo {{7}}, pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton.

**Botões:** [Vou chamar] [Não posso atender]

### `paciente_novo_sem_pagamento`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. {{2}} vai começar terapia com você. Reservei o seu horário de {{3}}, às {{4}}, e a primeira sessão seria {{5}}. Chama {{6}} no WhatsApp, pelo {{7}}, pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton.

**Botões:** [Vou chamar] [Não posso atender]

### `paciente_novo_sem_resposta`

PENDING · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. {{2}} avisei {{3}} de um paciente novo, {{4}}, com horário reservado {{5}}, e {{6}} ainda não respondeu. Você pode ver com {{7}} se já chamou {{8}} pra combinar a primeira sessão?

**Botões:** [Vou ver]

### `confirmacao_primeira_sessao`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Ainda não tenho a confirmação da primeira sessão de {{2}} com {{3}}, marcada para {{4}}. Ela aconteceu?

**Botões:** [Aconteceu] [Não aconteceu] [Foi remarcada]

### `mensalidade_em_aberto`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. A mensalidade de {{2}} venceu em {{3}} e ainda não foi paga. Quem conversa com {{4}} sobre isso é {{5}}. Antes da conversa, vale conferir no Hamilton se o pagamento já caiu.

**Botões:** [Tô ciente] [Já foi pago]

### `vaga_fila_atualizacao`

PENDING · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Atualização do seu pedido na fila da clínica-escola, no valor de R$ {{2}} por mês: abriu uma vaga pra você. Ela fica reservada até amanhã, às 21h. Você confirma?

**Botões:** [Confirmar vaga] [Agora não dá] [Não preciso mais]

### `sessenta_dias_acompanhamento`

PENDING · UTILITY · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Este é o acompanhamento de dois meses da sua procura por terapia com a gente. De 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana? É só responder com o número.

### `retomada_combinada`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Como combinamos, voltei pra gente continuar de onde parou. Vamos?

**Botões:** [Vamos retomar] [Agora não]

### `chamado_coordenadora`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. {{2}}. A conversa está no painel.

### `vaga_aberta`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Abriram vagas de R$ {{2}} por mês na clínica-escola, e uma está reservada pra você até amanhã, às 21h. Depois disso, ela pode ir pra outra pessoa. Quer começar?

**Botões:** [Quero começar] [Agora não dá] [Não preciso mais]

### `sessenta_dias`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, a assistente virtual da Allos. Faz dois meses que a gente conversou, e eu fiquei de voltar pra saber como você está. No geral, de 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana?

### `sessenta_dias_lembrete`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Oi, {{1}}! Aqui é a Sofia, da Allos. Prometo que é a última vez que te escrevo sobre isso. Saber como você está ajuda a gente a melhorar o atendimento pra quem chega depois. São só algumas perguntas rápidas. Você topa ajudar?

**Botões:** [Topo ajudar] [Prefiro não]

### `convite_pesquisa_allos`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá! Aqui é a equipe da Allos. Queremos saber como está sendo o seu atendimento. Podemos conversar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_informacao_atendimento`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, com uma informação sobre o seu atendimento. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_sessoes_paradas`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos. Suas sessões estão sem registro há algumas semanas e queremos saber como seguir com o seu atendimento. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_avaliacao_neuro`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, com um retorno sobre a avaliação neuropsicológica que você procurou. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_documento_atendimento`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, sobre o documento do seu atendimento que você pediu. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_troca_terapeuta`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, sobre a troca de terapeuta que você pediu. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_pagamento_sessoes`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, com uma informação sobre o pagamento das suas sessões. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_agenda_terapia`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, com um aviso sobre a agenda das suas sessões. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_horario_sessao`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos. Precisamos combinar com você um ajuste no horário da sua sessão. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_cadastro_pendente`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos. Faltam alguns dados do seu cadastro para darmos sequência ao seu atendimento. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_inicio_terapia`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, sobre o início da sua terapia. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `contato_vaga_terapia`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá, {{1}}! Aqui é a equipe da Allos, com uma atualização sobre a sua vaga para a terapia. Podemos falar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `inicio_contato_recado`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá! Aqui é a equipe da Allos, com um recado sobre o seu atendimento. Podemos conversar por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `inicio_contato_atendimento`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá! Aqui é a equipe da Allos. Podemos conversar sobre o seu atendimento por aqui?

**Rodapé:** Associação Allos

**Botões:** [Pode falar]

### `encaminhamento_terapeuta_v2`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Um paciente foi encaminhado para você no Hamilton.
>
> Nome: {{2}}
> Nascimento: {{3}}
> Contato: {{4}}
> 1ª sessão: {{5}}
>
> Valor da mensalidade: R$ {{6}}
> Forma de pagamento: {{7}}
>
> Antes de atender, combine uma ligação ou meet com o paciente para conversar sobre o caso. Confirme abaixo.

**Rodapé:** Mensagem automática do Hamilton

**Botões:** [Aceito] [Não aceito]

### `proposta_horario_paciente`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Encontramos um horário para a sua terapia na Allos:
>
> Terapeuta: {{2}}
> Primeira sessão: {{3}}
>
> Esse horário funciona para você?

**Rodapé:** Mensagem automática da Allos

**Botões:** [Pode ser] [Prefiro outro horário]

### `encaminhamento_terapeuta`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Um paciente foi encaminhado para você no Hamilton.
>
> Nome: {{2}}
> Nascimento: {{3}}
> Contato: {{4}}
> 1ª sessão: {{5}}
>
> Valor da sessão: R$ {{6}}
> Forma de pagamento: {{7}}
>
> Antes de atender, combine uma ligação ou meet com o paciente para conversar sobre o caso. Confirme abaixo.

**Rodapé:** Mensagem automática do Hamilton

**Botões:** [Aceito] [Não aceito]

### `agenda_do_dia_terapeuta_v3`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Bom dia, {{1}}! Este é o lembrete automático dos seus atendimentos agendados para hoje no Hamilton:
>
> Sessões: {{2}}
> Atividades: {{3}}
>
> Use os botões para ver os horários.

**Rodapé:** Mensagem automática do Hamilton

**Botões:** [Agenda de hoje] [Agenda da semana]

### `lembrete_semana_terapeuta`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}!
>
> Na semana passada:
> Pacientes com sessão: {{2}}
> Faltaram: {{3}}
> Sem registro de sessão: {{4}}
> 1ª sessão não registrada: {{5}}
>
> Pagamentos sem registro neste mês: {{6}}
>
> Toque abaixo para ver paciente por paciente.

**Rodapé:** Mensagem automática do Hamilton

**Botões:** [Saiba mais]

### `agenda_do_dia_terapeuta_v2`

APPROVED · MARKETING · `pt_BR`

**Corpo:**

> Olá, {{1}}!
>
> Hoje você tem:
> {{2}}
> {{3}}
>
> Toque abaixo para ver os detalhes.

**Rodapé:** Mensagem automática do Hamilton

**Botões:** [Agenda de hoje] [Agenda da semana]

### `pendencias_semana_terapeuta`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Resumo da semana passada: {{2}} sessões realizadas e {{3}} faltas registradas. Pendências: {{4}} pagamentos do mês em aberto, {{5}} pacientes sem sessão realizada na semana e {{6}} pacientes sem a 1ª sessão registrada. Acesse o Hamilton para ver os detalhes.

**Rodapé:** Mensagem automática do Hamilton

### `agenda_do_dia_terapeuta`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Bom dia, {{1}}! Sua agenda de hoje: {{2}} e {{3}}. Os detalhes estão no Hamilton.

**Rodapé:** Mensagem automática do Hamilton

### `lembrete_sessao_terapeuta`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Lembrete: você tem sessão hoje às {{2}} com o paciente {{3}}. Bom atendimento!

### `cobranca_pagamento`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}. O paciente {{2}} está com {{3}} mês(es) de pagamento em aberto.
>
> Por favor, verifique e faça a cobrança. — Clínica Allos

### `lembrete_sessao_paciente`

APPROVED · UTILITY · `pt_BR`

**Corpo:**

> Olá, {{1}}! Passando para lembrar da sua sessão hoje às {{2}} com {{3}}.
>
> Se precisar remarcar, fale com a Clínica Allos. Até já!

### `hello_world`

APPROVED · UTILITY · `en_US`

**Cabeçalho (text):** Hello World

**Corpo:**

> Welcome and congratulations!! This message demonstrates your ability to send a WhatsApp message notification from the Cloud API, hosted by Meta. Thank you for taking the time to test with us.

**Rodapé:** WhatsApp Business Platform sample message
