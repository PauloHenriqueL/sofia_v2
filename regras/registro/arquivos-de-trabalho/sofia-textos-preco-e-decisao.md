# Sofia · textos de preço e decisão

**Para a equipe.** Textos fixos da mensagem de preço, da decisão (etapa 6), das retomadas e do caminho do valor até as faixas (etapa 8), com o que cada botão faz e quando cada mensagem sai. O mapa das etapas está em `sofia-arquitetura-e-mudancas.md`. As indicações fora da Allos (faixa de até R$ 100 e outros motivos) estão em `sofia-lista-de-fora-v2.md`, e o pagamento, em `sofia-pagamento-v1.md`.

- Valores, links e prazos vêm do painel; os textos mostram os de hoje.
- O valor que a pessoa viu fica valendo para ela, mesmo que o painel mude depois.
- Negrito do WhatsApp entre asteriscos: `*Clínica Allos*`.
- São modelos da Meta a retomada combinada (seção 5) e o aviso de vaga aberta (seção 6). As outras mensagens vão dentro da janela de 24 h aberta pela última mensagem da pessoa.
- **No máximo duas vezes.** A Sofia não diz à mesma pessoa, mais de duas vezes, contando todas as conversas, que ajuda a escolher mesmo fora da Allos. Um campo por pessoa conta quantas vezes ela ouviu a ideia: abaixo de dois, o texto sai com a frase e soma um; com dois, sai a versão sem ela. Quem escolhe a versão é o código. Neste arquivo, a regra vale para a segunda retomada, a resposta a [Opções fora da Allos] e o fechamento do pitch de quem chegou escrevendo; fora dele, para o lembrete das objeções e os fechamentos dos 60 dias. Não contam o botão [Opções fora da Allos], a indicação dos lugares de fora e a resposta quando a pessoa pergunta se a Sofia indica lugares de fora.

---

## 1. Mensagem de preço

**Quando:** a qualquer momento em que a pessoa perguntar o preço.

Durante a apresentação, quando a decisão vem logo em seguida:

> A mensalidade é R$ 250, uns R$ 60 por sessão. E temos uma opção pra quem quer garantir um dos terapeutas mais bem avaliados. Já te explico direitinho.

Antes da apresentação, porque a explicação ainda vai demorar:

> A mensalidade é R$ 250, uns R$ 60 por sessão. E temos opções pra quem precisa de um valor menor e pra quem quer garantir um dos terapeutas mais bem avaliados. Daqui a pouco te explico direitinho. Antes, quero entender o que você procura, pra te ajudar a escolher.

Depois, a conversa segue na etapa em que estava.

Depois da decisão, a pergunta de valor (quanto é, quanto fica por sessão) é respondida pelo prompt das objeções com este texto, nos valores que a pessoa viu:

> Na Clínica Allos, a mensalidade é R$ 500, uns R$ 120 por sessão. Na clínica-escola, R$ 250, uns R$ 60 por sessão.

---

## 2. Decisão (etapa 6)

**Quando:** logo depois da apresentação.

> Você pode escolher entre duas clínicas:
>
> *Clínica Allos* · R$ 500 por mês, uns R$ 120 por sessão
> Aqui você garante que quem te atende é professor, supervisor ou um dos mais bem avaliados pelos pacientes entre os estagiários e os alunos da nossa pós-graduação. Dá pra ver como eles atendem, em sessões com pacientes simulados: [link da playlist]
>
> *Clínica-escola* · R$ 250 por mês, uns R$ 60 por sessão
> Toda a equipe da Clínica Allos também atende aqui, junto com os estagiários e os alunos da pós que passaram há pouco pelo processo seletivo. Por isso, eles ainda não acumularam avaliações suficientes pra entrar lá.
>
> Nas duas, você troca de terapeuta quando quiser. E, se não gostar, é só pedir que a gente devolve a primeira mensalidade.
>
> Pra começar, qual faz mais sentido pra você?

Botões: [Clínica Allos] [Clínica-escola] [Opções fora da Allos]

- [Clínica Allos] e [Clínica-escola]: pagamento (etapa 9).
- [Opções fora da Allos]: seção 6.
- Se a pessoa escrever em vez de tocar: objeções (etapa 7).

---

## 3. Primeira retomada

**Quando:** 40 minutos depois da última mensagem da pessoa, se ela não respondeu à decisão. A qualquer hora.

> {{nome}}, ficou alguma dúvida sobre as duas clínicas? Se quiser, te explico com mais calma a diferença entre elas.

Sem botões.

---

## 4. Segunda retomada

