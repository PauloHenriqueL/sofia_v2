# Faixas · textos depois de cada faixa · versão 2 (13 de dezembro de 2026)

Ponto 4 do bloco das faixas. **Aplicado no passo 0** em `sofia-textos-preco-e-decisao.md`, seção 6, que passa a ser a fonte dos textos. Este arquivo fica como registro das decisões e dos porquês. A faixa de até R$ 100 está na mesma seção, e a lista, em `sofia-lista-de-fora-v2.md`.

## Aprovado em 13 de dezembro

**R$ 160 vira R$ 150.** Múltiplos de 50 são mais fáceis de entender. O R$ 150 passa a funcionar como o R$ 200: com vaga, a venda segue; sem vaga, fila daquela faixa. A vaga sai das tags do Hamilton (Alan, 13 de dezembro): o R$ 200 depende de terapeuta com a tag Prioridade e horário livre; o R$ 150, de terapeuta com Prioridade e Novato. Os casos de cada faixa vão só para esses terapeutas. Sai o caminho antigo do R$ 160 (estagiário com a tag, volta em cerca de 1 hora com os horários).

**Pergunta das faixas** (só muda o número do meio e o botão):

> Tudo bem. Qual dessas faixas cabe no seu bolso? Por sessão, dá uns R$ 50, R$ 35 ou até R$ 25.

Botões: [R$ 200 por mês] [R$ 150 por mês] [Até R$ 100 por mês]

O R$ 150 dá R$ 37,50 por sessão num mês de quatro semanas e R$ 30 num de cinco; pelo mesmo critério do "uns R$ 60", "uns R$ 35".

**R$ 200 e R$ 150, iguais nas duas faixas:**

1. Logo depois do toque:

   > Me dá uns minutinhos pra eu ver se tem vaga nesse valor.

2. Cinco minutos depois, com vaga:

   > Tem vaga, sim! Na clínica-escola, fica R$ {{faixa}} por mês pra você. Nessa faixa, às vezes forma fila, porque a procura é maior do que a gente consegue atender. No seu caso, você não vai precisar esperar.

   Depois vem a mensagem do pagamento (`sofia-pagamento-v1.md`).

3. Cinco minutos depois, sem vaga:

   > Agora não tem vaga nesse valor. A procura por essa faixa é maior do que a gente consegue atender de uma vez, então forma fila, mas ela costuma andar bem rápido. Você já entra nela e só paga quando a sua vaga abrir. Aí eu te chamo aqui. Se preferir começar logo, no valor normal da clínica-escola, R$ 250 por mês, não tem fila.

   Botões: [Fico na fila] [R$ 250, sem fila] [Opções fora da Allos]

   - [Fico na fila]:

     > Combinado. Quando a vaga abrir, eu te chamo aqui.

   - [R$ 250, sem fila]: segue para o pagamento, no valor normal, e a pessoa sai da fila.
   - [Opções fora da Allos]: a mesma lista da faixa de até R$ 100 (bolhas 1 a 3). A pessoa continua na fila, porque as duas esperas podem correr juntas e o que importa é ela começar logo, na Allos ou fora (aprovado junto com o `vaga_aberta`).

**Por que assim:**

- "Consegui!" saiu: a Sofia confere uma tabela, e consulta não é conquista. Pelo mesmo motivo, a primeira resposta trocou "ver se consigo esse valor" por "ver se tem vaga nesse valor".
- A mensagem com vaga fala da fila (Alan): sem isso, a checagem parece truque, e quem indicar um amigo pode prometer uma condição que ele talvez não tenha. "No seu caso" deixa claro que a condição depende do momento.
- A mensagem sem vaga explica o motivo da fila (espera explicada parece mais curta e mais justa; Maister, 1985), sem falar de margem, que poderia fazer a pessoa se sentir um peso.
- "Não tem fila" nos R$ 250, e não "nunca": também ali pode faltar horário compatível com o que a pessoa precisa. (Revisto em 13 de dezembro: o motivo acima não vale, porque a Allos nunca teve falta de horário. O "não tem fila" fica pelo motivo do Alan: o ponto do texto é a diferença entre pagar o valor cheio ou não. A volta ao "nunca" foi recusada.)
- Três botões com o mesmo peso, para a mensagem não parecer empurrar o valor mais alto. O botão de R$ 250 diz o valor porque as faixas também são na clínica-escola.

**Quando a vaga abre: modelo `vaga_aberta`** (aprovado em 13 de dezembro). A fila não anda de um em um: as vagas abrem em grupo, quando a Allos traz mais gente para atender (processo seletivo ou banco de talentos), e a fila é o sinal de que é preciso trazer mais gente. Quando a tabela volta a ter vaga, o modelo vai para todos da fila daquela faixa, entre 9h e 21h:

> Oi, {{nome}}! Aqui é a Sofia, da Allos. Abriram vagas de R$ {{faixa}} por mês na clínica-escola, e uma está reservada pra você até amanhã, às 21h. Depois disso, ela pode ir pra outra pessoa. Quer começar?

Botões: [Quero começar] [Agora não dá] [Não preciso mais]

- [Quero começar]: segue para o pagamento. Quem responde no prazo tem a vaga garantida.
- [Agora não dá]:

  > Tudo bem. Quando puder, é só me chamar aqui, que eu vejo se ainda tem vaga.

- [Não preciso mais]:

  > Tudo bem. Se precisar, é só me chamar aqui.

- Depois de [Agora não dá], de [Não preciso mais] ou sem resposta até o prazo, a pessoa sai da fila e a Sofia não a procura de novo. Se ela escrever depois, a Sofia confere se há vaga: com vaga, a venda segue; sem vaga, ela recebe de novo a mensagem da fila. Quem já começou terapia em outro lugar sai sem receber oferta, como no contato dos 60 dias.

O prazo vai até o fim do dia seguinte porque o modelo sai entre 9h e 21h, e assim sempre inclui uma tarde inteira, quando as respostas no WhatsApp se concentram (Blip). Sem prazo, alguém poderia responder semanas depois, com outra fila já formada. A primeira versão ("depois passa pra próxima pessoa da fila") foi refeita porque supunha uma fila que anda de um em um, o que é falso.

**Prompt das faixas** (aprovado em 13 de dezembro): as vagas abrem em grupo, quando a Allos traz mais gente para atender; não existe posição na fila, e a Sofia não promete data.

**Lembrete 18c** (aprovado em 13 de dezembro), para quem some na pergunta das faixas; substitui a versão do bloco 2. Vai para a seção 7 dos textos de preço, junto com as versões (a) e (b) do bloco 2:

> Oi, {{nome}}! Ainda dá pra eu te ajudar a achar um valor que caiba no seu bolso. Falta só você me dizer qual dessas faixas dá pra você. Os valores são por mês, não por sessão.

Botões: [R$ 200 por mês] [R$ 150 por mês] [Até R$ 100 por mês]

"Te ajudar a achar", e não "ver se consigo" (consulta não é conquista) nem "ver se tem vaga" (a faixa de até R$ 100 não depende de vaga na Allos).

## Pendente

- (Decidido em 13 de dezembro, com a mensagem do pagamento: a vaga fica reservada até as 21h do dia seguinte ao "Tem vaga, sim!", e o link da faixa vence junto. Ver `sofia-pagamento-v1.md`.)
