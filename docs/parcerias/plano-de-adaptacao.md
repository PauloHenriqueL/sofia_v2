# Parcerias na Sofia nova · adaptação do doc de 15/12 ao fluxo de hoje

> **Desde 21/12, a versão sugerida está em `regras/fluxos/parceiros/` e vale o que está lá** (decisão 38 em `docs/decisoes-da-equipe.md`). A pasta `versao-sugerida/` fica como registro da proposta.

**Base:** o doc "Sofia · parceria Profectum: validação com a Thainá" (Victor, 15/12/2026), com as
abas Como funciona, Parceiro paga tudo, Desconto em folha, Fichas e Prompts.
**Conferido contra:** este repositório em 18/12/2026 (commit `7dacea4`, mais as três mudanças da
Sofia atual que vão no mesmo PR: a pergunta de nome e idade, o CPF no resumo dos dados e a garantia
em negrito) e o Hamilton (`associacao-allos/hamilton-api`, `main`).
**Situação:** proposta para o Paulo revisar. Nada de parcerias está no ar.

---

## 0. Como ler

### 0.1 A regra

- **As mudanças do fluxo do paciente ficam.** Onde o doc reaproveita uma etapa, um texto ou uma
  ferramenta da terapia, vale a versão de hoje.
- **As decisões do doc sobre parcerias ficam:** aviso de sigilo, desconto em folha, parceiro que
  paga tudo, fichas, quem não tem direito, só terapia, seguir sem o benefício, convite a colegas,
  NPS, lembrete do dia 17, relatório do dia 22.
- **O texto do doc é copiado palavra por palavra.** Só muda onde o fluxo de hoje obriga, e cada
  mudança é um item numerado (A1, A2…), com o antes, o depois e o motivo. Na versão sugerida, o
  "Quando" do texto mudado leva a marca `(adaptado: A#)`. Diferença sem A# é erro de cópia.