**Quando:** 23 horas depois da última mensagem da pessoa, perto do fim da janela de 24 h. Se esse horário cair entre 22h e 6h, ela é antecipada para as 18h. É a última retomada.

> Oi, {{nome}}! Passando uma última vez por aqui. Procurar ajuda é a parte mais difícil, e essa você já fez. Agora é escolher onde. Se for na Allos e você não gostar, a gente devolve o valor do primeiro mês. Se preferir outro lugar, eu te ajudo a encontrar.

Botões: [Clínica Allos] [Clínica-escola] [Opções fora da Allos]

Para quem já ouviu duas vezes que a Sofia ajuda mesmo fora da Allos, sem a última frase:

> Oi, {{nome}}! Passando uma última vez por aqui. Procurar ajuda é a parte mais difícil, e essa você já fez. Agora é escolher onde. Se for na Allos e você não gostar, a gente devolve o valor do primeiro mês.

- [Clínica Allos] e [Clínica-escola]: pagamento (etapa 9).
- [Opções fora da Allos]: seção 6, na versão sem a frase do trabalho.
- Se a pessoa escrever em vez de tocar: objeções (etapa 7).

**Regras das duas retomadas**

- São duas no total. Se a pessoa responder, a retomada pendente cai. Se ela voltar a ficar em silêncio na mesma etapa, as que faltam contam da nova mensagem dela.
- O horário de 18h vem dos dados de resposta a mensagens (seção 9 da arquitetura).

| Última mensagem da pessoa | Primeira retomada | Segunda retomada |
|---|---|---|
| 9h | 9h40 | 8h do dia seguinte |
| 14h | 14h40 | 13h do dia seguinte |
| 23h30 | 0h10 | 18h do dia seguinte |
| 2h | 2h40 | 18h do mesmo dia |

---

## 5. Retomada combinada

**[Me chama depois]**, que o prompt das objeções aciona (`como_botao`) quando a pessoa pede para ser chamada depois sem dizer o dia:

> Claro. Quando fica bom eu te chamar? Se tiver um dia certo, é só me dizer.

Botões: [Amanhã] [Semana que vem] [Mês que vem]

Depois da escolha:

> Combinado, te chamo {{quando}}.

{{quando}} já diz o dia certo: "amanhã", "na terça, dia 15", "no dia 11 de janeiro". Se a pessoa escrever algo que não é um dia ("quando cair o salário"), o modelo combina com ela.

**Quando sai o contato**

- Amanhã: o dia seguinte.
- Semana que vem: o mesmo dia da semana, sete dias depois.
- Mês que vem: dia 10 do mês seguinte, quando o salário costuma já ter caído.
- Dia escrito pela pessoa: esse dia.
- Fim de semana: só quando é o dia que a própria pessoa escreveu; quando a Sofia escolhe o dia, passa para a segunda-feira.
- No mesmo horário em que a pessoa respondeu. Se ele cair fora das 9h às 21h, horário dos modelos da Meta, às 18h.

**No dia, o modelo `retomada_combinada` (Meta):**

> Oi, {{nome}}! Aqui é a Sofia, da Allos. Como combinamos, voltei pra gente continuar de onde parou. Vamos?

Botões: [Vamos retomar] [Agora não]

- [Agora não]:

  > Tudo bem. Quando quiser, é só me chamar aqui, que eu respondo a qualquer hora. Se cuida!

- [Vamos retomar], para quem parou na decisão ou nas objeções:

  > E aí, já se decidiu entre as duas clínicas?

  Botões: [Clínica Allos] [Clínica-escola] [Me relembra]. [Me relembra] manda de novo a decisão (seção 2), com os valores que a pessoa viu.
- [Vamos retomar], para quem já tinha escolhido a clínica ou a faixa e só podia começar mais adiante (arquitetura, etapa 9): o que viria depois da escolha. Na clínica, a mensagem do pagamento (`sofia-pagamento-v1.md`); no R$ 200 e no R$ 150, a conferência da vaga, como no primeiro pedido (seção 6).
- [Vamos retomar], para quem pediu para ser chamada em outra etapa (pagamento, faixas, fila, neuro): a pergunta pendente dessa etapa, de onde parou. `programar_retomada` existe em toda etapa em que a pessoa pode pedir para ser chamada depois.
- [Vamos retomar], no contato dos 60 dias: as perguntas seguem de onde pararam.

---

## 6. Opções fora da Allos e faixas (etapa 8)

**[Opções fora da Allos]**, da decisão (seção 2), da segunda retomada (seção 4) ou do lembrete das objeções, ou o mesmo pedido por escrito, sem o motivo (o prompt das objeções aciona o botão):

