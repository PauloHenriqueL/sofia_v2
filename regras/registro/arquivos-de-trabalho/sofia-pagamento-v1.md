# Pagamento · textos fixos · versão 1 (13 de dezembro de 2026)

Etapa 9 da arquitetura. Por enquanto, este é o arquivo dos textos do pagamento; na montagem final, eles vão para o arquivo único de textos fixos.

## Aprovado em 13 de dezembro

Revisto com o retorno do Alan: a garantia foi para a bolha 2, e o travessão vale só para este texto (ele não quer travessão em tudo; parênteses e vírgulas são mais normais).

**Quando sai:** logo depois de qualquer escolha que leva ao pagamento: [Clínica-escola], [Clínica Allos], "Tem vaga, sim!" (R$ 200 e R$ 150), [Quero começar] do `vaga_aberta` e [R$ 250, sem fila]. Quem disse que só pode começar mais adiante recebe esta mensagem no dia combinado para chamá-la, pelo [Vamos retomar] (arquitetura, etapa 9; Alan, 14 de dezembro). Se o pagamento cair com a janela de 24 h fechada, a Sofia avisa pelo modelo `pagamento_recebido` (arquitetura, seção 3.5).

**Bolha 1:**

> Pra começar, é só pagar a primeira mensalidade, de R$ {{valor}}. Assim que o pagamento cair, você escolhe o horário. E, se não gostar, a gente devolve.

(Bolha 1 trocada pelo resultado da LGPD, 14 de dezembro: sai o contrato e entra a garantia, que por isso saiu do começo da bolha 2.)

Nas faixas de R$ 200 e R$ 150, depois da primeira frase (também para quem vem do `vaga_aberta`):

> A vaga nesse valor fica reservada pra você até {{amanhã | hoje}}, às 21h.

**Bolha 2:**

> Como prefere pagar? No Pix Automático, você autoriza uma vez – no app do banco – e os próximos meses saem sozinhos. Dá pra cancelar quando quiser, pelo próprio app.

Botões: [Pix Automático] [Pix todo mês] [Cartão]

**Depois do botão:**

- [Pix Automático]: "Aqui está o link: {{link}}. Na hora de pagar, o app do banco vai pedir pra você autorizar os próximos meses. O pagamento se confirma sozinho, sem você precisar mandar comprovante."
- [Pix todo mês]: "Aqui está o link: {{link}}. Nos próximos meses, eu te mando o Pix aqui, no dia do vencimento. O pagamento se confirma sozinho, sem você precisar mandar comprovante."
- [Cartão]: "Aqui está o link: {{link}}. Nos próximos meses, a cobrança cai sozinha no cartão."

**Reserva nas faixas:** a mesma do `vaga_aberta`, até as 21h do dia seguinte ao "Tem vaga, sim!", e o link da faixa vence junto. Se a pessoa voltar depois, a Sofia confere a vaga de novo: com vaga, segue; sem vaga, fila. Para quem vem do `vaga_aberta`, a linha repete o prazo que a mensagem já deu. Motivo: a vaga da faixa é limitada; sem prazo, a Sofia teria de segurar a vaga sem fim ou dizer "não tem mais" a quem ouviu "tem vaga".

**Por que assim:**

- A garantia volta na hora de pagar, que é quando pesa pagar antes de conhecer o terapeuta.
- O Pix Automático vem explicado porque é novo. A autorização se cancela pelo app do banco, a qualquer momento, sem falar com quem cobra (Serasa; TecMundo).
- A primeira bolha já diz o que vem depois, para o pagamento não parecer o fim da conversa.
- Se o Pix Automático não estiver liberado na conta da Allos (seção 3.6, Conferir), o botão e a explicação saem.

## Aprovado em 13 de dezembro: quem recebe a mensagem do pagamento e não paga

Um lembrete só, como nas outras etapas, no horário da segunda retomada (23 horas depois da última mensagem da pessoa; entre 22h e 6h, às 18h), repetindo o que ficou pendente. Depois dele, a Sofia não procura mais.

1. Parou antes de escolher como pagar:

   > Oi, {{nome}}! Falta só você escolher como prefere pagar a primeira mensalidade, de R$ {{valor}}.

   Botões: [Pix Automático] [Pix todo mês] [Cartão]

2. Já recebeu o link:

   > Oi, {{nome}}! O link da primeira mensalidade continua aqui: {{link}}. Assim que o pagamento cair, você já escolhe o horário.

Nas faixas, o lembrete não fala da reserva (Alan: já foi dito uma vez; repetir vira venda agressiva por escassez). Ele só sai no máximo às 18h do dia em que a reserva vence, para o link ainda valer quando chegar.

## Decidido em 13 de dezembro (varredura do "já falou, tá falado")

1. Não adotado: a frase da reserva continua na bolha 1 também para quem vem do `vaga_aberta` (Alan: não precisa tirar).
2. Aprovado: no prompt da voz, nos limites gerais, a linha das objeções passa a valer para tudo e cobre o prazo real: "Você não pressiona: não inventa urgência nem escassez, e um prazo que um texto fixo já deu você só repete se a pessoa perguntar."

## Recusado em 13 de dezembro: aviso de falta de horário compatível antes de cobrar

A proposta (avisar antes do pagamento, com [Rever condições] [Me chama depois] [Opções fora da Allos]) foi recusada pelo Alan e saiu da arquitetura, junto com a conferência de horário antes de cobrar. Motivos dele: a pessoa só fala de horário depois de pagar, então o aviso seria impreciso; a Allos mantém sobra de terapeutas e nunca teve falta de horário em três anos; com online e sem restrições demais, praticamente sempre bate; o caso raro vai para a coordenadora, que sempre dá um jeito. O aviso era preguiçoso e criava atrito à toa. Ver `sofia-horario-v1.md` para o caminho que ficou.
