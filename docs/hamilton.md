# Hamilton: como a Sofia nova lê e grava dados

O Hamilton é o sistema de gestão da Allos (Django 5.2 + Django REST Framework, repositório
`hamilton-api`). A Sofia nova não guarda ficha de paciente, agenda, tags nem cobrança: lê e grava
tudo isso no Hamilton, pela API descrita aqui. O dinheiro (Asaas) também passa pelo Hamilton:
ver `asaas.md`.

Fonte: o código em `origin/main` do `hamilton-api`, conferido em 16/12/2026 (último merge:
`019f8a8`, PR #156). O que veio do PR #156 (neuro no Asaas, Stripe fechado para gente nova) já
está na `main` desde 16/12/2026. Arquivos principais: `principais/views_sofia2.py` (rotas),
`principais/portas_sofia2.py` (leituras), `principais/portas_sofia2_escrita.py` (escritas),
`principais/permissoes.py`, `principais/telefones.py`, `principais/encaminhamento.py`,
`cobranca/` (Asaas).

A Sofia nova não herda código nem regra da Sofia de hoje; herda só o contrato destas rotas.
Onde a especificação do pacote (`regras/`) e o Hamilton discordam, este documento diz o que o
Hamilton faz hoje e marca a divergência.

---

## 1. Endereço

| Ambiente | Endereço | Observação |
|---|---|---|
| Produção (hoje) | `https://hamilton-v2.onrender.com` | Render, região de Ohio. Banco PostgreSQL no Neon. |
| Cópia em Frankfurt | serviço `hamilton-frankfurt` no Render (região Frankfurt; `deploy/frankfurt.render.yaml`) | Mesma `main`, banco próprio (projeto Neon `hamilton-frankfurt`). O endereço `*.onrender.com` exato: a conferir no painel do Render. O Hamilton aceita o próprio endereço do serviço (`RENDER_EXTERNAL_HOSTNAME`). |
| Local | `http://localhost:8000` | Com `DATABASE_URL=` vazio, cai num SQLite local. |

Todas as rotas abaixo são relativas ao endereço. A Sofia guarda o endereço em
`HAMILTON_API_URL`.

`ALLOWED_HOSTS` está fixo no código para `hamilton-v2.onrender.com`, `localhost` e `127.0.0.1`,
mais o endereço do próprio serviço no Render. Outro domínio (próprio da Allos, por exemplo)
precisa entrar no código.

**Banco separado para a API antiga:** se o Hamilton tiver `SOFIA_API_DATABASE_URL`, as rotas
antigas de paciente (`/api/v1/pacientes/…`, seção 7) leem e gravam nesse outro banco. As rotas
`/api/v1/sofia2/…` e `/api/v1/cobranca/…` usam sempre o banco principal. Para o laboratório, use
uma cópia inteira do Hamilton (outro serviço, outro banco), não essa variável.

---

## 2. Login (JWT)

- **Obter o token:** `POST /authentication/token/` com `{"username": …, "password": …}`.
  Devolve `{"access": "<jwt>", "refresh": "<jwt>"}`. Credencial errada: `401`.
- **Usar:** cabeçalho `Authorization: Bearer <access>` em toda chamada.
- **Validade:** `access` vale 1 dia; `refresh`, 7 dias (`SIMPLE_JWT` em `app/settings.py`).
- **Não há rota de refresh** (`/authentication/token/refresh/` não existe). Quando uma chamada
  volta `401`, a Sofia pede um token novo com usuário e senha e repete a chamada uma vez. Duas
  conversas ao mesmo tempo não devem autenticar em dobro (uma trava em volta do login basta).
- **Variáveis da Sofia:** `HAMILTON_API_URL`, `HAMILTON_USERNAME`, `HAMILTON_PASSWORD`. Os
  valores ficam só no ambiente (Render), nunca no código nem nos logs.

O usuário da Sofia no Hamilton hoje é o `sofia-bot`.

---

## 3. Permissão

As rotas da Sofia usam a permissão `PodeUsarApiSofia` (`principais/permissoes.py`): exige
usuário autenticado **e** a permissão Django `principais.acessar_api_sofia` (grupo "API Sofia",
criado pela migração `0008`).

- Sem token, ou token vencido/inválido: `401`.
- Logado sem a permissão: `403`, com a mensagem "Este usuário não tem permissão para usar a API
  da Sofia (principais.acessar_api_sofia)."
- Superusuário passa em tudo (é assim que o `has_perm` do Django funciona). O `sofia-bot` é
  superusuário, e ficou decidido (Paulo, 15/12/2026) que continua assim. Na prática, a
  permissão só restringe se o usuário for rebaixado a comum e posto no grupo "API Sofia".

Exceções: `GET /api/v1/captacoes/` e `GET /api/v1/abordagens/` (cadastros de apoio) pedem só
usuário autenticado (`IsAuthenticated`). O webhook do Asaas não usa JWT (ver `asaas.md`).

---

## 4. Convenções

- **JSON** em tudo. Datas `AAAA-MM-DD`; data e hora em ISO 8601 com fuso
  (`2026-12-16T14:00:00-03:00`). O Hamilton trabalha no fuso de São Paulo.
- **Dia da semana** é número: `0` = segunda, `1` = terça, …, `6` = domingo.
- **Hora** é `"HH:MM"` nas respostas; nas entradas, `"HH:MM"` ou `"HH:MM:SS"`.
- **Erros:**
  - `400`: dado inválido, no formato do DRF: `{"campo": ["mensagem"]}` (ou
    `{"non_field_errors": [...]}`).
  - `404`: o registro do caminho não existe (`{"detail": "..."}`).
  - `409`: o pedido não cabe no estado atual. Corpo `{"detail": "<frase>"}`, escrita para a
    Sofia agir (por exemplo, "Esse horário não está mais livre. Mostre outros horários à
    pessoa.").
  - `502`: o Asaas falhou (só nas rotas de cobrança).
  - `500`: erro do Hamilton; repetir mais tarde.
- **Idempotência:** toda escrita de `/api/v1/sofia2/…` pode ser repetida sem duplicar nada (o
  docstring de `portas_sofia2_escrita.py` garante isso, e cada rota abaixo diz como). Na
  criação, `201` quer dizer "criei agora" e `200` quer dizer "já existia, devolvo o que há".
  Isso permite à Sofia repetir uma chamada que caiu no meio, sem guardar estado extra.
- **IDs:** `paciente_id` é o `pk_paciente`; `terapeuta_id` é o `pk_terapeuta` (não o do
  `Associado`); `pendencia_id` é o `pk_pendencia`; `mensalidade` é o `pk_mensalidade`.

---

## 5. O que o Hamilton nunca entrega à Sofia nova

As portas da Sofia-2 (`/api/v1/sofia2/…`) foram feitas para **não** devolver CPF, endereço,
e-mail nem data de nascimento de ninguém. Do terapeuta sai a idade em anos, quando há; o CPF de
quem paga fica só no `Pagador` do Hamilton e no Asaas e não volta em nenhuma resposta.

Atenção a duas rotas antigas que ainda devolvem mais do que isso:
- `GET /api/v1/pacientes/buscar/` devolve `email`, `endereco`, `dat_nascimento` e `observacao`
  do paciente (seção 7.1). A Sofia nova lê dali só o que precisa e descarta o resto, sem gravar
  nem mandar ao modelo.
- `GET /api/v1/captacoes/` e `/api/v1/abordagens/` devolvem a tabela inteira (sem dado pessoal).

O que a descoberta registrou (motivo, notas, formulação, preferências) **nunca** vai para o
Hamilton: nenhuma rota de escrita tem campo para isso, e o cadastro novo não aceita
`observacao`.

---

## 6. Telefones

Fonte: `principais/telefones.py`.

| Forma | Exemplo | Quando |
|---|---|---|
| Guardado, Brasil | `31988553344` | DDD + número, 10 ou 11 dígitos, **sem** `55` e sem `+` |
| Guardado, fora do Brasil | `+351912345678` | `+`, código do país e número (até 15 dígitos); `+55` nunca é estrangeiro |
| Destino de envio (WhatsApp) | `+5531988553344` | O que `contatos` devolve em `whatsapp` (E.164) |

- **Ao mandar** um telefone ao Hamilton (cadastro, busca), a Sofia pode mandar o número como o
  WhatsApp entrega (`5531988553344`): o Hamilton normaliza (`5531…` e `+55 31 …` viram
  `31…`; `00351…` vira `+351…`) e recusa com `400` o que não vira uma das duas formas.
- Um número de fora só é reconhecido com `+` ou `00` na frente. O número que chega do WhatsApp
  vem sem `+`; a Sofia põe o `+` quando o DDI não é `55`.
- **A busca por telefone compara o número guardado exatamente.** Ela não casa o mesmo celular
  com e sem o nono dígito (o WhatsApp às vezes entrega `5531 8855-3344` para `31 98855-3344`).
  Se a primeira busca não achar nada e o número for brasileiro com 10 dígitos, a Sofia tenta
  também com o `9` depois do DDD (e o contrário). O Hamilton tem a função `chave()` que faz
  esse casamento, mas a rota de busca não a usa.
- **Dentro da Sofia, as duas formas são o mesmo número** (23/12): a equipe, os avisos dela, a
  conversa e a trava (`sem_nono_digito`, `formas_do_numero`). A resposta sai para o número de
  onde a pessoa escreveu.

---

## 7. Rotas

### 7.1 Reconhecimento: quem está escrevendo

#### `GET /api/v1/pacientes/buscar/?telefone=<número>`

Fichas de paciente com esse telefone, a mais nova primeiro. Rota antiga, mantida.

- **Entrada:** `telefone` (qualquer formato; normalizado como na seção 6). Vazio devolve `[]`.
- **Saída:** lista; cada item:
  `pk_paciente`, `nome`, `telefone`, `dat_nascimento`, `contato_apoio`, `email`, `endereco`,
  `observacao`, `status_atendimento` (`AGUARDANDO_INICIO`, `ATIVO`, `PAUSADO`, `FINALIZADO`),
  `vlr_sessao`, `tipo_pagamento` (`manual`, `stripe`, `parceria`).
- **Limites:** procura só no campo `telefone` do paciente. Não acha pelo
  `responsavel_telefone` (responsável do menor) nem pelo `contato_apoio`. Não diz quem é o
  terapeuta (use `vinculo`, 7.3). Devolve dados que a Sofia nova não deve usar (seção 5).
- **Erros:** `401`, `403`.

#### `GET /api/v1/terapeutas/por-telefone/?telefone=<número>`

Se o número é de um terapeuta ativo.

- **Saída `200`:** `{"terapeuta": true, "terapeuta_id": 12, "nome": "<nome completo>"}`.
- **Saída `404`:** `{"terapeuta": false}` (não é terapeuta; `404` aqui é resposta normal).
- Não reconhece supervisor nem coordenação. Para esses, a Sofia compara o número com os de
  `GET /api/v1/sofia2/terapeutas/contatos/` (7.2), que traz terapeutas, supervisores e
  coordenação já no formato de envio.

### 7.2 Portas de leitura da Sofia-2

Todas `GET`, todas com `PodeUsarApiSofia`, todas em `principais/portas_sofia2.py`. Nenhuma
escreve nada. O terapeuta sentinela (seção 8) nunca aparece nelas.

#### `GET /api/v1/sofia2/horarios-livres/?modalidade=<online|presencial>&clinica=<nome>`

Horários semanais livres, de 1 hora, de cada terapeuta que pode receber paciente novo.

- **Entrada (opcional):**
  - `modalidade`: `online` ou `presencial`. Híbrido atende os dois. Valor desconhecido não
    filtra.
  - `clinica`: o nome da clínica do terapeuta (campo `Clinica.clinica`, comparado sem
    diferenciar maiúsculas). Os nomes exatos cadastrados: a conferir na tabela de clínicas.
- **Quem entra:** terapeuta ativo, sem a tag `RECICLAGEM` e com menos pacientes ativos do que o
  `pacientes_max` (sem máximo, entra sempre). É a mesma regra de
  `encaminhamento.candidatos`. Terapeuta sem nenhum horário livre não aparece.
- **Saída:** lista; cada item:
  ```json
  {"terapeuta_id": 12, "primeiro_nome": "Ana", "clinica": "<nome>", "modalidade": "Online",
   "horarios": [{"dia_semana": 0, "hora_inicio": "09:00", "hora_fim": "10:00"}, …]}
  ```
- **Como ler os horários:** são horários da semana (não datas). Cada início anda de meia em
  meia hora dentro de um trecho livre, então há horários que se sobrepõem (`09:00` e `09:30`
  no trecho 09:00–11:00). "Livre" já desconta as sessões semanais e os blocos de atividade
  da agenda. A data da primeira sessão é o próximo dia daquela semana a partir de amanhã (é o
  que a marcação usa se a Sofia não mandar data).
- **O que não filtra:** tags, gênero, abordagem, faixa, Prioridade. A Sofia cruza com
  `perfis` e aplica a ordem da escolha (especificação da terapia, etapa 11).

#### `GET /api/v1/sofia2/terapeutas/perfis/`

Perfil e tags de cada terapeuta ativo (inclusive quem não está recebendo paciente novo).

- **Saída:** lista; cada item:

  | Campo | O que é |
  |---|---|
  | `terapeuta_id` | id do terapeuta |
  | `primeiro_nome` | primeiro nome |
  | `homem_mulher` | `M`, `F` ou `O` (sexo do cadastro do associado) |
  | `idade` | idade em anos, ou `null` |
  | `clinica`, `modalidade`, `abordagem` | nomes dos cadastros |
  | `atende_presencial` | modalidade presencial ou híbrida |
  | `prioridade`, `poucos_horarios` | tags calculadas (abaixo); no máximo uma é `true` |
  | `lotacao_da_troca` | `true` se o valor veio da troca manual ou da tag marcada, não da conta |
  | `lotacao_trocada` | o sinal da troca manual (texto) quando ela difere da conta, senão `null` |
  | `pacientes_max` | casos combinados (pode ser `null`) |
  | `casos_atuais` | pacientes ATIVO pagando a partir de R$ 200, ou de parceria (a conta da tela de controle de terapeutas) |
  | `aceita_paciente_novo` | se entra em `horarios-livres` (regra acima) |
  | `atende_clinica_allos` | tem a tag "Atende na Clínica Allos" (em "Tags atuais" ou "Apto a") |
  | `novato` | tem a tag "Novato" em "Tags atuais" |
  | `nao_atende` | lista do que vem depois de "Não atende " nas tags de perfil (ex.: `["criança"]`) |
  | `tags_perfil` | nomes de todas as tags de perfil (atuais e "apto a") |
  | `tags`, `tags_apto` | as outras tags (atividades), atuais e "apto a" |

- **Tags de perfil** (`Tag.perfil = true`): descrevem quem atende e não aparecem na grade de
  horários. A migração criou "Atende na Clínica Allos", "Novato", "Não atende criança",
  "Não atende adolescente" e "Não atende idoso", sem marcar ninguém; a equipe marca no painel
  de terapeutas. Temas com experiência entram como tags de perfil criadas pela equipe e
  aparecem em `tags_perfil`.
- **Prioridade e Poucos horários (calculadas):** com `pacientes_max` preenchido, Prioridade
  quando `casos_atuais` < 50% do máximo; Poucos horários quando > 75%. Vale, nesta ordem: a
  troca manual registrada no terapeuta (`lotacao_manual`: Prioridade, Poucos horários ou
  "Nenhuma das duas", com quem, quando e motivo, sem prazo); a tag "Prioridade" ou "Poucos
  horários" marcada em "Tags atuais" (com as duas, Poucos horários vence); a conta. O sinal
  (`lotacao_trocada`) é "Trocada à mão por {quem} em {dd/mm/aaaa}: {motivo}." ou, para tag
  marcada, "Marcada nas tags do terapeuta, não pela conta dos casos.".
- **Faixas:** o R$ 200 precisa de terapeuta com `prioridade`; o R$ 150, de `prioridade` e
  `novato`; nos dois, com horário livre. A conta da vaga (casos livres menos reservas abertas)
  é da Sofia.
- As explicações de cada tag (o texto do "passar o mouse", `fluxos/terapia/hamilton-tags.md`)
  estão no Hamilton (`EXPLICACOES_TAGS` e a descrição de cada tag), não nesta resposta.

#### `GET /api/v1/sofia2/terapeutas/contatos/`

WhatsApp de cada terapeuta ativo, do supervisor dele e da coordenação.

- **Saída:** lista; cada item:
  ```json
  {"terapeuta_id": 12,
   "terapeuta": {"nome": "<nome completo>", "whatsapp": "+5531…"},
   "supervisor": {"nome": "<nome completo>", "whatsapp": "+5531…"},
   "coordenacao": [{"nome": "<nome completo>", "whatsapp": "+5531…"}]}
  ```
- `whatsapp` vem pronto para envio (E.164) ou `null` se o número cadastrado é inválido.
- Supervisor = o decano do terapeuta (`fk_decano`, obrigatório no cadastro).
- Coordenação = associados ativos do setor "Coordenação" (criado pela migração `0024`). A mesma
  lista se repete em cada item.

#### `GET /api/v1/sofia2/pacientes/<paciente_id>/vinculo/`

A relação atual do paciente com o terapeuta.

- **Saída:**
  ```json
  {"paciente_id": 501, "status_atendimento": "AGUARDANDO_INICIO",
   "terapeuta_atual": "Ana", "primeira_sessao_realizada": false, "primeira_sessao_em": null,
   "houve_quebra": false, "ultima_quebra": null}
  ```
  - `terapeuta_atual`: primeiro nome, ou `null` se está no sentinela (sem terapeuta).
  - `primeira_sessao_realizada` / `primeira_sessao_em`: se o terapeuta já registrou no
    Hamilton a primeira consulta **desta relação** (a primeira depois da última quebra de
    vínculo entre os dois), e a data. É o sinal de "a sessão aconteceu" do acompanhamento.
  - `ultima_quebra`: `{"tipo": …, "momento": …, "em": "AAAA-MM-DD"}`. `tipo` é `alta`,
    `desistencia`, `não responde` ou `Solicitação de reencaminhamento` (troca de terapeuta,
    que não é saída); `momento` é "Antes da primeira sessão", "Na primeira sessão" ou "Depois
    da primeira sessão".
- **Situação no dia 60** (A em terapia, B saiu, C não começou): não vem pronta; a Sofia
  deriva daqui (por exemplo: ATIVO com primeira sessão realizada → A; quebra que não é troca
  depois de uma sessão → B; nenhuma sessão → C). A regra exata: a conferir com a equipe.
- **Erros:** `404` se o paciente não existe.

### 7.3 Portas de escrita da Sofia-2

Todas `POST` (a troca também tem `DELETE`), com `PodeUsarApiSofia`, em
`principais/portas_sofia2_escrita.py`.

#### `POST /api/v1/sofia2/pacientes/` — cadastro depois do pagamento

Cria (ou atualiza) a ficha do paciente da mensalidade e liga a mensalidade a ela. Só depois de
existir uma mensalidade (`POST /api/v1/cobranca/mensalidades/`, ver `asaas.md`).

- **Entrada:**

  | Campo | Obrigatório | O que é |
  |---|---|---|
  | `mensalidade` | sim | id da mensalidade (`pk_mensalidade`) |
  | `nome` | sim | nome do paciente (até 255) |
  | `telefone` | sim | WhatsApp do paciente (seção 6) |
  | `paciente` | não | id de uma ficha que já existe (quem volta); sem ele, cria |
  | `dat_nascimento` | não | `AAAA-MM-DD` |
  | `contato_apoio` | não | telefone |
  | `responsavel_nome`, `responsavel_telefone` | não | responsável do menor |
  | `captacao` | não | id da captação (`GET /api/v1/captacoes/`) |
  | `dia_vencimento` | não | 1 a 31 |

- **O que faz:** na ficha nova, o terapeuta é o sentinela; clínica, modalidade e captação vêm
  dos padrões do Hamilton (`SOFIA_DEFAULT_CLINICA_ID`, `SOFIA_DEFAULT_MODALIDADE_ID`, captação
  "Não sei"), e a `captacao` enviada substitui a padrão. `vlr_sessao` recebe o valor da
  mensalidade. `dia_vencimento` = o enviado, ou o dia do primeiro pagamento, ou o que a ficha
  já tinha. Clínica, faixa, valor, forma e o cliente do Asaas ficam na mensalidade, não na
  ficha. Um pagamento que caiu antes do cadastro é lançado no Hamilton nesse momento.
- **Saída:** `{"paciente_id": 501}`, com `201` (criou) ou `200` (já existia ou foi atualizada).
- **Idempotência:** repetir com a mesma `mensalidade` atualiza a mesma ficha (a mensalidade já
  aponta para ela).
- **Erros:** `400` (campo inválido, telefone inválido); `404` (mensalidade não existe);
  `409` "Essa mensalidade já é de outro paciente." (mandou `paciente` diferente do que a
  mensalidade já tem).
- **Não aceita** motivo, observações, preferência de terapeuta nem nada da descoberta.

#### `POST /api/v1/sofia2/pacientes/<paciente_id>/marcacao/` — reserva do horário e vínculo

A pessoa escolheu um horário da lista: o Hamilton reserva, grava o vínculo com o terapeuta e a
data da primeira sessão, tudo de uma vez.

- **Entrada:** `terapeuta` (id), `dia_semana` (0–6), `hora_inicio` (`"HH:MM"`), e opcional
  `dat_primeira_sessao` (`AAAA-MM-DD`, tem de cair no `dia_semana`; sem ela, o próximo desse
  dia a partir de amanhã).
- **O que faz:** trava o terapeuta (duas conversas no mesmo horário não passam as duas);
  confere que ele ainda recebe paciente novo e que o horário está livre; cancela pedidos de
  encaminhamento abertos do paciente; cria o encaminhamento já aceito; grava o terapeuta no
  paciente, a sessão semanal na agenda e o registro de `Match`; paciente `PAUSADO` volta a
  `AGUARDANDO_INICIO`; o pagamento do primeiro mês, lançado no sentinela, passa para o
  terapeuta. Se havia troca pedida (abaixo), encerra antes o vínculo antigo, na mesma
  transação.
- **Saída:**
  ```json
  {"paciente_id": 501, "terapeuta_id": 12, "primeiro_nome": "Ana", "dia_semana": 0,
   "hora_inicio": "09:00", "dat_primeira_sessao": "2026-12-21"}
  ```
  `201` (marcou agora) ou `200` (essa mesma marcação já existia: mesmo terapeuta, dia e hora).
- **Erros:**
  - `400` `{"dat_primeira_sessao": ["<data> não é <dia>"]}`: data fora do dia da semana.
  - `404`: paciente não existe.
  - `409` "Esse horário não está mais livre. Mostre outros horários à pessoa." (o horário foi
    tomado, ou o terapeuta deixou de receber paciente novo).
  - `409` "O paciente já tem terapeuta. Para mudar, peça a troca antes."
  - `409` "O paciente já é desse terapeuta." (troca pedida para o mesmo terapeuta).

#### `POST /api/v1/sofia2/pacientes/<paciente_id>/primeira-sessao/` — data e hora combinadas

O terapeuta contou o dia e a hora que combinou com a pessoa.

- **Entrada:** `{"dat_primeira_sessao": "2026-12-22T19:00:00-03:00"}` (data e hora ISO, com
  fuso).
- **Saída:** `{"paciente_id": 501, "dat_primeira_sessao": "<data e hora local ISO>"}`.
- Grava na marcação do vínculo atual (data e hora; segundos zerados). Não confere o dia da
  semana. Repetir com o mesmo valor não muda nada.
- **Erros:** `400` (data e hora inválida); `404`; `409` "O paciente não tem marcação com o
  terapeuta atual.".

#### `POST` e `DELETE /api/v1/sofia2/pacientes/<paciente_id>/troca/` — troca de terapeuta

- **`POST {}`:** registra o pedido de troca (`dat_troca_pedida`). O vínculo atual **não**
  acaba aqui: acaba na próxima marcação com outro terapeuta, na mesma transação, para a pessoa
  nunca ficar sem terapeuta se o horário novo for tomado. Pedir de novo não muda nada.
  - **Saída:** `{"terapeuta_anterior": 12, "primeira_sessao_realizada": false}` (o id do
    terapeuta atual e se a primeira sessão desta relação já foi registrada).
  - **Erros:** `404`; `409` "O paciente não tem terapeuta. Para escolher um, use a marcação.".
- **`DELETE`:** a pessoa desistiu da troca; o pedido sai. Saída
  `{"paciente_id": 501, "troca_pedida": false}`. Sempre `200` se o paciente existe.
- **Na marcação com o novo terapeuta**, o Hamilton grava uma quebra de vínculo do tipo
  "Solicitação de reencaminhamento" (cancelador "paciente", motivo "Troca de terapeuta pela
  Sofia.", momento antes ou depois da primeira sessão). Esse tipo **não** marca a mensalidade
  para cancelar: a assinatura continua a mesma. Antes da primeira sessão, as pendências abertas
  do terapeuta antigo sobre esse paciente fecham ("Troca de terapeuta antes da primeira
  sessão."); depois da primeira sessão, ficam.

#### `POST /api/v1/sofia2/pendencias/` — abrir pendência

Toda mensagem que pede uma ação à equipe abre uma pendência no Hamilton (tabela
`pendencias_equipe`, modelo `PendenciaEquipe`).

- **Entrada:**

  | Campo | Obrigatório | O que é |
  |---|---|---|
  | `chave` | sim | identificador da Sofia (até 120), único; torna a abertura idempotente |
  | `tipo` | sim | o tipo (até 40), ex.: `paciente_novo`, `confirmacao`, `mensalidade_em_aberto`, `chamado_coordenadora`, `pedido_dados` |
  | `descricao` | sim | o que é, em uma linha (até 255) |
  | `quem` | sim | `terapeuta`, `supervisor`, `coordenacao` ou `encarregado_dados` |
  | `terapeuta` | quando `quem` é `terapeuta` ou `supervisor` | id do terapeuta (no caso do supervisor, o terapeuta supervisionado) |
  | `paciente` | não | id do paciente |
  | `dat_prazo` | sim | data e hora ISO com fuso |

- **Saída: o formato único de pendência**, igual em todas as rotas de pendência:
  ```json
  {"pendencia_id": 7, "chave": "…", "tipo": "…", "descricao": "…", "quem": "terapeuta",
   "terapeuta_id": 12, "paciente_id": 501, "prazo": "<ISO>", "aberta": true,
   "fechada_em": null, "resolucao": ""}
  ```
  `201` (abriu agora) ou `200` (já havia uma com essa `chave`; devolve a que existe, **sem**
  mudar nenhum campo, nem reabrir se estiver fechada).
- **Erros:** `400` (campo inválido; `{"terapeuta": ["Diga de qual terapeuta."]}`).
- **Chaves com significado para o Hamilton:** o pagamento que cai no Asaas fecha sozinho as
  pendências abertas com chave `mensalidade_em_aberto:<id da cobrança no Asaas>` e
  `mensalidade_ja_foi_pago:<id da cobrança no Asaas>` (resolução "Pagamento confirmado pelo
  Asaas."). O id da cobrança é o campo `cobranca` de `GET /api/v1/cobranca/cobrancas/em-aberto/`.
  As outras chaves são livres; convém que levem tipo, paciente e o que distingue uma da outra
  (ex.: `paciente_novo:<paciente>:<terapeuta>:<data>`), para que repetir a chamada não abra
  outra.
- **O Hamilton só guarda.** Prazo, subida de nível (terapeuta → supervisor → coordenação),
  envio dos modelos da Meta e lembretes são da Sofia. Para subir de nível, a Sofia abre outra
  pendência (outra chave, outro `quem`) e fecha a anterior, ou só abre a nova: a conferir no
  desenho da Sofia.

#### `POST /api/v1/sofia2/pendencias/<pendencia_id>/fechar/`

- **Entrada:** `{"resolucao": "<uma linha, até 255>"}` (obrigatório).
- **Saída:** o formato único, mais `"ja_estava_fechada": true|false`. Vale o primeiro
  fechamento: fechar de novo não muda data nem resolução.
- **Erros:** `400` (sem resolução); `404`.

#### `POST /api/v1/sofia2/pendencias/<pendencia_id>/liberar/` — [Não posso atender]

O terapeuta da pendência não pode atender o paciente dela.

- **Entrada:** `{}`.
- **O que faz:** se o paciente ainda é desse terapeuta, encerra o vínculo como quebra do tipo
  "Solicitação de reencaminhamento" (cancelador "terapeuta", motivo "O terapeuta não pode
  atender (Sofia)."): o paciente volta ao sentinela (`PAUSADO`, origem `REENCAMINHADO`), o
  horário sai da agenda do terapeuta e a mensalidade **não** é cancelada. Fecha as pendências
  abertas desse terapeuta sobre esse paciente ("O terapeuta não pode atender."). Repetir não
  muda nada.
- **Saída:** `{"liberado": true}`.
- **Erros:** `404`; `409` "Essa pendência não é de um terapeuta sobre um paciente." (pendência
  sem terapeuta ou sem paciente).
- Depois disso, a coordenadora escolhe outro terapeuta; para a Sofia marcar com ele, o
  paciente já está no sentinela, então basta a marcação (sem pedido de troca).

### 7.4 Cobrança (resumo; detalhes em `asaas.md`)

| Método e caminho | Para quê |
|---|---|
| `POST /api/v1/cobranca/mensalidades/` | cria a mensalidade e devolve o que mandar à pessoa (QR do Pix ou link) |
| `GET /api/v1/cobranca/mensalidades/<id>/` | `pago`: se alguma cobrança dela caiu (é assim que a Sofia confere o pagamento) |
| `GET /api/v1/cobranca/pacientes/<paciente_id>/mensalidade/` | forma, valor, dia do vencimento e a cobrança do ciclo (link e se está paga) |
| `POST /api/v1/cobranca/pacientes/<paciente_id>/forma/` | troca a forma de pagar |
| `GET /api/v1/cobranca/cobrancas/em-aberto/` | cobranças não pagas vencidas ou vencendo hoje |
| `POST /api/v1/cobranca/tarefas/pix-automatico/` | tarefa diária: cria as cobranças do Pix Automático |

### 7.5 Cadastros de apoio

- `GET /api/v1/captacoes/`: as captações (origens), com todos os campos: `pk_captacao`, `nome`,
  `is_active`, `is_parceria`, `vlr_sessao`, datas. O id vai no `captacao` do cadastro.
  `IsAuthenticated` (a mesma rota aceita `POST`; a Sofia não usa).
- `GET /api/v1/abordagens/`: as abordagens clínicas. `IsAuthenticated`.

### 7.6 Rotas antigas que existem e a Sofia nova provavelmente não usa

Ficam aqui para ninguém criar outra igual. Contrato completo no código.

| Rota | O que é | Para a Sofia nova |
|---|---|---|
| `POST /api/v1/pacientes/` | cria paciente "lead" sem terapeuta, com `PacienteIntakeSerializer` (aceita `email`, `endereco`, `observacao`) | Substituída pelo cadastro depois do pagamento (7.3). Único caminho hoje para quem não tem mensalidade (parceiro que paga tudo): ver lacunas. |
| `PATCH /api/v1/pacientes/<id>/atualizar/` | atualiza a ficha antiga | Idem. |
| `GET /api/v1/pacientes/status-primeira-consulta/?ids=1,2` | primeira consulta realizada, saída registrada, terapeuta com telefone | `vinculo` cobre o mesmo, por paciente. |
| `GET /api/v1/lembretes/agenda-do-dia/`, `GET …/pendencias-semana/`, `POST …/enviados/`, `POST …/detalhe/` | lembretes de agenda dos terapeutas (`principais/lembretes.py`); vazios enquanto `LEMBRETES_TERAPEUTAS_ATIVOS` estiver desligado | O pacote mantém os modelos dos lembretes de agenda; se a Sofia nova os mandar, usa estas rotas. |
| `/api/v1/encaminhamentos/…` | encaminhamento assistido (proposta, aceite do terapeuta) | Sai: a marcação direta substitui. |
| `/api/v1/avaliacoes/…` | pesquisas antigas (linha de base, pós-sessão, encerramento) | O pacote tira as pesquisas; o sinal da sessão vem de `vinculo`. |
| `/api/v1/contratos/…` | contrato assinado (Autentique) | Sai na venda nova. |

---

## 8. Terapeuta sentinela (73)

"Sem terapeuta agora" é um registro de terapeuta que não é gente: o sentinela, id
`SOFIA_TERAPEUTA_SENTINELA_ID` (padrão `73`), identificado também pelo texto
"[SENTINELA] Sem terapeuta" nas observações (`principais/sentinela.py`).

- O paciente cadastrado pela Sofia nasce nele e sai dele na marcação.
- Toda quebra de vínculo (inclusive troca e [Não posso atender]) põe o paciente de volta nele,
  com `status_atendimento = PAUSADO` e origem `REENCAMINHADO` (signal de `Altadesistencia`).
- As portas da Sofia-2 nunca o mostram: não está em `horarios-livres`, `perfis` nem
  `contatos`; em `vinculo`, aparece como `terapeuta_atual: null`; em `cobrancas/em-aberto`,
  como `terapeuta_id: null`.
- O primeiro mês pago antes da marcação fica lançado no sentinela até a marcação, que passa o
  lançamento para o terapeuta.

---

## 9. O que a especificação pede × rota do Hamilton

| O que a especificação pede | Fonte no pacote | Rota | Situação |
|---|---|---|---|
| Fichas pelo telefone (reconhecimento) | núcleo, Hamilton | `GET /api/v1/pacientes/buscar/` | Parcial: só o telefone do paciente; devolve dados demais (seção 5) |
| Reconhecer terapeuta, supervisor e coordenação | núcleo, Chegada; terapia, Modo equipe | `GET /api/v1/terapeutas/por-telefone/` + `GET /api/v1/sofia2/terapeutas/contatos/` | Atende (supervisor e coordenação pela lista de contatos) |
| Contatos da equipe e quem supervisiona cada terapeuta | núcleo, Hamilton; acompanhamento, Hamilton | `GET /api/v1/sofia2/terapeutas/contatos/` | Atende |
| Agenda: horários livres para paciente novo | terapia, Hamilton | `GET /api/v1/sofia2/horarios-livres/` | Atende |
| Perfil (clínica, gênero, idade, abordagem, temas, idades que atende, casos combinados) e tags | terapia, Hamilton; `hamilton-tags.md` | `GET /api/v1/sofia2/terapeutas/perfis/` | Atende; temas e "não atende" dependem de a equipe marcar as tags de perfil |
| Prioridade e Poucos horários calculadas, com troca manual e sinal | terapia, Hamilton | `perfis` (`prioridade`, `poucos_horarios`, `lotacao_trocada`) | Atende |
| Vaga nas faixas R$ 200 e R$ 150 | terapia, Etapa 8 | `perfis` + `horarios-livres` | Atende; a conta e as reservas são da Sofia |
| Link de pagamento no valor do fluxo | núcleo, Asaas; terapia, Pagamento | `POST /api/v1/cobranca/mensalidades/` | Atende, mas pede nome e CPF de quem paga (divergência, ver lacunas) |
| Conferir o pagamento (`conferir_pagamento`) | núcleo, Anexo e comprovante | `GET /api/v1/cobranca/mensalidades/<id>/` | Atende (`pago`) |
| Cadastro depois do pagamento, sem nada da descoberta | terapia, Hamilton | `POST /api/v1/sofia2/pacientes/` | Atende quem tem mensalidade |
| Marcação da primeira sessão e vínculo | terapia, Hamilton | `POST …/marcacao/` | Atende |
| Data e hora da primeira sessão (`registrar_primeira_sessao`) | terapia, Modo equipe | `POST …/primeira-sessao/` | Atende |
| Registro de que a sessão aconteceu | acompanhamento, Hamilton | `GET …/vinculo/` (`primeira_sessao_realizada`) | Atende |
| Troca de terapeuta sem mexer na assinatura | terapia, Hamilton; `troca.md` | `POST`/`DELETE …/troca/` + `…/marcacao/` | Atende |
| [Não posso atender] libera o horário e fecha as pendências | terapia, Etapa 11 | `POST /api/v1/sofia2/pendencias/<id>/liberar/` | Atende |
| Pendências: abrir, fechar sozinha, fechar quando a pessoa conta | núcleo, Pendências | `POST /api/v1/sofia2/pendencias/`, `…/fechar/` | Atende a parte da Sofia |
| Pendência fecha quando alguém resolve no Hamilton | núcleo, Pendências | nenhuma | Lacuna |
| Mensalidade em aberto (V + 7) e fechamento quando o pagamento cai | terapia, Mensalidades | `GET /api/v1/cobranca/cobrancas/em-aberto/` + pendência com chave `mensalidade_em_aberto:<cobrança>` | Atende |
| [Já foi pago] vira pendência da coordenadora | terapia, Mensalidades | pendência com chave `mensalidade_ja_foi_pago:<cobrança>` | Atende |
| Segunda via, valor e dia do vencimento (modo paciente) | terapia, Modo paciente | `GET /api/v1/cobranca/pacientes/<id>/mensalidade/` | Atende |
| Trocar a forma de pagar | terapia, Modo paciente | `POST /api/v1/cobranca/pacientes/<id>/forma/` | Atende |
| Pix do mês | terapia, Mensalidades | `cobrancas/em-aberto` ou `pacientes/<id>/mensalidade` (link da fatura) | Atende (o envio é da Sofia) |
| Mudar a data da próxima cobrança (quem paga e começa mais tarde) | terapia, Mensalidades | nenhuma | Lacuna |
| Fim do vínculo cancela a assinatura (menos na troca) | terapia, Pagamento | automático no Hamilton: marca "cancelar" e avisa a coordenação | Diverge: o cancelamento no Asaas é à mão (decisão A15) |
| Vínculo ativo ou encerrado, com motivo | terapia, Hamilton | `GET …/vinculo/` (`ultima_quebra`) | Atende |
| Situação de cada paciente no dia 60 | acompanhamento, Hamilton | `GET …/vinculo/` | Parcial: a Sofia deriva A/B/C |
| Pedido sobre os próprios dados (encarregado, 15 dias) | núcleo, Pendências | `POST /api/v1/sofia2/pendencias/` com `quem: encarregado_dados` | Atende |
| Chamado da coordenadora como pendência | núcleo, Passagem para a coordenadora | `POST /api/v1/sofia2/pendencias/` com `quem: coordenacao` | Atende a abertura |
| Fechar o chamado no Hamilton devolve a conversa à Sofia | núcleo, Passagem para a coordenadora | nenhuma | Lacuna |
| Responsável do menor (nome e WhatsApp) | terapia, Hamilton (Conferir) | cadastro (`responsavel_nome`, `responsavel_telefone`) | Grava; não é achado pela busca por telefone |
| Quem atende criança | terapia, Hamilton (Conferir) | `perfis` (`nao_atende`, tag "Não atende criança") | Atende, se a equipe marcar |
| Captação de cada parceiro | núcleo e parceiros, Hamilton | `GET /api/v1/captacoes/` | Parcial: sem o link de WhatsApp reconhecível |
| Parceiro e declaração de vínculo no cadastro | parceiros, Hamilton | nenhuma | Lacuna |
| Pedido de férias dos terapeutas ("como hoje") | terapia, Modo equipe | nenhuma no Hamilton | A conferir (hoje mora na Sofia antiga) |
| Neuro | neuro | nenhuma da Sofia: a coordenadora gera a cobrança na tela do Hamilton | Por decisão (A16, A22, A27) |

---

## 10. Lacunas

O que a especificação pede e o Hamilton ainda não tem, ou tem de outro jeito.

1. **Sem rota de refresh do token.** Quando o `access` vence, a Sofia faz login de novo com
   usuário e senha. Funciona; só não usa o `refresh`.
2. **Busca por telefone incompleta.** Não acha pelo telefone do responsável nem do contato de
   apoio, não casa o número com e sem o nono dígito e não diz quem é o terapeuta. O pacote quer
   "as fichas com este telefone, e de quem é o número em cada uma". Falta uma porta
   `/api/v1/sofia2/…` de reconhecimento que procure nos três campos, use `telefones.chave()`,
   diga de quem é o número e não devolva e-mail, endereço, nascimento nem observação.
3. **Data marcada da primeira sessão não volta numa leitura.** `vinculo` só diz se a primeira
   sessão foi registrada. A data e a hora marcadas (e uma remarcação que o terapeuta faça no
   Hamilton) só aparecem na resposta da marcação e da `primeira-sessao`. Se o terapeuta mudar
   no Hamilton, a Sofia não fica sabendo, e a confirmação sai 2 horas depois do horário errado.
4. **Pendências: nenhuma leitura e nenhuma tela.** Não há `GET` de pendência nem tela ou admin
   no Hamilton para a equipe ver, marcar resolvida ou fechar um chamado. Logo, "quem resolveu
   marca no Hamilton" e "fechar o chamado no Hamilton devolve a conversa" ainda não existem.
   Hoje só a Sofia fecha (e o pagamento do Asaas, para as duas chaves de mensalidade).
5. **Nível da pendência.** O modelo tem um `quem` só, sem nível nem histórico de subida. A
   subida (terapeuta → supervisor → coordenação) fica toda na Sofia; no Hamilton aparece como
   pendências separadas.
6. **Mudar a data da próxima cobrança** (quem paga e só começa daqui a mais de duas semanas):
   não há rota. Ver `asaas.md`.
7. **Fim do vínculo não cancela sozinho.** O pacote manda o código cancelar a assinatura e o
   Pix Automático; a decisão A15 trocou isso por aviso à coordenação, que cancela à mão no
   Asaas. A Sofia não precisa fazer nada, mas o texto ao paciente não pode prometer que a
   cobrança parou na hora.
8. **CPF na conversa.** A rota da mensalidade exige nome e CPF de quem paga (o Pix Automático
   precisa do cliente criado antes do QR). O pacote (`nucleo/lgpd.md`, Q14/Q30) diz "CPF só no
   checkout do Asaas, nunca na conversa". A decisão A7/A38 (Victor) vale sobre o pacote, mas o
   pacote não foi atualizado; a Sofia nova segue o Hamilton e mascara o CPF no histórico.
9. **Parceiro que paga tudo.** O cadastro novo exige uma mensalidade, e quem tem o atendimento
   todo pago pelo parceiro não tem mensalidade. Falta um cadastro sem mensalidade (ou a Sofia
   usa a rota antiga `POST /api/v1/pacientes/`, que aceita campos que a Sofia nova não deve
   mandar). Também faltam o parceiro e a declaração de vínculo na ficha, e o link de WhatsApp
   de cada captação.
10. **Valor da parte paga pelo parceiro.** A lista de valores permitidos (`VALORES_PERMITIDOS`)
    só tem clínica-escola (250, 200, 150) e Clínica Allos (500). Uma parte de outro valor é
    recusada com `400`.
11. **Situação no dia 60** não vem pronta (A, B, C); a regra de derivação a partir de
    `vinculo` precisa ser combinada com a equipe.
12. **Pedido de férias** não tem rota no Hamilton. O pacote diz "como hoje"; a conferir onde
    ele fica na Sofia nova.
13. **Endereço de Frankfurt e domínio.** O endereço exato do `hamilton-frankfurt` e qual dos
    dois a Sofia nova usa em produção: a conferir. Um domínio próprio precisa entrar em
    `ALLOWED_HOSTS`, no código.
14. **Superusuário.** O `sofia-bot` é superusuário, então a permissão da API não restringe
    nada. Decisão consciente (15/12), mas a Sofia nova pode usar um usuário comum no grupo "API
    Sofia" sem mudar o Hamilton.
