# Plano da Sofia nova

## O que é

A Sofia nova atende pelo WhatsApp quem procura a Allos (terapia, neuro, parceiros), vende a
terapia com os textos do Alan, marca a primeira sessão, acompanha depois da venda e fala com a
equipe pelo mesmo número. Substitui a Sofia de hoje (`allos/sofia`), que sai na troca.

- **Fica de fora:** todo o código, as telas e as regras da Sofia de hoje.
- **Usa de fora:** o Hamilton (dados e pendências) e, por ele, o Asaas (cobrança).
- **Fontes:** `regras/` (o pacote do Alan) e `docs/` (decisões, Hamilton, Asaas).

## Arquitetura (proposta; confirmar no primeiro dia)

- Python 3.12, FastAPI, SQLAlchemy assíncrono, Alembic, Postgres próprio; painel feito no
  servidor (Jinja), sem front separado. Um serviço web no Render, com o relógio interno.
- Módulos por parte do negócio, como no pacote: **núcleo** (chegada das mensagens, máquina de
  etapas, estado e eventos, textos fixos, montagem da chamada ao modelo, garantias de saída,
  lembretes e retomadas, coordenadora e crise, pendências da equipe, modelos da Meta, relógio)
  e **fluxos** acopláveis (`terapia`, `neuro`, `parceiros`), cada um com a sua ficha. Um fluxo
  nunca mexe em outro.
- Adaptadores nas bordas: WhatsApp (Meta), OpenAI (texto e transcrição), Hamilton (que inclui
  a cobrança). Cada um num lugar só.
- Textos, prompts, argumentos e Fatos lidos de `regras/` em tempo de execução; valores, links e
  prazos vindos do painel.

## Prazo

Construção de hoje (quarta, 16/12) até **sexta, 18/12, à noite**. No **fim de semana
(19–20/12)** o Victor troca o webhook do número: a Sofia antiga para de receber e a nova
começa (decisão 13). Até lá a Sofia nova não recebe nada pelo número.

**Regra para caber no prazo:** a partir da troca, toda mensagem que chega tem resposta. O que
não estiver pronto vai para a coordenadora pela passagem do núcleo (`chamar_coordenadora`),
nunca fica sem resposta. Por isso a ordem é: núcleo (receber, estado, enviar, garantias,
coordenadora, crise) → terapia até o pagamento e a marcação → neuro e parceiros (curtos) →
painel (conversas, assumir, configuração) → o resto. Laboratório completo e análise semanal
ficam para depois da troca.

**O que decidir antes de sexta (Victor):**
- **Como testar antes da troca,** já que o número só chega na troca.
- **Cobrança de verdade:** hoje o Hamilton cobra no sandbox do Asaas. Depois da troca, quem
  fechar a venda recebe link de pagamento; sem o Asaas de produção no Hamilton (chave,
  `ASAAS_PRODUCAO` e a conta bancária, ainda pendente), o link não cobra. Sem produção até
  lá, a Sofia nova passa para a coordenadora na hora de pagar.
- **Modelos da Meta:** o que a Sofia nova usa fora da janela de 24 h só sai com o modelo
  aprovado; os que não estiverem aprovados esperam.
- **O que a Sofia antiga faz e para na troca** (as tarefas são chamadas por um agendador de
  fora, no endereço dela): lembrete a quem parou de responder (`/tasks/seguimentos`),
  pesquisas (`/tasks/pesquisas`), cobrança dos pacientes antigos (`/tasks/cobrancas`),
  Stripe (`/tasks/stripe`), lembretes aos terapeutas (`/tasks/lembretes-terapeutas`); e, pelas
  mensagens que recebe, o modo terapeuta (pedido de férias, aceite do encaminhamento
  assistido), a conversa de cobrança e o painel da coordenação com o histórico. Ela ainda
  consegue enviar depois da troca, mas as respostas chegam na Sofia nova. Para cada item: a
  Sofia nova faz, a equipe faz à mão, ou para. Os agendadores da Sofia antiga são desligados
  na troca.

## Ordem de construção

Segue as fases de `regras/implementacao/guia.md`, adaptadas a um projeto novo:

0. **Base.** Repositório, configuração (`.env`), banco novo e migrações, serviço e banco no Render
   em Frankfurt (decisão 14), webhook do WhatsApp (verificação e assinatura da Meta; só recebe
   mensagens depois da troca, decisão 13), login do painel. Ler `regras/LEIA-ME.md`, `nucleo/especificacao.md`,
   `implementacao/conferir.md`.
1. **Núcleo: dados, montagem e garantias.** Estado da conversa e eventos
   (`implementacao/estado-e-eventos.md`), carregador de textos/prompts/Fatos, montagem da
   chamada ao modelo, garantias de saída (valor em reais barrado, nome da equipe, vocativo,
   JSON/marcadores), envio (texto fixo inteiro; fala do modelo em bolhas).
2. **Mecanismos do núcleo.** Máquina de etapas, lembretes e retomadas
   (`implementacao/relogios.md`), chamada da coordenadora e quem fica com a conversa, crise,
   pendências da equipe no Hamilton, modelos da Meta (`implementacao/modelos-meta.md`), e o que
   o pacote chama de "Fica": junção de mensagens, trava contra robô, transcrição de áudio,
   checagem da OpenAI, conversa assumida no painel, retomada combinada, pedido de férias.
3. **Integrações.** Hamilton (`docs/hamilton.md`) e cobrança pelo Hamilton (`docs/asaas.md`).
   As lacunas no fim dos dois documentos (o que o pacote pede e o Hamilton ainda não tem)
   viram trabalho no Hamilton ou decisão do Victor antes da fase que depende delas.
4. **Terapia: a venda.** Identificação, aviso de IA, descoberta, apresentação, preço e decisão,
   objeções e argumentos, faixas e fila, pagamento, dados, horário.
5. **Terapia: depois da venda.** Confirmação da primeira sessão, contatos de acompanhamento e
   dos 60 dias, modo paciente, modo equipe, mensalidades, devolução.
6. **Neuro e parceiros.**
7. **Painel.** Conversas (com assumir/devolver), funil, pendências, configuração (preços,
   prazos, links, interruptores), prompts.
8. **Laboratório** (conversas simuladas para a equipe ver o comportamento; não é teste
   automático).
9. **A troca** (`implementacao/troca.md`): o webhook do número passa para a Sofia nova, modelos da Meta aprovados, Asaas em
   produção, pacientes antigos.
10. **Análise semanal.**

## O que a Sofia de hoje faz e o pacote manda manter

Reconstruído aqui, não copiado: lembretes de agenda aos terapeutas e as pendências da equipe,
pedido de férias dos terapeutas, conversa assumida pela coordenadora, retomada combinada,
transcrição de áudio, junção de mensagens, trava contra robô e a resposta imediata à crise. O
resto da Sofia de hoje está em "O que decidir antes de sexta".

## Lições do teste de 16/12/2026 (na Sofia-2 dentro do projeto antigo)

- Texto fixo saiu quebrado em três mensagens: o envio dividia tudo pela linha em branco.
- A Sofia gravou a resposta da pessoa e ficou calada: a segunda resposta do modelo veio sem
  texto e não havia saída para isso.

## Contas e chaves

- `.env` já tem WhatsApp, OpenAI, Hamilton, login do painel e as chaves da notificação.
  Faltam: `DATABASE_URL` (banco novo) e `BASE_URL` (endereço do serviço novo).
- Hamilton: produção em `hamilton-v2`; cobrança no sandbox do Asaas, com o webhook já
  cadastrado (`docs/asaas.md`).