- **Lacuna não vira texto novo.** O que o doc não responde vai para a seção 4 (D1, D2…), com uma
  recomendação, e não é escrito (`CLAUDE.md`, regra 2: "Faltou texto para um caso: pergunte, não
  escreva").

### 0.2 Onde está a versão sugerida

Em `docs/parcerias/versao-sugerida/`, com a mesma estrutura de `regras/fluxos/parceiros/`. Ela vai
para `regras/` junto com o código (5.3, passo 7), porque `regras/` é lido pela Sofia no ar. A 5.6
mostra que ela já passa na conferência do carregador.

---

## 1. Os dois modelos de parceria

Para a pessoa, os dois modelos são o mesmo caminho: as etapas da terapia, com o benefício no lugar
das duas clínicas e sem etapa de pagamento. O que muda na conversa cabe em seis textos e dois
filtros. A diferença de verdade está **fora da conversa**: quem paga o quê, quem fica sabendo de
quem e como a Allos cobra o parceiro.

| | Parceiro paga tudo | Desconto em folha |
|---|---|---|
| Hoje | Prefeitura de Materlândia, Prefeitura de Bela Vista de Minas | Profectum |
| A pessoa paga | nada | R$ 100 por mês, no salário, a partir do mês da primeira sessão |
| O parceiro paga à Allos | R$ 110 por sessão realizada | R$ 200 por pessoa em atendimento no mês, com ou sem sessão |
| `parceiros.beneficio` | sem valor ("você não paga nada") | com o valor e a devolução do primeiro mês |
| `parceiros.valor` | "Você não paga nada" | o valor da pessoa, pela ficha |
| `parceiros.convite_colegas` | "sem pagar nada" | o valor e a devolução do primeiro mês |
| `sigilo_parceiro` | o parceiro recebe só números | o parceiro recebe só números, **e quem faz o desconto sabe que a pessoa usa o benefício** |
| `garantia_sem_prazo` | não vale | vale |
| Devolução do primeiro mês | não se aplica | vale (como, ver D2) |
| Igual nos dois | identificação, aviso de IA, sigilo, escolha, descoberta, apresentação, decisão, objeções, dados, horário, aviso ao terapeuta, depois da primeira sessão com NPS, 60 dias, convite a colegas, quem não tem direito, só terapia, seguir sem o benefício, lembrete do dia 17, relatório do dia 22 ||

**O que isso quer dizer para a implementação:** o modelo de pagamento é um campo da ficha que
escolhe a versão de seis textos e liga ou desliga dois argumentos. Não são dois fluxos.

**Onde mora o risco:** no desconto em folha. A promessa de sigilo do doc ("nunca nome") e o
desconto no salário puxam para lados opostos: para descontar R$ 100 de alguém, o RH precisa saber
de quem e desde quando, e a Allos não manda nome. O doc resolve dizendo "o desconto é com o
parceiro", mas não diz como o RH fica sabendo. É a lacuna D1, a mais importante deste plano,
e ela precisa de uma conversa com a Profectum antes de ir ao ar.

---

## 2. Análise: o doc contra o fluxo de hoje

Tudo o que o doc cita da terapia ainda existe com o mesmo nome. O que mudou foi o conteúdo e as
regras em volta. **Informe** é consequência direta do fluxo de hoje; **Discutir** tem alternativa
e vai para a seção 3.

| # | O que mudou no fluxo do paciente (onde) | Onde bate no doc | Adaptação na versão sugerida | Tipo |
|---|---|---|---|---|
| A1 | `dados.abertura` perdeu a frase de abertura em 15/12; o pedido de nome e idade virou `dados.abertura_nome_e_idade`, e só o nome, `dados.abertura_so_nome`, quando a idade já foi dita (decisão 34). | `dados.abertura` de parceiros: "Agora só faltam uns dados, e aí a gente acha o seu horário." + "Me passa o seu nome completo e a sua idade?" | A 2ª bolha do doc é, palavra por palavra, o `dados.abertura_nome_e_idade` de hoje: fica o texto da terapia, e com a idade já dita sai o `_so_nome`. A 1ª bolha fica, com nome próprio (`parceiros.dados_abertura`). | Discutir (só a 1ª bolha) |
| A2 | `equipe.paciente_novo` ganhou "Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton." | `parceiros.paciente_novo` não tem a frase. | A frase entra antes de "Registre todas as sessões no Hamilton". | Informe |
| A3 | `aviso.escolha` promete usar o que a pessoa conta "pra te ajudar a escolher a melhor opção e quem vai te atender". | O doc usa o `aviso.escolha` da terapia, mas para quem vem por parceiro há uma opção só. | Versão própria, `parceiros.aviso_escolha`, sem "a melhor opção e". | Discutir |
| A4 | `aviso.ia` já termina em `{{link_detalhes}}`. | `parceiros.sigilo` vem logo depois e termina com o mesmo link: dois links iguais em seguida. | Sai "Os detalhes estão aqui: {{link_detalhes}}" do `parceiros.sigilo`; o link do `aviso.ia` aponta para a página de parceiros (`pagina-de-detalhes.md`, ainda a escrever). | Discutir |
| A5 | O banco ganhou versões com nome próprio (`_sem_e`, `_outra_pessoa`, `_sem_descoberta`, `_sem_60_dias`, `online_funciona_sem_videos`, `vinculo_ja_fez_terapia`); sem playlist, a frase dos vídeos fica desligada (decisão 26). | O filtro "Valem / Não valem" do doc cita só os nomes base; `sigilo_parceiro` tem duas versões sem nome. | O filtro vale para todas as versões de cada argumento. A versão do desconto em folha ganha nome: `sigilo_parceiro_desconto_em_folha`. Os dois argumentos novos começam sem "E", então não precisam de `_sem_e`. | Informe |
| A6 | O modelo responde em JSON estrito e escolhe texto e argumento pelo nome (decisão 33); a identificação já classifica `o_que_procura = parceiro` (`nucleo/prompts/sistema.md`). | Os 4 prompts do doc foram escritos antes. | Nenhuma mudança no conteúdo: a forma JSON vem de `sistema.md`, que vai em toda chamada. O reconhecimento do parceiro já tem a porta pronta. | Informe |
| A7 | A identificação pergunta nome, para quem e idade antes de levar à terapia (decisão 33), mas **leva ao fluxo de parceiros sem perguntar nada disso** (`nucleo/prompts/identificacao.md`, "Para onde a conversa vai"). | `parceiros.sem_vinculo`: [Quero, sim] segue "pelo serviço que a identificação registrou: terapia, a partir do aviso de IA". | [Quero, sim] volta à identificação para o que falta (nome, para quem, idade) e só então segue para o aviso de IA. Sem isso, a pessoa entraria na terapia sem idade, e as travas de menor de 11 anos e de menor procurando para si não rodariam. | Informe |
| A8 | A coordenadora põe a Sofia em qualquer etapa, com etapas impedidas quando a Sofia quebraria (decisão 35). | O fluxo de parceiros tem hoje uma etapa só. | Etapas de parceiros (seção 5.4) com os impedimentos: dados sem vínculo confirmado; horário sem dados; quem já tem horário não volta à venda. | Informe |
| A9 | Textos novos por etapa, criados no painel (decisão 36). | Etapas novas de parceiros. | As etapas de parceiros entram na lista de etapas onde se liga texto novo. | Informe |
| A10 | Pagamento pelo Hamilton/Asaas, CPF na conversa, nota fiscal pela WebmaniaBR (A6, A7, A12 das decisões anteriores). | Os dois modelos não passam por pagamento. | A etapa de pagamento não existe para parceiros. O cadastro no Hamilton sai sem CPF e sem pagador; a nota fiscal ao parceiro é D6. | Discutir |
| A11 | A marcação depende de pagamento confirmado ou em conferência; o lembrete de quem parou nos dados ou no horário também. | O doc não diz. | Vem da especificação antiga (3.2), que continua valendo: o vínculo confirmado faz o papel do pagamento. | Informe |
| A12 | Modelos da Meta: a tabela das decisões lista 2 de parceiros como "não enviados". | O doc pede 3. | `paciente_novo_parceiro` (com A2), `pos_primeira_sessao_parceiro` e `lembrete_registro_parceiro`. | Informe |
| A13 | Pendências ficam no painel da Sofia (`app/nucleo/pendencias.py`). O Hamilton **já tem** um relatório de prefeitura (`principais/reports/relatorio_prefeitura_generator.py`), por consulta, **com nome de paciente e de terapeuta**, e R$ 110 fixo no código. | O doc: "o sino do Hamilton abre uma pendência" e relatório "montado pelo Hamilton", sem nome de ninguém. | Ver seção 3, A13. | Discutir |
| A14 | Depois da apresentação, a terapia passou a mandar `apresentacao.ver_opcoes` ("Quer ver as opções e os valores?"), decisão de 15/12. | O doc põe o `parceiros.beneficio` logo depois da apresentação, no lugar da `decisao.escolha`. | O `apresentacao.ver_opcoes` não sai para parceiros: falaria de opções e valores. Quem segue sem o benefício já viu a apresentação e recebe a `decisao.escolha_sem_videos` direto. | Informe |
| A15 | Regra "Fluxos independentes" (`nucleo/especificacao.md`): as diferenças ficam no fluxo que usa a etapa, não no dono. | O doc acrescenta o filtro e o grupo 9 ao `argumentos.md` da terapia. | O conteúdo fica igual, mas num arquivo do fluxo de parceiros (`versao-sugerida/argumentos.md`), que o código junta ao banco da terapia. | Discutir |
| A16 | A identificação reconhece como parceiro quem "diz que tem o atendimento pago por uma prefeitura ou empresa parceira". | No desconto em folha a empresa paga só uma parte. | Proposta, no prompt do núcleo: "pago, todo ou em parte, por uma prefeitura ou empresa parceira". | Discutir |
| A17 | O motivo da coordenadora para quem parou na marcação, já no código, chama-se `parou_na_marcacao_com_tudo_pago_pelo_parceiro` (`app/nucleo/coordenadora.py`), e a frase da especificação antiga diz "tem o atendimento pago pelo parceiro". | No desconto em folha é falso. | Frase neutra no chamado: "veio pela parceria com {{parceiro}} e parou antes de terminar a marcação". O nome interno do motivo pode ficar. | Informe |
| A18 | Para terapia, a idade é perguntada antes de tudo, por causa das travas de menor. Para parceiros, só nos dados. | O doc não trata de menor de idade com vínculo (jovem aprendiz, estagiário de ensino médio). | Ver seção 3, A18. | Discutir |
| A19 | A garantia da `decisao.escolha` ("Nas duas, você troca de terapeuta quando quiser. E, se não gostar…") vai em negrito, sem mudar as palavras (18/12, neste PR). | O `parceiros.beneficio` fica no lugar da `decisao.escolha` e tem a mesma garantia, no fim do parágrafo. | A garantia do benefício em negrito, sem mudar as palavras, nos dois modelos. | Discutir |

### 2.1 Do doc que substitui a especificação antiga (`regras/fluxos/parceiros/especificacao.md`)

A especificação de hoje é o desenho anterior (Claude, a partir do Alan, "para a equipe revisar").
Nestes pontos vale o doc, e cada um vira parte da decisão 38 (proposta na seção 6):

1. **Descoberta:** igual à da terapia, com [Pode perguntar] e [Só pelo horário], mais o
   `parceiros.sigilo`. Sai o `parceiros.aviso` obrigatório.
2. **Desconto em folha:** sem etapa de pagamento, sem Asaas e sem desligamento por mensalidade em
   aberto. Saem as seções 3.2 e 3.7 e a regra 4 da especificação antiga.
3. **Pedido de outra opção:** pode seguir pela venda normal, sem o benefício
   (`seguir_sem_beneficio`, `parceiros.sem_beneficio`). Sai o "mesmo que peça" da regra 3.
4. **Sem vínculo:** pergunta se quer ser atendido fora da parceria e segue pelo serviço que procura.
5. **Só terapia:** quem tem direito e procura avaliação neuropsicológica vai para a neuro.
6. **Objeções:** no prompt e no banco da terapia, com o bloco de parceiros. Sai o prompt
   `parceiros.md` como prompt das objeções; o `programar_retomada` volta a ser do prompt das
   objeções.
7. **Quem diz que não consegue pagar a própria parte:** recebe o valor da ficha e, se ainda pesar,
   vai para a coordenadora (no lugar de "sem outra opção").
8. **Apresentação:** a da terapia sem a frase da Clínica Allos, seguida do `parceiros.beneficio`.
9. **Depois da primeira sessão e aos 60 dias:** `parceiros.pos_sessao` para os dois modelos, NPS,
   convite a colegas no lugar do Google e da indicação, fechamentos sem a frase de ajudar fora.
10. **Rotina do mês:** lembrete ao terapeuta no dia 17 e relatório com nota fiscal no dia 22.
11. **Fichas:** com os campos da aba Fichas. A `fichas/profectum.md` de hoje (meio a meio,
    R$ 125) está errada.

**O que a especificação antiga diz e o doc não cobre, e continua valendo:** o vínculo faz o papel
do pagamento (A11); parceiro desconhecido vai para a coordenadora com `outro`; quem não pagou nada
e pede devolução ouve que não houve cobrança e segue como troca ou pedido para parar (antiga 3.8,
só para o paga tudo); presencial só na sede; o parceiro e a declaração de vínculo no cadastro.

---

## 3. Discussão das adaptações (para o Paulo)

Cada item: antes, depois, o que obriga, a recomendação e a alternativa. A versão sugerida já está
com a recomendação.

**A1 · A primeira bolha dos dados.** Antes (doc): "Agora só faltam uns dados, e aí a gente acha o
seu horário." + "Me passa o seu nome completo e a sua idade?". Depois: as mesmas duas bolhas, a
segunda pelo nome que ela já tem na terapia. O que obriga: a terapia tirou a frase de abertura em
15/12. **Recomendação:** manter a 1ª bolha. Na terapia ela saiu porque o `pagamento.recebido` já
faz a ponte; em parcerias não há pagamento, e sem ela a pessoa toca em [Quero começar] e recebe
de cara um pedido de dados. Alternativa: tirar, para ficar igual à terapia.

**A3 · "a melhor opção".** Antes: "…pra te ajudar a escolher a melhor opção e quem vai te
atender." Depois: "…pra te ajudar a escolher quem vai te atender." O que obriga: a voz de
parceiros ("não compara o benefício com outros planos"). **Recomendação:** a versão própria. O
`aviso.escolha` é o texto que avisa, pela LGPD, para que serve o que a pessoa conta; prometer uma
escolha que não existe é a promessa errada no texto mais sensível. Alternativa: manter o texto da
terapia intacto e aceitar a imprecisão.

**A4 · O link repetido.** Antes: o `parceiros.sigilo` termina com "Os detalhes estão aqui:
{{link_detalhes}}". Depois: sem a frase; o link do `aviso.ia`, uma bolha antes, leva à página de
parceiros. **Recomendação:** isso, e escrever a página de parceiros (`pagina-de-detalhes.md`)
antes de ir ao ar, com o advogado, junto com a da terapia. Até ela existir, o link aponta para a
`/privacidade` de hoje, que promete "Só pelo horário" e ajuda fora da Allos: tolerável por pouco
tempo, porque a promessa de sigilo está no texto. Alternativa: manter o link no sigilo e tirar do
`aviso.ia` (mexe num texto da terapia).

**A7 · [Quero, sim] depois de quem não tem direito.** Sem discussão de texto, mas com efeito: a
pessoa que não trabalha no parceiro e quer ser atendida passa pela identificação de novo (nome,
para quem, idade). É curto, e é o que protege as travas de menor. Fica como informe.

**A10 · Hamilton sem CPF.** O Hamilton já trata parceria: `Captacao.is_parceria` faz o painel do
terapeuta não cobrar pagamento (`principais/pendencias.py`) e o contrato da Autentique não sair.
Isso serve para os dois modelos, porque no desconto em folha a pessoa não paga à Allos.
**Recomendação:** cadastro sem CPF e sem pagador, com a captação do parceiro marcada
`is_parceria`. Conferir com o Hamilton se o cadastro aceita CPF vazio (o intake da Sofia hoje
aceita lead sem terapeuta; falta conferir sem CPF).

**A13 · Onde nasce o relatório.** Os números do relatório estão divididos: procura, NPS e notas
de antes e de 60 dias estão no banco da Sofia; sessões e quem está em atendimento, no Hamilton.
O relatório de prefeitura que o Hamilton tem hoje sai por consulta, com nome do paciente e do
terapeuta, o que o doc proíbe ("Nunca vai: nome, iniciais…"). **Recomendação:** a Sofia monta o
relatório (ela já lê as sessões no Hamilton para o contato depois da primeira sessão) e a
pendência abre no painel da Sofia, onde a coordenadora já recebe as outras; a nota fiscal sai do
Hamilton (D6). O relatório por consulta do Hamilton deixa de ir ao parceiro e fica, se a equipe
quiser, como conferência interna. Alternativa: o Hamilton monta tudo, e a Sofia manda a ele os
números que só ela tem (o doc diz "sino do Hamilton").

**A15 · Onde fica o grupo de parcerias do banco.** Antes: no `argumentos.md` da terapia. Depois:
em `parceiros/argumentos.md`, com o mesmo texto, e o código junta os dois quando a conversa é de
parceiro. **Recomendação:** isso, pela regra de fluxos independentes. Alternativa: no arquivo da
terapia, como diz o doc, com a aprovação explícita que a regra pede (só acrescenta; nenhum
argumento muda).

**A16 · Como a identificação reconhece o parceiro.** Antes (núcleo): "diz que tem o atendimento
pago por uma prefeitura ou empresa parceira". Depois: "pago, todo ou em parte, por…". Quem diz
"a empresa tem um desconto na Allos" hoje pode cair na terapia. **Recomendação:** a mudança, que é
de três palavras e no núcleo. Alternativa: deixar e contar com o link de captação, que já entra
pelo código.

**A19 · A garantia em negrito.** Antes (doc): o benefício sem negrito. Depois: "*Se você não se
sentir bem com quem te atender, dá pra trocar sem custo. E, se não gostar, a gente devolve o
primeiro mês.*" (no paga tudo, só a primeira frase, que é a garantia que ele tem). O que obriga: a
`decisao.escolha` da terapia passou a destacar a garantia, e o benefício ocupa o lugar dela.
**Recomendação:** o negrito, para a venda de parceiros ter o mesmo ponto de leitura da terapia.
Alternativa: sem negrito, como no doc.

**A18 · Menor de idade com vínculo.** Uma empresa pode ter jovem aprendiz de 16 anos; a
prefeitura, estagiário de ensino médio. Na terapia, menor procurando para si é parado na
identificação ("um responsável entra em contato"). Em parceiros, a idade só chega nos dados.
**Recomendação:** nos dados, com idade abaixo de 18, vale a regra da terapia (a Sofia pede que um
responsável entre em contato e não marca), e a coordenadora é avisada para combinar com o
parceiro. Alternativa: perguntar a idade antes do benefício, o que acrescenta uma pergunta a
todos por um caso raro.

---

## 4. Lacunas do doc (não são adaptação: o doc não responde)

Nenhuma delas vira texto na versão sugerida. Cada uma tem recomendação para decidir com a
Thainá, o Paulo ou o parceiro.

**D1 · Desconto em folha: como o RH sabe de quem descontar e desde quando.** O benefício diz
"descontados direto no seu salário a partir do mês da primeira sessão", e o relatório nunca leva
nome. Sem nome, o RH só desconta de quem se apresentou a ele. Se a pessoa não se apresenta, a
Allos cobra R$ 200 por ela e a Profectum não desconta nada; se ela para e não avisa o RH, o
desconto continua sem terapia. **Recomendação:** perguntar à Profectum como o RH autoriza o
desconto hoje. Se for a pessoa que pede ao RH, a ficha ganha um campo "Como a pessoa autoriza o
desconto" e o `parceiros.beneficio` ou o `parceiros.valor` diz isso (texto a escrever, com
aprovação). Se o RH precisar de uma lista, ela só vai com o aceite da pessoa na conversa, com nome
e mês de início, e nunca o que acontece na terapia; e a promessa de sigilo muda (o
`sigilo_parceiro_desconto_em_folha` já admite que "quem faz o desconto lá sabe que você usa o
benefício"). Em qualquer caso, a conferência mensal é entre a contagem da Allos e a folha da
Profectum, pela coordenação.

**D2 · Desconto em folha: quem devolve o primeiro mês.** A promessa está no benefício, no convite e
no `garantia_sem_prazo`. O protocolo da terapia (estorno no Asaas) não existe aqui.
**Decidido (Victor, 18/12):** a promessa fica na conversa com a pessoa (benefício e objeções) e
sai do convite aos colegas. Se a pessoa pedir, a Allos devolve o valor por Pix: melhor devolver o
dinheiro do que ter uma pessoa insatisfeita. Falta combinar com a Profectum como isso aparece na
cobrança do mês.

**D3 · Desconto em folha: quem para.** Quem pede para parar vai para a coordenadora, como na
terapia. A cobrança da Allos para na quebra de vínculo no Hamilton; o desconto no salário, só se o
RH souber (D1).

**D4 · Desconto em folha: "em atendimento" para a cobrança.** "R$ 200 por pessoa em atendimento no
mês, com ou sem sessão." **Recomendação:** do mês da primeira sessão (o mesmo do desconto) até o
mês da quebra de vínculo no Hamilton, inclusive.

**D5 · Paga tudo: "sessão realizada".** A ficha cobra R$ 110 por sessão realizada, e o relatório
separa "mais 4 que não aconteceram e contam". **Recomendação:** a nota fiscal segue o contrato de
cada prefeitura; se o contrato diz "realizada", "não aconteceu e conta" não entra. Conferir o que o
relatório de prefeitura do Hamilton conta hoje, porque é ele que fatura até a troca.

**D6 · Nota fiscal ao parceiro.** A emissão do Hamilton (WebmaniaBR) é por `Pagamento` de
paciente; a do parceiro é para o CNPJ dele, uma por mês. **Recomendação:** emissão manual pela
coordenação no começo, com o valor da pendência do dia 22, e automação depois.

**D7 · `sem_fidelidade` no desconto em folha.** Já estava pendente no doc. Depende de D3.

---

## 5. Implementação (só depois da aprovação)

### 5.1 A direção: fluxo próprio, a mesma venda

**Parceria é um fluxo próprio, e não um modo dentro da terapia, mas a venda é a mesma.** Quem
vem por parceiro passa pelas mesmas etapas, na mesma ordem, com as mesmas pontes e as mesmas falas
da terapia. Muda só o que a parceria obriga (o benefício no lugar das duas clínicas, o sigilo
diante do parceiro, nada de pagamento) e entra só o que ela acrescenta (vínculo, NPS, convite a
colegas, rotina do mês). A 5.2 mostra isso etapa por etapa.

Para caber na regra "Fluxos independentes" (`nucleo/especificacao.md`: "as diferenças entram pelo
fluxo que usa, e não como caso especial dentro do dono"), o fluxo de parceiros chama as etapas da
terapia como elas estão, e a terapia ganha poucos pontos de extensão genéricos, sem nenhum
`if parceiro` dentro dela:

- **qual texto sai:** a etapa pede o texto por um nome lógico, e o fluxo que a usa pode trocar a
  versão (`aviso.escolha` → `parceiros.aviso_escolha`; `decisao.escolha` → `parceiros.beneficio`;
  `equipe.paciente_novo` → `parceiros.paciente_novo`; `pos_sessao.paciente` →
  `parceiros.pos_sessao`; fechamentos → `parceiros.convite`);
- **quais ferramentas e argumentos:** o fluxo filtra a lista (sem `pitch_do_valor`,
  `indicar_fora`…; com os argumentos de `argumentos.md` de parceiros);
- **o que conta como pago:** a terapia pergunta "pode marcar?" e o fluxo responde (vínculo
  confirmado, A11);
- **passos a mais:** o sigilo depois do `aviso.ia`, o NPS depois do `pos_sessao`.

Assim, quando a terapia muda uma ponte ou uma fala, parceiros recebe a mudança sem ninguém precisar
lembrar de copiar, e as duas vendas não se separam com o tempo. Copiar as etapas para dentro de
parceiros seria mais rápido agora e daria duas vendas diferentes em poucos meses.

A promessa da decisão 24 (bastaria pôr o prompt no painel) deixa de valer para parceiros, e a
decisão 38 diz isso.

### 5.2 O mapa: o que fica igual e o que muda

Etapas da especificação da terapia (`regras/fluxos/terapia/especificacao.md`, seção 2).

| Etapa da terapia | Em parceiros | Igual | Muda ou entra |
|---|---|---|---|
| 2 · Identificação | reconhece o parceiro e vai para o fluxo | a primeira mensagem | não pergunta nome, idade nem para quem (A7); reconhece "pago, todo ou em parte" (A16); entram `parceiros.vinculo`, `parceiros.sem_vinculo` e `parceiros.so_terapia` |
| 3 · Aviso e escolha | igual, com o sigilo | `aviso.ia`; os botões [Pode perguntar], [Só pelo horário] e [Não entendi] e o que cada um faz | entra `parceiros.sigilo` (A4); `aviso.escolha` → `parceiros.aviso_escolha` (A3) |
| 4 · Descoberta | igual | prompt, notas, formulação e `descoberta.ponte` | voz de parceiros; só para quem procura para si |
| 5 · Apresentação | igual, sem a Clínica Allos | a apresentação da Allos e a bolha do Google | `parceiros.apresentacao` sem a frase da Clínica Allos; sem `apresentacao.ver_opcoes` (A14) |
| 6 · Decisão | o benefício no lugar das duas clínicas | as retomadas | `decisao.escolha` → `parceiros.beneficio_<modelo>`, com um botão, [Quero começar], e a garantia em negrito (A19) |
| 7 · Objeções | igual, com o bloco de parceiros | prompt, banco e Fatos | filtro Valem/Não valem e grupo 9 (A5, A15); `enviar_valores` manda `parceiros.valor_<modelo>`; saem `pitch_do_valor` e `indicar_fora`; entra `seguir_sem_beneficio` |
| 8 · Opções fora e faixas | não existe | | quem pede outra opção segue sem o benefício (`parceiros.sem_beneficio` e `decisao.escolha_sem_videos`) |
| 9 · Pagamento | não existe | | o vínculo confirmado faz o papel do pagamento (A10, A11) |
| 10 · Dados | igual | `dados.abertura_nome_e_idade`, `dados.resumo`, [Corrigir] | entra a 1ª bolha `parceiros.dados_abertura` (A1); o `dados.resumo` não sai: sem CPF, repetiria o que a pessoa acabou de digitar (Victor, 18/12), e um erro ela corrige escrevendo; menor de 18 segue a regra da terapia (A18) |
| 11 · Horário | igual | `horario.disponibilidade`, `horario.lista`, `horario.reservado` | terapeutas de toda a equipe; `equipe.paciente_novo` → `parceiros.paciente_novo` (A2) |
| 12 · Depois da 1ª sessão | igual, com NPS | `pos_sessao.continuar` e a troca | `pos_sessao.paciente` → `parceiros.pos_sessao`; entra `parceiros.nps`; Google → `parceiros.convite` + `parceiros.convite_colegas_<modelo>` |
| 13 · 60 dias | igual | as perguntas e as notas | avaliação e indicação → `parceiros.convite`; fechamentos sem a frase de ajudar fora |
| Fora da conversa | só em parceiros | | lembrete do dia 17, `parceiros.pendencia_relatorio` no dia 22, relatório (A13) |

Na conta: 10 das 12 etapas existem em parceiros, na mesma ordem e com as mesmas pontes; 2 não
existem (faixas e pagamento). Tudo o que muda está na última coluna; o resto é o texto da terapia.

### 5.3 Ordem

1. Pontos de extensão na terapia, sem mudar nada para quem vem pela terapia.
2. Fluxo de parceiros: reconhecimento, vínculo, sigilo, benefício, sem benefício, só terapia;
   fichas lidas de arquivo (o doc diz "preenchida pela equipe no painel": painel depois).
3. Dados e horário sem pagamento; aviso ao terapeuta; motivo neutro da coordenadora (A17).
4. Depois: NPS, convite, 60 dias.
5. Rotina do mês: dia 17 e dia 22 (A13, D6).
6. Hamilton: captações dos três parceiros com `is_parceria`; conferir cadastro sem CPF (A10).
7. Só no fim, os arquivos de `docs/parcerias/versao-sugerida/` vão para `regras/fluxos/parceiros/`,
   e o `prompts/parceiros.md` antigo sai junto com o `pronto()` que depende dele.

Nada disso antes da troca de 19–20/12.

### 5.4 Etapas de parceiros no painel (A8, A9)

| Etapa | Impedida quando |
|---|---|
| Reconhecimento e vínculo | a conversa já tem horário |
| Aviso (IA, sigilo, escolha) | já tem horário |
| Descoberta | já tem horário; terapia para outra pessoa não existe aqui |
| Apresentação e benefício | já tem horário |
| Objeções | já tem horário |
| Dados | vínculo não confirmado; já tem horário |
| Horário | sem dados; já tem horário |

### 5.5 Laboratório

As personas da especificação antiga que ainda valem, mais as do doc e as desta análise: quem pede
outra opção e segue sem o benefício; quem tem direito e quer a neuro; quem pergunta se a empresa
fica sabendo; quem mora na cidade e não trabalha na prefeitura; quem quer o benefício para a mãe;
jovem aprendiz de 16 anos (A18); quem diz "a empresa dá um desconto" sem o link (A16); quem pede a
devolução no desconto em folha (D2) e no paga tudo.

### 5.6 Conferência da estrutura (18/12)

O leitor de textos da Sofia (`app/nucleo/textos.py`, o mesmo da subida, sem o banco) rodou numa
cópia do repositório com a versão sugerida em `regras/fluxos/parceiros/`. Resultado: 20 textos, 3
prompts e 1 motivo de parceiros lidos, sem erro (marcadores conhecidos, botões até 20 caracteres,
texto com botões até 1024). Três detalhes de formato que o leitor ignorava sem avisar foram
corrigidos na versão sugerida:

- `parceiros.nps` saía sem a lista de 1 a 10 (o leitor só liga a lista com "Com a lista");
- o grupo 9 do `argumentos.md` estava com `##`: o leitor só reconhece grupo com `###`, e os
  argumentos ficariam sem grupo (o `registrar_objecao` quebraria no `grupo.startswith`);
- a pendência do dia 22 não tinha nome e não era lida: agora é `parceiros.pendencia_relatorio`;
- a linha do motivo da coordenação ganhou o nome que o código já usa
  (`parou_na_marcacao_com_tudo_pago_pelo_parceiro_parceiros`, em `app/nucleo/coordenadora.py`);
  sem ele, o leitor criaria outro nome, e o chamado continuaria com a frase antiga.

O que só o código resolve, na implementação:

- o leitor lê só `fluxos/terapia/argumentos.md`: o `argumentos.md` de parceiros (A15) entra na
  lista dele (uma linha em `app/nucleo/textos.py`);
- `app/fluxos/parceiros/api.py` pede o prompt `parceiros/parceiros`, que a versão sugerida não tem
  (os prompts do doc são `reconhecimento-e-vinculo` e `objecoes-bloco-de-parceiros`). Enquanto o
  código não apontar para eles, `pronto()` fica falso e quem chega por parceiro continua indo para
  a coordenadora: a falha é segura;
- o motivo tem o mesmo nome de uma linha de `implementacao/contratos.md`; vale o da versão
  sugerida, com um aviso na subida, até a frase do contrato mudar junto (seção 6);
- o fluxo de parceiros de hoje tem 67 linhas, sem ferramenta e sem botão: tudo da 5.2 é código
  novo;
- na terapia, o tipo da objeção vira o número do grupo pela posição em `TIPOS_DE_OBJECAO`
  (`venda.registrar_objecao`). As três objeções de parceiros (sigilo com o parceiro, outra opção,
  sair do parceiro) estão todas no grupo 9: o fluxo de parceiros precisa de um mapa próprio, que
  leve as três para o 9.

### 5.7 O que o laboratório mostrou (18/12)

Duas conversas simuladas por agentes independentes, com os prompts montados pelo código e os
textos fixos exatos (Profectum, desconto em folha, pelo link; Materlândia, paga tudo, sem link,
e o marido de uma servidora, sem direito). O modelo simulado não é o de produção: o que vale aqui
é onde a estrutura tropeça, não o tom de cada fala. O meio da venda saiu como devia: descoberta,
ponte, apresentação, dados e horário iguais aos da terapia, sem o pagamento (8 a 10 ações até o
horário, contra 12 a 14 na terapia). Os tropeços estão nas costuras, e o código precisa decidir:

1. **A apresentação se perde na troca de fluxo.** Quando uma ferramenta muda o fluxo, o turno
   acaba ali (`montagem._turno`), e a fala do modelo não sai. Na terapia isso não aparece, porque
   a identificação pergunta nome e idade antes de registrar; em parceiros, ela registra já na
   primeira mensagem, e a primeira coisa que a pessoa lê é "Antes de seguir: eu sou uma
   inteligência artificial". O "Oi! Aqui é a Sofia" das conversas 7.2 e 7.3 não sai com o código
   de hoje. Saídas: um texto fixo de entrada em parceiros, ou o turno deixar a fala sair antes de
   trocar de fluxo.
2. **A A7 contra a identificação de hoje.** Quem vem pelo link manda uma mensagem que bate com o
   `identificacao.nome_e_idade`, a ferramenta `registrar_identificacao` exige `nome`, e o prompt
   pede o nome de todo mundo: a identificação pergunta nome e idade, ao contrário da 7.1.
   Recomendação: manter a pergunta (é igual à da terapia, adianta a idade e resolve o jovem
   aprendiz da A18) e ajustar a A7 e a 7.1. Se a A7 ficar, `nome` deixa de ser obrigatório para
   `parceiros`. **Decidido em 21/12: manter a pergunta.**
3. **"Convênio da prefeitura" passou por pouco (A16).** O prompt diz que "vocês aceitam
   convênio?" é terapia. A servidora que pergunta pelo "convênio da prefeitura de Materlândia" foi
   reconhecida pelo nome da prefeitura; com "plano dos servidores", cairia na terapia, ouviria que
   a Allos não atende por convênio, e não haveria volta (`mudar_caminho` só aceita `terapia` e
   `neuro`). Falta a identificação receber a lista de parceiros ativos, ou um exemplo no prompt:
   convênio, plano ou benefício de uma prefeitura ou empresa vai para parceiros, que confere.
4. **Sem link, o código não sabe qual é o parceiro.** A única ferramenta que leva o parceiro é
   `registrar_vinculo`, que também grava a declaração. Para quem não tem vínculo (o marido), não
   há como dizer o parceiro ao código, e o `{{parceiro}}` do `sem_vinculo` fica vazio. E a ficha
   ("Confirma o vínculo: Sempre") manda perguntar de novo a quem abriu dizendo "sou servidora":
   melhor "sempre, a não ser que a pessoa já tenha dito".
5. **O sigilo no desconto em folha diz duas coisas.** O `parceiros.sigilo`, que todos recebem,
   diz "sem o nome de ninguém"; só quem pergunta ouve, pelo argumento, que "quem faz o desconto lá
   sabe que você usa o benefício". Pela voz (nunca levar a concluir o que não é verdade), o
   desconto em folha precisa de uma versão do `parceiros.sigilo` com essa frase. Junto vem a D1:
   nada na conversa diz como a Profectum fica sabendo de quem descontar. E, para o jurídico: o
   `parceiros.aviso_escolha` promete usar o que a pessoa conta "exclusivamente" para escolher quem
   atende, mas as notas entram, em média, no relatório ao parceiro.
6. **Os pacotes de parceiros carregam a terapia.** Os Fatos 24, 25 ("Não há sessão gratuita"),
   29 e 32, a frase do trabalho, a abertura do prompt de objeções ("A pessoa já viu as duas
   clínicas") e a seção de pagamento do prompt de dados e horário vão inteiros; e as ferramentas
   `enviar_mensagem_preco`, `registrar_pagador` e `conferir_pagamento` continuam disponíveis. Uma
   pergunta sobre "sessão gratuita" acharia no contexto uma frase que desmente o benefício. A
   montagem precisa de um filtro para parceiros, como o banco de argumentos já tem.
7. **As retomadas da decisão não servem.** O mapa 5.2 diz "igual: as retomadas", mas o
   `decisao.retomada_1` fala das "duas clínicas" e o `decisao.retomada_2` e o `objecoes.lembrete`
   têm os botões das clínicas. Parceiros precisa de textos próprios ou de não ter retomada.
8. **Textos para a equipe decidir.**
   - "a partir do mês da primeira sessão": com a primeira sessão em 28/12, ela paga dezembro
     inteiro por uma sessão, e a folha de dezembro já fechou (D4);
   - `saida_do_parceiro` e `sem_vinculo` dizem "do jeito de sempre" a quem nunca viu o jeito de
     sempre, sem dizer que fora da parceria a pessoa paga;
   - o `sem_vinculo` termina em "Quer que eu te explique como funciona?", e quem toca [Quero, sim]
     recebe o pedido de nome e idade; a explicação só vem três trocas depois. Melhor terminar numa
     pergunta que combine com o passo seguinte ("Quer ser atendido fora da parceria?");
   - `parceiros.valor_paga_tudo` não cobre "taxa" nem "desconto no salário", as duas dúvidas mais
     prováveis de quem não paga nada;
   - o texto do link da Profectum está no masculino ("Sou colaborador"); sugestão: "Trabalho na
     Profectum e quero começar…";
   - depois da primeira sessão são dois pedidos seguidos (nota de 1 a 10 e convite aos colegas),
     e o NPS e o `pos_sessao.continuar` começam os dois com "E"; no desconto em folha, pedir que a
     pessoa encaminhe o convite aos colegas logo depois de ela perguntar se a empresa ia saber é
     delicado.

---

## 6. O que muda nos documentos do repositório, quando aprovado

- `docs/decisoes-da-equipe.md`, **decisão 38 (proposta):** "O doc de 15/12 (Victor, validado com a
  Thainá) substitui a especificação de parceiros. Vale o que está em
  `docs/parcerias/plano-de-adaptacao.md`, seções 2.1 e 3, com as respostas do Paulo. A promessa da
  decisão 24 não vale para parceiros: o fluxo precisa de código (seção 5)."
- A tabela de modelos da Meta: três de parceiros (A12).
- `regras/implementacao/contratos.md`: a frase do motivo de parceiros vira a da A17.
- `regras/o-que-falta.md`: sai da seção 1 e da seção 3 o que o doc resolveu; entram as pendências
  de 1.3 do plano de 15/12 (quem vê o desconto, `sem_fidelidade`, "Vim pela Sou", URL do link da
  Profectum, página de detalhes) e D1 a D7.

---

## 7. Conversas simuladas (hipotéticas)

Nomes, datas, números e falas da pessoa são inventados. Os textos são os da versão sugerida. Entre
colchetes, a origem de cada mensagem: **texto fixo** (sai exato), **argumento** (texto exato do
banco), **fala do modelo** (escrita pela Sofia, pelo prompt indicado) e a adaptação aplicada. As
conversas devem ser refeitas depois das respostas da seção 3.

### 7.1 Desconto em folha · Profectum

Chega pelo link de captação, faz a descoberta, pergunta sobre sigilo e marca.

**Mariana:** Olá! Sou colaborador da Profectum e quero começar a terapia pela parceria com a Allos.
*[mensagem pronta do link de captação: o código reconhece o parceiro]*

**Sofia:** Oi! Aqui é a Sofia, assistente virtual da Allos.
*[fala do modelo · identificação, que registra `parceiro` e não pergunta nome, idade nem para quem (A7). A ficha da Profectum confirma o vínculo só de quem não veio pelo link: o `parceiros.vinculo` não sai]*

**Sofia:** Antes de seguir: eu sou uma inteligência artificial. Como a Allos leva a sério os seus dados, você tem a opção de não me contar nada sensível. Os detalhes estão aqui: {{link_detalhes}}
*[texto fixo `aviso.ia`; o link aponta para a página de parceiros (A4)]*

**Sofia:** Sobre sigilo: nada do que você me contar aqui, nem do que conversar na terapia, vai pra Profectum. Uma vez por mês, ela recebe só números de todo mundo junto, como quantas pessoas estão em terapia, quantas sessões aconteceram e a média das avaliações, sem o nome de ninguém.
*[texto fixo `parceiros.sigilo`, sem o segundo link (A4)]*

**Sofia:** Pra eu encontrar o terapeuta certo, você pode escolher entre duas opções:

*Pode perguntar:* você me conta um pouco sobre você, e eu uso isso exclusivamente pra te ajudar a escolher quem vai te atender.

*Só pelo horário:* você não precisa contar nada. Eu procuro alguém da equipe com horário que bata com o seu e, depois da primeira sessão, te pergunto como foi.

Qual você prefere?
[Pode perguntar] [Só pelo horário] [Não entendi]
*[texto fixo `parceiros.aviso_escolha` (A3)]*

**Mariana:** *toca em [Pode perguntar]*

**Sofia:** Combinado. Pra começar: no geral, de 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana?
*[texto fixo `descoberta.nota_geral`, com a lista de 1 a 10]*

**Mariana:** *escolhe 4*

**Sofia:** Obrigada por me contar. O que tem pesado mais pra você?
*[fala do modelo · descoberta da terapia, com a voz de parceiros]*

**Mariana:** Ansiedade. Tô dormindo mal, fico pensando no trabalho de noite e não desligo.

**Sofia:** Entendi. Isso vem de algum tempo ou piorou recentemente?
*[fala do modelo · descoberta]*

**Mariana:** Uns 3 meses, desde que mudei de setor.

**Sofia:** Então, pelo que entendi: desde a mudança de setor, há uns três meses, você tem tido muita ansiedade, que aparece principalmente à noite, com dificuldade de desligar do trabalho e de dormir. É isso?
[É isso] [Não é bem isso]
*[fala do modelo + botões do sistema · `descoberta.formulacao`]*

**Mariana:** *toca em [É isso]*

**Sofia:** De 1 (nada) a 10 (muito), quanto isso te afetou nessa última semana?
*[texto fixo `descoberta.nota_problema`]*

**Mariana:** *escolhe 8*

**Sofia:** Com isso, já tenho uma noção de quem na equipe faz mais sentido, mas antes vou te contar rapidinho quem somos:
*[texto fixo `descoberta.ponte`]*

**Sofia:** A Allos é uma associação sem fins lucrativos, com sede em Belo Horizonte, cuja missão é pesquisar o que torna clínicos excelentes. Não só o ensino é gratuito, mas todos os alunos recebem bolsa para estudar, o que nos permite ser exigentes de verdade com quem atende.

Currículo aqui conta pouco: atende quem mostrou, na prática, que atende bem. Nossos processos seletivos têm mais de 300 candidatos por vaga, e contamos com acompanhamento de desempenho e supervisões individuais. Os pacientes e os supervisores avaliam cada terapeuta, e quem é mal avaliado sai da equipe.
*[texto fixo `parceiros.apresentacao`, sem a frase da Clínica Allos. A bolha do Google segue o interruptor da terapia. Sem o `apresentacao.ver_opcoes` (A14)]*

**Sofia:** Pela parceria com a Profectum, você faz terapia na Allos por R$ 100 por mês, descontados direto no seu salário a partir do mês da primeira sessão. As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. *Se você não se sentir bem com quem te atender, dá pra trocar sem custo. E, se não gostar, a gente devolve o primeiro mês.*

Quer começar?
[Quero começar]
*[texto fixo `parceiros.beneficio` (desconto em folha), com o valor da ficha e a garantia em negrito (A19)]*

**Mariana:** Mas o RH vai ficar sabendo que eu faço terapia?
*[escreveu em vez de tocar: responde o prompt das objeções da terapia, com o bloco de parceiros]*

**Sofia:** Da Allos, a Profectum recebe só números de todo mundo junto, uma vez por mês, sem o nome de ninguém. Como a sua parte é descontada no salário, quem faz o desconto lá sabe que você usa o benefício, mas nada do que acontece na terapia. O que você conversa fica só entre você e quem te atende.
*[argumento `sigilo_parceiro_desconto_em_folha` (A5); "quem vê o desconto" ainda a conferir com a Profectum, e depende de D1]*

**Sofia:** Faz sentido seguir?
[Quero começar]
*[fala do modelo + botão · `oferecer_escolha`, que em parceiros põe só [Quero começar]; a pergunta é obrigatória depois de argumento (decisão 33)]*

**Mariana:** *toca em [Quero começar]*

**Sofia:** Agora só faltam uns dados, e aí a gente acha o seu horário.
*[texto fixo `parceiros.dados_abertura`, 1ª bolha do doc (A1, a discutir)]*

**Sofia:** Me passa o seu nome completo e a sua idade?
*[texto fixo `dados.abertura_nome_e_idade` da terapia, igual à 2ª bolha do doc (A1)]*

**Mariana:** Mariana Souza Lima, 34

*(sem o resumo dos dados: sem CPF, ele repetiria o que ela acabou de digitar)*

**Sofia:** Agora vamos achar o seu horário. Em que dias e períodos costuma ficar melhor pra você? Por exemplo: "terça ou quinta, à noite".
*[texto fixo `horario.disponibilidade`; o vínculo faz o papel do pagamento (A11)]*

**Mariana:** Terça ou quinta, depois das 18h

**Sofia:** Achei estes horários pra você:
1. Terça, 19h, a partir de 12/01
2. Quinta, 18h, a partir de 14/01
3. Quinta, 20h, a partir de 14/01

Se nenhum der, é só me falar, que eu busco outras opções.
[Terça, 19h] [Quinta, 18h] [Quinta, 20h]
*[texto fixo `horario.lista`, com terapeutas de toda a equipe, como na clínica-escola, sem dizer isso à pessoa]*

**Mariana:** *toca em [Terça, 19h]*

**Sofia:** Reservei com a Ana o horário de terça-feira, às 19h, que ela tem livre na agenda. Já passei o seu contato pra ela, e ela vai te chamar no WhatsApp, pelo número dela, pra se apresentar e confirmar com você. Se não der pra começar já nesta terça, dia 12, vocês combinam a melhor data.
*[texto fixo `horario.reservado`, igual ao da terapia]*

**Para a terapeuta Ana**, no mesmo momento:

**Sofia:** Oi, Ana! Aqui é a Sofia, da Allos. Mariana vai começar terapia com você, pela parceria com a Profectum. O pagamento é resolvido pela parceria, então não tem nada pra combinar sobre isso. Reservei o seu horário de terça-feira, às 19h, e a primeira sessão seria na terça, dia 12. Chama Mariana no WhatsApp, pelo (31) 9XXXX-XXXX, pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton. Registre todas as sessões no Hamilton, inclusive as que não aconteceram e contam: é por elas que a gente presta contas à Profectum, só em números.
[Vou chamar] [Não posso atender]
*[texto fixo `parceiros.paciente_novo`, modelo da Meta `paciente_novo_parceiro`, com a frase de hoje do `equipe.paciente_novo` (A2)]*

**Depois da primeira sessão**, registrada no Hamilton:

**Sofia:** Oi, Mariana! Aqui é a Sofia, da Allos. Vi que a primeira sessão aconteceu e queria saber se eu e a equipe fizemos tudo certo até aqui. Teve algum problema comigo, com a marcação ou com demora pra te responderem?
[Tudo certo] [Teve, sim]
*[texto fixo `parceiros.pos_sessao`, modelo da Meta `pos_primeira_sessao_parceiro`]*

**Mariana:** *toca em [Tudo certo]*

**Sofia:** E, de 1 a 10, o quanto você indicaria a Allos pra alguém que está procurando terapia? 1 é de jeito nenhum, e 10 é com certeza.
*[texto fixo `parceiros.nps`, lista de 1 a 10]*

**Mariana:** *escolhe 9*

**Sofia:** E sobre o atendimento com a Ana: quer continuar ou prefere conhecer outra pessoa da equipe? Dá pra trocar a qualquer momento, agora ou mais pra frente.
[Quero continuar] [Quero trocar]
*[texto fixo `pos_sessao.continuar`, da terapia]*

**Mariana:** *toca em [Quero continuar]*

**Sofia:** Que bom! Se você conhece algum colega da Profectum pra quem terapia faria bem, é só encaminhar a próxima mensagem: toca e segura nela e escolhe "Encaminhar". Ela fala só do benefício, nada sobre você.
*[texto fixo `parceiros.convite`, abertura "Que bom!", no lugar do `pos_sessao.fechamento_google`]*

**Sofia:** *Terapia na Allos, pela parceria com a Profectum*

Quem trabalha na Profectum pode fazer terapia na Allos por R$ 100 por mês, descontados direto no salário, pela parceria entre as duas.

As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. Quem atende passou por uma seleção com mais de 300 candidatos por vaga, tem supervisão e é avaliado pelos próprios pacientes. E o que se conversa na terapia fica só entre o paciente e quem atende.

Pra começar, é só chamar a Sofia, a assistente da Allos, por este link: {{link_captacao}}
*[texto fixo `parceiros.convite_colegas` (desconto em folha)]*

**Rotina do mês** (sem a Mariana ver):

- **Dia 17, 9h, para a Ana:** "Oi, Ana! Aqui é a Sofia, da Allos. No dia 22 sai o relatório da Profectum. Confere se todas as sessões de Mariana estão registradas no Hamilton, inclusive as que não aconteceram e contam?" *[`parceiros.lembrete_registro`, modelo da Meta `lembrete_registro_parceiro`]*
- **Dia 22, 9h, para a coordenação:** "Relatório da Profectum pronto: 17 pessoas em atendimento, 58 sessões realizadas. Confira e envie. Nota fiscal do mês: R$ 3.400." *[pendência; onde ela abre é A13; 17 × R$ 200, pela ficha, com D4 decidindo quem conta]*

### 7.2 Parceiro paga tudo · Prefeitura de Materlândia

Chega pelo link da prefeitura, confirma o vínculo, vai só pelo horário e pergunta se paga alguma
coisa.

**Rodrigo:** Olá! Gostaria de fazer terapia na Allos. Vim pela Prefeitura de Materlândia.
*[mensagem pronta do link de captação da prefeitura: o código reconhece o parceiro]*

**Sofia:** Oi! Aqui é a Sofia, assistente virtual da Allos.
*[fala do modelo · identificação (A7)]*

**Sofia:** Só pra eu confirmar o benefício: você trabalha na Prefeitura de Materlândia?
[Sim, trabalho] [Não trabalho]
*[texto fixo `parceiros.vinculo`: a ficha de Materlândia confirma sempre, porque o link não diz que a pessoa trabalha lá]*

**Rodrigo:** sim, sou da secretaria de obras
*[escreveu em vez de tocar: o prompt do reconhecimento registra a declaração com as palavras dele (`registrar_vinculo`)]*

**Sofia:** Antes de seguir: eu sou uma inteligência artificial. Como a Allos leva a sério os seus dados, você tem a opção de não me contar nada sensível. Os detalhes estão aqui: {{link_detalhes}}
*[texto fixo `aviso.ia` (A4)]*

**Sofia:** Sobre sigilo: nada do que você me contar aqui, nem do que conversar na terapia, vai pra Prefeitura de Materlândia. Uma vez por mês, ela recebe só números de todo mundo junto, como quantas pessoas estão em terapia, quantas sessões aconteceram e a média das avaliações, sem o nome de ninguém.
*[texto fixo `parceiros.sigilo` (A4)]*

**Sofia:** Pra eu encontrar o terapeuta certo, você pode escolher entre duas opções: *(o mesmo `parceiros.aviso_escolha` da 7.1)*
[Pode perguntar] [Só pelo horário] [Não entendi]

**Rodrigo:** *toca em [Só pelo horário]*

**Sofia:** *(a mesma `parceiros.apresentacao` da 7.1)*
*[texto fixo; logo depois de [Só pelo horário], como na terapia]*

**Sofia:** Pela parceria com a Prefeitura de Materlândia, a sua terapia na Allos é paga por ela: você não paga nada. As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. *Se você não se sentir bem com quem te atender, dá pra trocar.*

Quer começar?
[Quero começar]
*[texto fixo `parceiros.beneficio` (paga tudo)]*

**Rodrigo:** mas nao tem nada pra pagar mesmo? nem taxa?

**Sofia:** Você não paga nada: a sua terapia é paga pela Prefeitura de Materlândia. Não tem mensalidade, boleto nem Pix.
*[texto fixo `parceiros.valor` (paga tudo), pelo `enviar_valores` do prompt das objeções com o bloco de parceiros]*

**Sofia:** Bora marcar?
[Quero começar]
*[fala do modelo + botão · `oferecer_escolha`]*

**Rodrigo:** *toca em [Quero começar]*

**Sofia:** Agora só faltam uns dados, e aí a gente acha o seu horário.
*[texto fixo `parceiros.dados_abertura` (A1)]*

**Sofia:** Me passa o seu nome completo e a sua idade?
*[texto fixo `dados.abertura_nome_e_idade` (A1)]*

**Rodrigo:** Rodrigo Alves Pereira, 41

*(horário e reserva como na 7.1, sem o resumo dos dados: `horario.disponibilidade`, `horario.lista`, `horario.reservado`. O terapeuta recebe o mesmo `parceiros.paciente_novo`: "O pagamento é resolvido pela parceria" vale para os dois modelos.)*

**Depois da primeira sessão:** `parceiros.pos_sessao`, `parceiros.nps` e `pos_sessao.continuar`,
como na 7.1. Se ele quiser continuar e tiver respondido [Tudo certo]:

**Sofia:** Que bom! Se você conhece algum colega da Prefeitura de Materlândia pra quem terapia faria bem, é só encaminhar a próxima mensagem: toca e segura nela e escolhe "Encaminhar". Ela fala só do benefício, nada sobre você.
*[texto fixo `parceiros.convite`]*

**Sofia:** *Terapia na Allos, pela parceria com a Prefeitura de Materlândia*

Quem trabalha na Prefeitura de Materlândia pode fazer terapia na Allos sem pagar nada, pela parceria entre as duas.

As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. Quem atende passou por uma seleção com mais de 300 candidatos por vaga, tem supervisão e é avaliado pelos próprios pacientes. E o que se conversa na terapia fica só entre o paciente e quem atende.

Pra começar, é só chamar a Sofia, a assistente da Allos, por este link: {{link_captacao}}
*[texto fixo `parceiros.convite_colegas` (paga tudo)]*

**Aos 60 dias**, em terapia e melhor: o mesmo convite, com a abertura "Obrigada! Que bom saber que
você está melhor.", no lugar do `sessenta.fechamento_avaliacao` e do
`sessenta.fechamento_indicacao`.

**Rotina do mês:** o mesmo lembrete do dia 17. No dia 22: "Relatório da Prefeitura de Materlândia
pronto: 12 pessoas em atendimento, 41 sessões realizadas. Confira e envie. Nota fiscal do mês:
R$ 4.510." *[41 × R$ 110, pela ficha; se "não aconteceu e conta" entra, é D5]*

### 7.3 Sem direito · mora em Materlândia e não trabalha na prefeitura

Mostra A7: quem não tem direito e quer ser atendido volta à identificação.

**Luciana:** Olá! Gostaria de fazer terapia na Allos. Vim pela Prefeitura de Materlândia.

**Sofia:** Oi! Aqui é a Sofia, assistente virtual da Allos.
*[fala do modelo · identificação]*

**Sofia:** Só pra eu confirmar o benefício: você trabalha na Prefeitura de Materlândia?
[Sim, trabalho] [Não trabalho]
*[texto fixo `parceiros.vinculo`]*

**Luciana:** *toca em [Não trabalho]*

**Sofia:** Entendi. Infelizmente, o benefício da Prefeitura de Materlândia é só pra quem trabalha lá, então não dá pra oferecer nesse caso. Mas a Allos atende qualquer pessoa fora da parceria, do jeito de sempre. Quer que eu te explique como funciona?
[Quero, sim] [Agora não]
*[texto fixo `parceiros.sem_vinculo`]*

**Luciana:** *toca em [Quero, sim]*

**Sofia:** Te explico, sim.
*[fala do modelo · identificação, de volta para o que falta: nome, idade e, depois, para quem (A7)]*

**Sofia:** Pra gente começar, me conta qual é o seu nome e a sua idade, por favor?
*[texto fixo `identificacao.nome_e_idade`, novo neste PR]*

**Luciana:** Luciana, 29. É pra mim mesmo.

*(daqui em diante, a terapia do jeito de sempre, a partir do `aviso.ia`: a escolha com "a melhor
opção", a apresentação com a Clínica Allos, as duas clínicas com a garantia em negrito, o pagamento
e o resumo dos dados. O link da página de
detalhes volta a ser o da terapia.)*