> Claro. Meu trabalho é te ajudar a escolher a melhor opção pra você, mesmo que seja fora da Allos. Pra eu te indicar o lugar certo, preciso entender o motivo: o que te fez querer procurar fora?

Sem a frase do trabalho quando a mensagem anterior da Sofia acabou de dizer a mesma ideia (a segunda retomada e o lembrete das objeções dizem), ou quando a pessoa já a ouviu duas vezes.

> Claro. Pra eu te indicar o lugar certo, preciso entender o motivo: o que te fez querer procurar fora?

A resposta vai para o prompt das objeções: se for o valor, é o caminho do valor; se for outra coisa, é a objeção (etapa 7), inclusive presencial e plano de saúde (`indicar_fora`, em `sofia-objecoes.md`). O pitch acontece uma vez por conversa: se ele já aconteceu e a resposta é o valor, a conversa vai direto à pergunta das faixas.

**Caminho do valor.** O prompt das objeções faz o pitch (sequência em `sofia-objecoes.md`) e termina com o fechamento:

> Se, pensando bem, a clínica-escola fizer sentido pra você, é só tocar nela. Se não, vou só te perguntar a faixa de preço que cabe no seu bolso, e te mostro as outras opções.

Botões: [Clínica-escola] [Quero outras opções]

**Quem chega ao caminho do valor escrevendo,** sem passar por [Opções fora da Allos] (achou caro, disse que não cabe, pediu desconto), recebe o pitch direto e o fechamento com a frase do trabalho na frente, porque ainda não a ouviu:

> Meu trabalho é te ajudar a encontrar um lugar que dê pra pagar, mesmo que não seja na Allos. Se, pensando bem, a clínica-escola fizer sentido pra você, é só tocar nela. Se não, vou só te perguntar a faixa de preço que cabe no seu bolso, e te mostro as outras opções.

Botões: [Clínica-escola] [Quero outras opções]

Se ela já ouviu a frase do trabalho duas vezes, sai o fechamento anterior, sem a frase.

**[Quero outras opções]:**

> Tudo bem. Qual dessas faixas cabe no seu bolso? Por sessão, dá uns R$ 50, R$ 35 ou até R$ 25.

Botões: [R$ 200 por mês] [R$ 150 por mês] [Até R$ 100 por mês]

A mensagem não diz o que é na Allos e o que é fora. Se a pessoa escrever em vez de tocar, a resposta vai para o modelo, pelo prompt das faixas.

**[Até R$ 100 por mês]:** indicações fora da Allos, em três bolhas. A lista fica na planilha "Clínicas-escola por capital (Sofia)": dois lugares nacionais e online, sempre, e um regional pelo DDD, quando houver (`sofia-lista-de-fora-v2.md`).

Bolha 1, com três lugares:

> Separei três lugares que provavelmente cabem no seu bolso. Aqui na Allos, a gente sempre dá prioridade ao rigor técnico, inclusive quando indica outros lugares. Por isso, é bem provável que eles tenham fila: são lugares muito procurados.

Com dois lugares (sem clínica-escola na capital do DDD), a primeira frase vira "Separei dois lugares gratuitos."

Bolha 2: os dois itens nacionais e, quando houver, o regional, no formato da coluna "Texto da Sofia" da planilha.

Bolha 3, só para quem recebeu o aviso dos 60 dias na ponte (`aviso_60_dias`):

> Pra conferir se essas indicações fizeram sentido pra você, daqui a uns dois meses eu te escrevo perguntando se conseguiu começar e como foi. O que você me contar ajuda a gente a escolher melhor os lugares que indica.

Aos 60 dias, quem recebeu a lista ganha a pergunta "Foi por uma das indicações que eu te fiz?" (`sofia-contatos-especificacao.md`, seção 4).

Nota sobre o R$ 150 (fica aqui por histórico; vale para a faixa de R$ 150, na seção 6): o R$ 150 dá R$ 37,50 por sessão num mês de quatro semanas e R$ 30 num de cinco; pelo mesmo critério do "uns R$ 60", "uns R$ 35".

**[R$ 200 por mês] e [R$ 150 por mês]** funcionam igual. A vaga sai das tags do Hamilton (arquitetura, seção 3.4): o R$ 200 depende de terapeuta com a tag Prioridade e horário livre; o R$ 150, de terapeuta com Prioridade e Novato. Os casos de cada faixa vão só para esses terapeutas.

1. Logo depois do toque:

   > Me dá uns minutinhos pra eu ver se tem vaga nesse valor.

