# Asaas: como a Sofia nova cobra

**A Sofia nova não fala com o Asaas.** Toda a integração mora no Hamilton (decisão A6 do
Victor, 14/12/2026): uma chave e um webhook só. A Sofia pede ao Hamilton o que mandar à pessoa
(QR do Pix ou link do cartão), pergunta ao Hamilton se o pagamento caiu e nunca guarda chave,
cliente nem assinatura do Asaas. As rotas, o login e a permissão são os de `hamilton.md`.

Fonte: `origin/main` do `hamilton-api`, conferido em 16/12/2026 (app `cobranca/`: `models.py`,
`api.py`, `asaas.py`, `views.py`, `signals.py`, `urls.py`) e as decisões A1–A39 do
`demandas.md` do Hamilton. A cobrança da neuro em até 5x (PR #156) está na `main` desde
16/12/2026.

Onde o pacote (`regras/`) e o Hamilton discordam, vale o que o Hamilton faz, e a divergência
está marcada. As maiores: o checkout "sem dados do cliente" não existe (a Sofia pede nome e CPF
de quem paga, A7/A38), e o fim do vínculo não cancela a assinatura sozinho (A15).

---

## 1. Onde mora a integração

App `cobranca/` do Hamilton, montado em `/api/v1/cobranca/`.

| Peça | O que é |
|---|---|
| `Pagador` (tabela `pagadores`) | Quem paga, separado do paciente (A8): nome, CPF (único), endereço que o Asaas devolve, `asaas_cliente_id`. Um pagador pode pagar por vários pacientes. O CPF fica só aqui e no Asaas. |
| `Mensalidade` (tabela `mensalidades`) | A cobrança mensal de uma conversa: pagador, paciente (vazio até o cadastro), `conversa` (o identificador da conversa na Sofia), forma, clínica, faixa, valor, `asaas_assinatura_id` (cartão e Pix mês a mês) ou `asaas_autorizacao_id` (Pix Automático), situação. |
| `CobrancaAsaas` (tabela `cobrancas_asaas`) | Cada cobrança do mês no Asaas: id no Asaas, valor, vencimento, situação do Asaas (`PENDING`, `RECEIVED`, …), data do pagamento, link da fatura (`invoiceUrl`), e o `Pagamento` lançado no Hamilton. |
| `AvisoAsaas` (tabela `avisos_asaas`) | Cada aviso do webhook já tratado, pelo id do evento: é o que impede tratar o mesmo aviso duas vezes. |
| `CobrancaNeuro` (tabela `cobrancas_neuro`) | A cobrança da avaliação neuropsicológica (cartão, até 5x). Não passa pela Sofia. |
| `cobranca/asaas.py` | O adaptador REST do Asaas: criar cliente, assinatura, autorização e cobrança do Pix Automático, cobrança no cartão, QR do Pix, mudar vencimento, remover. |
| `cobranca/api.py` | A porta pública: o que as rotas e o webhook chamam. |
| `cobranca/signals.py` | O aviso de fim do vínculo (seção 6). |

**Situações da mensalidade** (`Mensalidade.situacao`):

| Situação | Quando |
|---|---|
| `aguardando` | Criada; esperando o 1º pagamento (cartão, Pix mês a mês) ou a autorização (Pix Automático) |
| `ativa` | Cartão ou Pix mês a mês: a 1ª cobrança caiu. Pix Automático: o Asaas avisou que a autorização foi ativada |
| `recusada` | Pix Automático: a pessoa recusou a autorização |
| `cancelar` | O vínculo acabou (menos troca); a coordenação precisa cancelar no Asaas |
| `encerrada` | Assinatura removida ou inativada, autorização cancelada ou expirada, ou substituída por outra da mesma conversa |

**Situações de cobrança que contam como paga:** `RECEIVED`, `CONFIRMED`, `RECEIVED_IN_CASH`.
**Em aberto:** `PENDING`, `OVERDUE`. Cobrança removida no Asaas fica `DELETED`.

**Nota fiscal:** continua pela WebmaniaBR (A12). Cada cobrança paga de um paciente com
terapeuta vira um `Pagamento` com `status_nfs='PENDENTE'`, e a nota sai só com nome e CPF de
quem pagou. Estorno de cobrança com nota ainda pendente cancela a nota pendente.

**Avisos do próprio Asaas ao pagador:** o cliente é criado sem telefone e sem e-mail, de
propósito, para o Asaas não mandar SMS nem WhatsApp de cobrança, que são pagos (A13, A26). Os
lembretes e o Pix do mês são da Sofia.

---

## 2. Sandbox e produção

Variáveis do **Hamilton** (só os nomes; os valores ficam no Render):

| Variável | O que faz |
|---|---|
| `ASAAS_PRODUCAO` | `true`, `1` ou `sim` liga a produção (`https://api.asaas.com/v3`). Qualquer outro valor, ou vazia: sandbox (`https://api-sandbox.asaas.com/v3`). **O padrão é o sandbox.** |
| `ASAAS_TESTE_API_KEY` | Chave do sandbox, usada quando `ASAAS_PRODUCAO` está desligado |
| `ASAAS_PROD_API_KEY` | Chave de produção, usada quando `ASAAS_PRODUCAO` está ligado |
| `ASAAS_WEBHOOK_TOKEN` | Token que o Asaas manda no cabeçalho do webhook; vazio recusa todo aviso |

A Sofia não tem nenhuma variável do Asaas. A configuração de produção (chaves e token no
Render, URL no painel do Asaas) é do Victor com o Claude (A28).

---

## 3. Webhook

`POST /api/v1/cobranca/webhook/`, sem JWT e sem CSRF.

- **Autenticação:** cabeçalho `asaas-access-token` comparado com `ASAAS_WEBHOOK_TOKEN`
  (comparação em tempo constante). Diferente, ausente, ou token não configurado: `401`.
- **Dedupe:** cada aviso é gravado em `AvisoAsaas` pelo `id` do evento. Aviso repetido volta
  `200` sem fazer nada.
- **Resposta:** `200` depois de tratar. Um erro no tratamento vira `500`; o Asaas tenta de
  novo (e, depois de várias falhas, pode pausar a fila do webhook: conferir no painel).
- **O que trata:**
  - aviso com `authorization` (Pix Automático): `..._ACTIVATED` → `ativa`; `..._REFUSED` →
    `recusada`; `..._CANCELLED` ou `..._EXPIRED` → `encerrada`;
  - aviso com `subscription` e evento `SUBSCRIPTION_DELETED` ou `SUBSCRIPTION_INACTIVATED` →
    `encerrada`;
  - aviso com `payment` (qualquer evento de cobrança): grava ou atualiza a `CobrancaAsaas`.
    Liga a cobrança à mensalidade pela assinatura, pelo `externalReference`
    (`mensalidade-<id>`) ou, na cobrança do QR imediato do Pix Automático (que vem sem
    referência), pelo cliente. Cobrança da neuro (pelo `installment` ou pelo id) vai para a
    `CobrancaNeuro`.
- **Quando uma cobrança cai:** fecha as pendências abertas com chave
  `mensalidade_em_aberto:<id da cobrança>` e `mensalidade_ja_foi_pago:<id da cobrança>`;
  cartão e Pix mês a mês passam de `aguardando` a `ativa`; no 1º pagamento de uma assinatura,
  se ele caiu num dia diferente do vencimento, a assinatura passa a vencer no dia do pagamento
  (A9: vencimento = dia do 1º pagamento; 29 a 31 vão para o último dia do mês curto); e o
  `Pagamento` é lançado no Hamilton (no sentinela, se ainda não houver marcação).
- **No sandbox** já existe um webhook "Hamilton" apontando para
  `https://hamilton-v2.onrender.com/api/v1/cobranca/webhook/`, criado em 16/12/2026, com os
  eventos de cobrança, assinatura e Pix Automático (informação da equipe; não está no código).
  Em produção, o webhook precisa ser criado no painel do Asaas de produção, com o mesmo token
  do Hamilton de produção. Se a Sofia nova passar a usar o Hamilton de Frankfurt, o endereço do
  webhook muda junto.

A Sofia **não** recebe aviso nenhum: o Hamilton não chama a Sofia. Ela fica sabendo que pagou
perguntando (seção 5).

---

## 4. Rotas que a Sofia usa

Todas com JWT e `PodeUsarApiSofia` (`hamilton.md`, seções 2 e 3).

### Valores permitidos

O Hamilton recusa valor fora desta lista (`cobranca/models.py`, `VALORES_PERMITIDOS`, A10).
Mudar um preço é mudar ali e no painel da Sofia.

| `clinica` | `faixa` | `valor` |
|---|---|---|
| `escola` (clínica-escola) | `cheia` | `250` |
| `escola` | `200` | `200` |
| `escola` | `150` | `150` |
| `allos` (Clínica Allos) | `cheia` | `500` |

`forma`: `pix_automatico`, `cartao` ou `pix_mes`. Boleto não existe (A3).

### `POST /api/v1/cobranca/mensalidades/` — criar a mensalidade e o que mandar

- **Entrada:**
  ```json
  {"conversa": "<id da conversa na Sofia, até 120>",
   "pagador": {"nome": "<nome completo>", "cpf": "<11 dígitos>"},
   "forma": "pix_automatico", "clinica": "escola", "faixa": "cheia", "valor": "250.00",
   "paciente": null}
  ```
  `paciente` é opcional (id do paciente; quem já tem ficha). O CPF vai só com números e passa
  pela validação de dígitos.
- **O que faz:** acha o pagador pelo CPF ou cria o cliente no Asaas (só nome e CPF). Se a
  conversa já tem mensalidade `aguardando` com a mesma forma, o mesmo valor e o mesmo pagador,
  devolve a entrega dela, sem criar nada. Senão, encerra no Asaas as outras `aguardando` dessa
  conversa e cria a nova:
  - **Pix Automático:** autorização mensal em modo `MANUAL` (A39), começando um mês depois de
    hoje, com um QR imediato (válido por 48 h) que paga o 1º mês e autoriza os seguintes;
  - **cartão** e **Pix mês a mês:** assinatura mensal com o 1º vencimento hoje; a 1ª cobrança
    já nasce.
- **Saída `201` (a "entrega"):**
  ```json
  {"mensalidade": 33, "forma": "pix_automatico", "situacao": "aguardando",
   "pix_copia_e_cola": "<texto>", "pix_imagem": "<PNG em base64>", "link": null}
  ```
  - Pix Automático: `pix_copia_e_cola` e `pix_imagem` (o QR da autorização); `link` vazio.
  - Cartão: `link` (a fatura do Asaas, onde a pessoa põe o cartão); os campos de Pix vazios.
  - Pix mês a mês: `link` (a fatura, com o QR e o botão de copiar), `pix_copia_e_cola` e
    `pix_imagem` da cobrança em aberto.
  A entrega pedida de novo também volta `201`.
- **Entrega na conversa (A19):** copia-e-cola numa bolha separada mais a imagem do QR; cartão,
  o link.
- **Erros:** `400` (`{"valor": ["Valor fora da lista permitida."]}`, CPF inválido, forma,
  clínica ou faixa fora da lista); `502` `{"detail": "<mensagem do Asaas>"}` quando o Asaas
  recusa ou está fora do ar. Nesse caso a mensalidade não fica gravada no Hamilton (a criação é
  uma transação); o cliente do Asaas, se chegou a ser criado, fica e é reaproveitado no próximo
  pedido. Pedir de novo é seguro.
- **Guardar:** a Sofia guarda o `mensalidade` (id); é com ele que confere o pagamento e faz o
  cadastro.

### `GET /api/v1/cobranca/mensalidades/<mensalidade>/` — pagou?

- **Saída:** `{"mensalidade": 33, "forma": "cartao", "situacao": "ativa", "pago": true}`.
- `pago` é `true` quando alguma cobrança dessa mensalidade está `RECEIVED`, `CONFIRMED` ou
  `RECEIVED_IN_CASH`. Uma cobrança estornada (`REFUNDED`) deixa de contar.
- **Erros:** `404`.

### `GET /api/v1/cobranca/pacientes/<paciente_id>/mensalidade/` — a mensalidade do paciente

Para o modo paciente: segunda via, valor e dia do vencimento.

- **Saída:**
  ```json
  {"mensalidade": 33, "forma": "pix_mes", "clinica": "escola", "faixa": "cheia",
   "valor": "250.00", "dia_vencimento": 14,
   "cobranca": {"link": "<fatura>", "vencimento": "2027-01-14", "pago": false}}
  ```
  - A mensalidade em vigor é a mais recente que não está `encerrada`.
  - `dia_vencimento`: o da ficha do paciente; senão o dia do 1º pagamento; senão o da cobrança.
  - `cobranca` é a do ciclo: a não paga mais antiga já vencida; senão a última que venceu;
    senão a primeira a vencer; `null` se não há nenhuma.
- **Erros:** `404` (paciente não existe ou não tem mensalidade em vigor).

### `POST /api/v1/cobranca/pacientes/<paciente_id>/forma/` — trocar a forma de pagar

- **Entrada:** `{"forma": "cartao"}`.
- **O que faz:** tira do Asaas a assinatura (ou a autorização) anterior e cria a da forma
  nova, na mesma mensalidade, começando no próximo vencimento em aberto (ou no próximo do
  ciclo). Saindo do Pix Automático, remove antes as cobranças abertas dele, para não cobrar
  duas vezes. Pedir a forma que já está devolve a entrega dela, sem mexer no Asaas (serve
  também para pegar de novo o copia-e-cola do Pix do mês).
- **Saída `200`:** a entrega, no mesmo formato da criação. Indo para o Pix Automático, a
  mensalidade volta a `aguardando` até a nova autorização.
- **Erros:** `400` (forma inválida); `404`; `502` (Asaas). Se o Asaas falhar no meio (a
  anterior já saiu e a nova não ficou), o Hamilton abre uma pendência `forma_nao_trocada` para
  a coordenação e devolve `502`.

### `GET /api/v1/cobranca/cobrancas/em-aberto/` — o que não foi pago

Cobranças `PENDING` ou `OVERDUE` com vencimento até hoje, de mensalidades não encerradas e já
ligadas a paciente, por ordem de vencimento.

- **Saída:** lista; cada item:
  ```json
  {"cobranca": "<id no Asaas>", "forma": "pix_mes", "vencimento": "2027-01-14",
   "link": "<fatura>", "conversa": "<id da conversa>", "paciente_id": 501,
   "paciente": "<nome do paciente>", "terapeuta_id": 12}
  ```
  `terapeuta_id` é `null` se o paciente está no sentinela.
- A Sofia usa para o Pix do mês (no dia V, quem paga `pix_mes`) e para a mensalidade em aberto
  (V + 7: abre a pendência com chave `mensalidade_em_aberto:<cobranca>` para os três). A conta
  dos 7 dias é da Sofia.

### `POST /api/v1/cobranca/tarefas/pix-automatico/` — tarefa diária

- **Entrada:** `{}`. **Saída:** `{"criadas": 2}`.
- Como o Pix Automático está em modo `MANUAL` (A39), o Hamilton cria cada cobrança mensal:
  para cada mensalidade `pix_automatico` `ativa`, calcula o próximo vencimento (o dia do 1º
  pagamento, todo mês) e cria a cobrança quando faltam de 2 a 7 dias úteis (segunda a sexta;
  feriado conta como útil). O Asaas recusa com menos de 2 dias úteis.
- A Sofia chama **uma vez por dia**. Chamar de novo no mesmo dia não duplica. Falha numa
  mensalidade não para as outras (vai ao log do Hamilton).

---

## 5. Ponta a ponta

Ordem de oferta (A2): **Pix Automático → assinatura no cartão → Pix mês a mês.** Até o modelo
`pix_do_mes` ser aprovado na Meta, a Sofia oferece só Pix Automático e cartão (A25).

### Antes do link

A Sofia pede na conversa o nome completo e o CPF de quem paga (A7, A38) e manda ao Hamilton,
com a forma, a clínica, a faixa e o valor. O CPF é mascarado no histórico da Sofia logo depois
de lido e nunca vai para log (A18). **Diverge do pacote**, que diz "CPF só no checkout do
Asaas": o checkout do Asaas não faz Pix recorrente, e o Pix Automático exige o cliente criado
antes do QR.

### Pix Automático

1. `POST mensalidades/` com `forma: pix_automatico` → a Sofia manda o copia-e-cola e o QR.
2. A pessoa paga o QR no app do banco: isso paga o 1º mês e autoriza os seguintes.
3. O Asaas avisa: a cobrança do QR cai (`pago: true`); a autorização ativada leva a mensalidade
   a `ativa`. Recusada, vai a `recusada`: os meses seguintes não sairão sozinhos, e a Sofia
   oferece outra forma pela troca de forma.
4. Todo dia a Sofia chama a tarefa do Pix Automático; o Hamilton cria a cobrança do mês, e o
   banco da pessoa debita no vencimento.

A ativação real não é testável no sandbox (A39); ela é conferida na primeira autorização de
verdade.

### Cartão

1. `POST mensalidades/` com `forma: cartao` → a Sofia manda o `link` da fatura.
2. A pessoa põe o cartão na página do Asaas e paga o 1º mês. A assinatura cobra o mesmo
   cartão todo mês sozinha (o Asaas tenta de novo quando o cartão é recusado).
3. Caiu: `pago: true`, mensalidade `ativa`.

### Pix mês a mês

1. `POST mensalidades/` com `forma: pix_mes` → a Sofia manda o copia-e-cola, o QR e o link.
2. Todo mês o Asaas gera a cobrança da assinatura. No dia V, de manhã, a Sofia pega em
   `cobrancas/em-aberto` (ou em `pacientes/<id>/mensalidade`) o link e manda pelo modelo
   `pix_do_mes`. O copia-e-cola do mês sai pelo `POST …/forma/` com a mesma forma.

### Como a Sofia fica sabendo que pagou

Perguntando. Não há aviso do Hamilton para a Sofia.

- **Durante a venda:** quando a pessoa diz que pagou ou manda comprovante
  (`conferir_pagamento`), `GET mensalidades/<id>/`. `pago: true` → confirma e segue. `false` →
  `comprovante.em_conferencia`, nova consulta em 15 minutos, e, se ainda não caiu, pendência
  `pagamento_nao_aparece` para a coordenação.
- **Com a janela fechada** (`pagamento_recebido`): a Sofia consulta de tempos em tempos as
  mensalidades `aguardando` das conversas que esperam pagamento. Não há rota que liste "o que
  caiu desde tal hora": é uma consulta por mensalidade.
- **Depois da venda:** o que está em aberto vem de `cobrancas/em-aberto`; a pendência da
  mensalidade em aberto fecha sozinha quando a cobrança cai.

### Depois do pagamento

`POST /api/v1/sofia2/pacientes/` com o `mensalidade` (cadastro), e depois a marcação
(`hamilton.md`, 7.3). O pagamento que caiu antes do cadastro é lançado no Hamilton no momento do
cadastro; o 1º mês, lançado no sentinela, passa para o terapeuta na marcação.

### Fim do vínculo

Quando o terapeuta ou a coordenação registra uma quebra de vínculo que **não** é
"Solicitação de reencaminhamento" (troca de terapeuta), o Hamilton (`cobranca/signals.py`):
- marca como `cancelar` a mensalidade `ativa` do paciente;
- manda uma notificação "Cancelar assinatura no Asaas · <primeiro nome>" ao sino de quem é do
  setor "Coordenação" (sem ninguém nele, aos usuários staff).

**O cancelamento no Asaas é à mão** (A15, A23). Para não apagar uma mensalidade em aberto, a
coordenação inativa a assinatura (`status: INACTIVE`) em vez de removê-la (o `DELETE` apaga as
cobranças pendentes e vencidas; teste no sandbox de 15/12). Quando o Asaas avisa
`SUBSCRIPTION_INACTIVATED`/`SUBSCRIPTION_DELETED` ou o cancelamento da autorização, a
mensalidade vira `encerrada`. **Diverge do pacote**, que manda o código cancelar sozinho.

A troca de terapeuta e o [Não posso atender] gravam quebra do tipo reencaminhamento: a
mensalidade não muda, e a assinatura segue com o vínculo novo.

### Devolução da primeira mensalidade

A coordenadora faz o estorno no Asaas e cancela a assinatura, à mão. O aviso `REFUNDED` chega
pelo webhook: a cobrança passa a `REFUNDED` (o `pago` deixa de contar com ela) e a nota fiscal
pendente dela é cancelada. Não há rota para a Sofia pedir estorno.

### Neuro em até 5x (PR #156, na `main` desde 16/12/2026)

Não passa pela Sofia. A Sofia não fala de preço da neuro (A16, A22): leva a pessoa ao encontro
com a coordenadora do núcleo de neuro (`neuro_reuniao`). Depois da conversa, a coordenadora
gera a cobrança na tela do Hamilton `/api/v1/cobranca/neuro/nova/` (staff ou associado de um
setor com "neuro" no nome): paciente (ativo e com terapeuta), nome, CPF e CEP de quem paga,
valor total e parcelas (1 a 5). O Hamilton cria no Asaas uma cobrança no cartão, com
vencimento em 7 dias, parcelada sem juros para quem paga (a Allos paga a taxa, A29), e o link
aparece na lista `/api/v1/cobranca/neuro/` para ela mandar. No 1º aviso de parcela paga, o
webhook lança **um** `Pagamento` do valor total (origem `neuro`, nota pendente). O CEP do
formulário é validado, mas não é gravado no pagador (o cliente do Asaas é criado só com nome e
CPF).

O Stripe ficou fechado para gente nova no mesmo PR (A11): a Sofia nova não gera link de
Stripe. As assinaturas de Stripe que já existem continuam até a migração, que ainda não tem
data.

---

## 6. Como testar no sandbox

Com o Hamilton de teste com `ASAAS_PRODUCAO` desligado e `ASAAS_TESTE_API_KEY` preenchida, e só
dados fictícios (CPF válido gerado para teste, nunca de pessoa real).

1. **Criar:** `POST /api/v1/cobranca/mensalidades/` na forma que quer testar. Guarde o id da
   mensalidade.
2. **Achar a cobrança no Asaas:** pelo painel do sandbox (Cobranças), ou, para cartão e Pix mês
   a mês, pelo `link` da entrega. No Pix Automático, a cobrança do QR aparece no painel depois
   que o aviso de criação chega.
3. **Confirmar o pagamento**, de um destes jeitos:
   - **pela API do sandbox:** `POST https://api-sandbox.asaas.com/v3/payments/<id>/receiveInCash`
     (cabeçalho `access_token` com a chave do sandbox, corpo com `paymentDate` e `value`).
     A cobrança fica `RECEIVED_IN_CASH`, que conta como paga (testado em 14 e 15/12, inclusive
     com assinatura inativa). A chave do sandbox fica com quem cuida do Hamilton, nunca na
     Sofia;
   - **pelo painel do sandbox:** abrir a cobrança e confirmar o recebimento (o nome exato do
     botão no painel: a conferir);
   - **cartão:** pagar a fatura (`link`) com um cartão de teste do Asaas (números na
     documentação do sandbox: a conferir).
4. **Conferir:** o aviso chega ao webhook "Hamilton" do sandbox, e
   `GET /api/v1/cobranca/mensalidades/<id>/` passa a `pago: true`. Para testar o resto:
   cadastro (`/api/v1/sofia2/pacientes/`), marcação, `pacientes/<id>/mensalidade`, troca de
   forma e `cobrancas/em-aberto` (crie uma cobrança vencida e não pague).
5. **O que não dá para testar no sandbox:** a ativação do Pix Automático (exige uma segunda
   conta de sandbox, com saldo, para pagar o QR; A39). Por isso a mensalidade de Pix
   Automático fica `aguardando` no sandbox mesmo com a cobrança do QR paga.
6. **Limpar:** apagar no painel do sandbox as assinaturas e os clientes de teste.

---

## 7. Lacunas

1. **Começar mais tarde depois de pagar.** O pacote manda passar a próxima cobrança para um
   mês depois da data (e depois da primeira sessão marcada), mexendo também na cobrança que o
   Asaas já gerou. Não há rota para isso. O caminho conferido no sandbox existe (mudar a
   cobrança gerada com `POST /payments/{id}` e a assinatura com `PUT /subscriptions/{id}`;
   no Pix Automático, a data é do próprio Hamilton, A39), mas falta a porta.
2. **Vencimento no dia do 1º pagamento e a cobrança já gerada.** No 1º pagamento fora do dia,
   o Hamilton muda só o `nextDueDate` da assinatura. O teste de 15/12 mostrou que isso não
   mexe numa cobrança que o Asaas já tenha gerado. Se a do mês seguinte já existir, ela fica na
   data antiga: a conferir.
3. **Fim do vínculo é manual** (A15), contra o pacote, que manda o código cancelar. A
   decisão A23 fala também de uma pendência "Cancelar assinatura no Asaas" que fecha sozinha;
   o código só manda a notificação no sino (não abre `PendenciaEquipe`).
4. **CPF na conversa** (A7, A38) contra `nucleo/lgpd.md` (Q14, Q30) e a regra "CPF só no
   checkout". O pacote não foi atualizado; a Sofia nova segue o Hamilton.
5. **Nenhum aviso do Hamilton à Sofia.** O pagamento só é visto por consulta, mensalidade por
   mensalidade. Para o `pagamento_recebido` com a janela fechada, faltaria uma rota "pagas
   desde" ou um aviso do Hamilton (a decisão A6 dizia que o Hamilton avisaria a Sofia).
6. **Valores de parceiro.** `VALORES_PERMITIDOS` não tem a parte que a pessoa paga em cada
   parceiro, nem uma faixa de parceria: essas cobranças são recusadas com `400`.
7. **Pagamento feito por fora** (a coordenadora registra um Pix que caiu no banco): não há rota
   nem tela; é no painel do Asaas (`receiveInCash`), e o aviso atualiza o Hamilton.
8. **Pix do mês:** a entrega pronta (copia-e-cola) da cobrança do mês só sai pelo
   `POST …/forma/` com a mesma forma, o que é um uso indireto. `cobrancas/em-aberto` e
   `pacientes/<id>/mensalidade` só trazem o link.
9. **Pix Automático recusado:** a mensalidade fica `recusada`, sem pendência nem aviso; a
   Sofia precisa ver isso (pela `situacao`) para oferecer outra forma.
10. **Webhook com erro** volta `500` sem registro do aviso; o Asaas repete, mas uma falha
    persistente pode pausar a fila no Asaas. Monitorar no painel.
11. **Asaas de produção:** o webhook de produção, a conta bancária (estava `PENDING` em 15/12) e
    o desligamento do e-mail de cobrança vencida (A31) são configuração da equipe, fora do
    código: a conferir antes de ligar `ASAAS_PRODUCAO`.