2. Cinco minutos depois, com vaga:

   > Tem vaga, sim! Na clínica-escola, fica R$ {{faixa}} por mês pra você. Nessa faixa, às vezes forma fila, porque a procura é maior do que a gente consegue atender. No seu caso, você não vai precisar esperar.

   Depois vem a mensagem do pagamento (`sofia-pagamento-v1.md`). A vaga fica reservada até as 21h do dia seguinte, e o link da faixa vence junto.

3. Cinco minutos depois, sem vaga:

   > Agora não tem vaga nesse valor. A procura por essa faixa é maior do que a gente consegue atender de uma vez, então forma fila, mas ela costuma andar bem rápido. Você já entra nela e só paga quando a sua vaga abrir. Aí eu te chamo aqui. Se preferir começar logo, no valor normal da clínica-escola, R$ 250 por mês, não tem fila.

   Botões: [Fico na fila] [R$ 250, sem fila] [Opções fora da Allos]

   - [Fico na fila]:

     > Combinado. Quando a vaga abrir, eu te chamo aqui.

   - [R$ 250, sem fila]: segue para o pagamento, no valor normal, e a pessoa sai da fila.
   - [Opções fora da Allos]: a mesma lista da faixa de até R$ 100 (bolhas 1 a 3). A pessoa continua na fila, porque as duas esperas podem correr juntas e o que importa é ela começar logo, na Allos ou fora.

**Quando a vaga abre: modelo `vaga_aberta` (Meta).** As vagas abrem em grupo, quando a Allos traz mais gente para atender (processo seletivo ou banco de talentos). Quando os casos livres dos terapeutas com as tags da faixa cobrem a fila inteira, o modelo vai para todos da fila daquela faixa, entre 9h e 21h; enquanto houver fila, quem chega entra nela, e cada reserva aberta desconta dos casos livres até vencer (Alan, 14 de dezembro; arquitetura, seção 1):

> Oi, {{nome}}! Aqui é a Sofia, da Allos. Abriram vagas de R$ {{faixa}} por mês na clínica-escola, e uma está reservada pra você até amanhã, às 21h. Depois disso, ela pode ir pra outra pessoa. Quer começar?

Botões: [Quero começar] [Agora não dá] [Não preciso mais]

- [Quero começar]: segue para o pagamento. Quem responde no prazo tem a vaga garantida.
- [Agora não dá]:

  > Tudo bem. Quando puder, é só me chamar aqui, que eu vejo se ainda tem vaga.

- [Não preciso mais]:

  > Tudo bem. Se precisar, é só me chamar aqui.

- Depois de [Agora não dá], de [Não preciso mais] ou sem resposta até o prazo, a pessoa sai da fila e a Sofia não a procura de novo. Se ela escrever depois, a Sofia confere se há vaga: com vaga, a venda segue; sem vaga, ela recebe de novo a mensagem da fila. Quem já começou terapia em outro lugar sai sem receber oferta, como no contato dos 60 dias.

**Sobre a fila** (prompt das faixas): as vagas abrem em grupo, quando a Allos traz mais gente para atender; não existe posição na fila, e a Sofia não promete data.

---

## 7. Lembrete no caminho do valor

**Quando:** se a pessoa some depois da pergunta do motivo (resposta a [Opções fora da Allos]), do fechamento do pitch ou da pergunta das faixas. Um só, no mesmo horário da segunda retomada: 23 horas depois da última mensagem dela; entre 22h e 6h, às 18h. Repete a pergunta em que ela parou, com os botões dela. Nenhuma versão diz que a Sofia ajuda mesmo fora da Allos: quem chega a este lembrete já ouviu. Não há [Agora não]: quem não quer seguir não toca, ou escreve.

**(a) Parou na pergunta do motivo:**

> Oi, {{nome}}! Pra eu te indicar o lugar certo, só falta saber o que pesou mais: o valor ou outra coisa?

Botões: [O valor] [Outra coisa]

- [O valor]: caminho do valor, com o pitch, ou direto às faixas se o pitch já aconteceu.
- [Outra coisa]:

  > Claro. Me conta o que pesou, que eu te ajudo.

  A resposta vai para o prompt das objeções.

**(b) Parou no fechamento do pitch:**

> Oi, {{nome}}! Na clínica-escola, a sessão sai uns R$ 60. E, se não gostar, a gente devolve o valor do primeiro mês. Quer começar por ela, ou te mostro as outras opções?

Botões: [Clínica-escola] [Quero outras opções]

**(c) Parou na pergunta das faixas:**

> Oi, {{nome}}! Ainda dá pra eu te ajudar a achar um valor que caiba no seu bolso. Falta só você me dizer qual dessas faixas dá pra você. Os valores são por mês, não por sessão.

Botões: [R$ 200 por mês] [R$ 150 por mês] [Até R$ 100 por mês]
