# Horário · textos fixos · versão 1 (13 de dezembro de 2026)

Etapa 11 da arquitetura. Por enquanto, este é o arquivo dos textos de dados, horário e aviso de paciente novo; na montagem final, eles vão para o arquivo único de textos fixos.

## Decidido em 13 de dezembro

Saída C para a marcação, na variante do Alan, já conversada com a equipe: o horário escolhido fica reservado, a Sofia passa o contato da pessoa para o terapeuta, e ele a chama para se apresentar e confirmar. Se não der para começar já na primeira data (por exemplo, marcação na terça para a quarta), os dois combinam. A qualidade da escrita é o que mais importa aqui.

## Aprovado em 13 de dezembro

**Depois que a pessoa escolhe o horário:**

> Reservei com {{a Ana}} o horário de {{quarta-feira}}, às {{15h}}, que {{ela}} tem livre na agenda. Já passei o seu contato pra {{ela}}, e {{ela}} vai te chamar no WhatsApp, pelo número dela, pra se apresentar e confirmar com você. Se não der pra começar já {{nesta quarta, dia 16}}, vocês combinam a melhor data.

- "Reservei" e "tem livre na agenda" deixam o horário praticamente marcado e dizem de onde ele veio.
- "Confirmar com você" e a última frase deixam o terapeuta livre para decidir sobre a primeira data, que é onde mora o problema, sem soar como falha.
- "Pelo número dela" prepara a pessoa para atender um número que ela não conhece.
- Jurídico: a pessoa já pagou, e a mensagem não promete o horário como certo.

**Para a mensagem ser verdade:** o horário fica reservado no Hamilton até os dois fecharem (se mudar, o terapeuta atualiza); se não fecharem, a pessoa volta à Sofia para outro horário ou outro terapeuta, e a devolução continua valendo.

**Prazo do terapeuta (Alan, 13 de dezembro):** ele recebe uma notificação da Sofia; se não interagir com ela em 24 horas, a pendência vai para a coordenadora e o supervisor. Como as 24 horas são para responder à notificação, e não para chamar a pessoa, a mensagem fica sem prazo.

**Exclamação:** o "Pronto, {{nome}}!" saiu (Alan: cuidado com "!" desnecessário); "Pronto" também afirmava mais certeza do que há antes da confirmação.


## Aprovado em 13 de dezembro (versão para outro adulto e aviso ao terapeuta)

**Versão para quem marca por outro adulto** (o terapeuta chama o paciente, não quem está conversando; arquitetura, etapa 10). Para menor de idade, quem conversa é o responsável, e vale a versão aprovada.

> Reservei com {{a Ana}} o horário de {{quarta-feira}}, às {{15h}}, que {{ela}} tem livre na agenda. Já passei pra {{ela}} o contato de {{paciente}}, e {{ela}} vai chamar {{paciente}} no WhatsApp, pelo número dela, pra se apresentar e confirmar o horário. Se não der pra começar já {{nesta quarta, dia 16}}, os dois combinam a melhor data.

**Modelo `paciente_novo`, para o terapeuta** (modelo 5 da equipe, seção 3.5):

> Oi, {{nome}}! Aqui é a Sofia, da Allos. {{Paciente}} vai começar terapia com você e já pagou a primeira mensalidade. Reservei o seu horário de {{quarta-feira}}, às {{15h}}, e a primeira sessão seria {{na quarta, dia 16}}. Chama {{quem chamar}} no WhatsApp, pelo {{telefone}}, pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton.

Botões: [Vou chamar] [Não posso atender]

- [Vou chamar]: "Combinado. Depois de combinar a primeira sessão com {{paciente}}, me conta aqui o dia que ficou, ou marca no Hamilton." (troca aprovada mais abaixo, na varredura das pendências)
- [Não posso atender]: "Tudo bem. Eu aviso a coordenadora agora, e ela resolve com você." Vira chamado para a coordenadora.
- Sem toque em 24 horas: vai para a coordenadora e o supervisor (modelo `paciente_novo_sem_resposta`, mais abaixo).

{{quem chamar}} é o paciente ou, se for menor de idade, o responsável. O modelo não leva nada do que a pessoa contou na descoberta. Em projeto custeado pelo parceiro, a versão desta mensagem sai sem "e já pagou a primeira mensalidade" (texto a escrever).

## Aprovado em 13 de dezembro: contato de quem vai ser atendido

Alan: o importante é a informação existir, para casar com a mensagem do horário, e ser coletada também quando não há descoberta; adulto marcando para outro adulto é raro.

Alan perguntou se a Sofia já tem o contato do paciente quando alguém marca para outro adulto. Não tem: o passo de dados de hoje não pede. Proposta, no passo dos dados que faltam, só quando a terapia é para outro adulto (para menor de idade, o terapeuta chama o responsável, sem pergunta):

> Pra se apresentar, o terapeuta pode chamar {{paciente}} direto ou falar primeiro com você. O que você prefere?

Botões: [Chamar {{paciente}}] [Falar comigo]. O botão leva só o primeiro nome; se passar dos 20 caracteres que o WhatsApp aceita, vira [Chamar direto] (Alan, 14 de dezembro).

- [Chamar {{paciente}}]: "Qual é o WhatsApp de {{paciente}}?" A mensagem do horário sai na versão para outro adulto.
- [Falar comigo]: o terapeuta chama quem marcou; a mensagem do horário sai na versão de sempre. No aviso ao terapeuta, {{quem chamar}} vira "a {{nome}}, que fez a marcação".

Por que perguntar: a descoberta registra se o paciente sabe e topa, mas quem vai só pelo horário pula a descoberta; e um terapeuta ligar de surpresa para alguém que nem sabe da terapia pode constranger essa pessoa e expor quem marcou. Quem marcou sabe melhor qual caminho funciona.

## Aprovado em 13 de dezembro: terapeuta sem resposta em 24 horas

Modelo `paciente_novo_sem_resposta`, para a coordenadora e o supervisor, juntos (modelo 6 da equipe):

> Oi, {{nome}}! Aqui é a Sofia, da Allos. {{Ontem}} avisei {{terapeuta}} de um paciente novo, {{paciente}}, com horário reservado {{para quarta, dia 16, às 15h}}, e {{ele}} ainda não respondeu. Você pode ver com {{ele}} se já chamou {{paciente}}?

{{Ontem}}: o código escreve "Ontem" quando o modelo sai 24 horas depois do aviso; se o envio passou para a manhã seguinte, pela janela das 9h às 21h, escreve o dia do aviso ("Na segunda-feira"). Revisão de 14 de dezembro.

Botão: [Vou ver]. Resposta (Alan: não "Obrigada", e sim o lembrete de resolver a pendência; dá para resolver no Hamilton ou contando à Sofia, que atualiza o Hamilton): "Combinado. Quando resolver, me avisa aqui ou marca a pendência como resolvida no Hamilton." (Aprovado em 13 de dezembro, com os dois caminhos.) A mensagem cria uma pendência no Hamilton, como toda mensagem que pede ação à equipe; o [Vou ver] só mostra que alguém pegou o caso, e quem resolver marca no Hamilton.

Atalho: se a pessoa escrever dizendo que ninguém a chamou, a Sofia manda na hora o chamado para a coordenadora, sem esperar as 24 horas. Serve sobretudo quando a primeira data cai antes de o prazo acabar.

## Aprovado em 13 de dezembro (varredura da regra das pendências no Hamilton)

O aviso de paciente novo também pede uma ação fora da conversa (chamar o paciente e combinar a primeira sessão), então cria uma pendência no Hamilton, e a resposta ao [Vou chamar] troca o "Obrigada!" pelo lembrete:

> Combinado. Depois de combinar a primeira sessão com {{paciente}}, me conta aqui o dia que ficou, ou marca no Hamilton.

Com os dois caminhos (Alan): se o terapeuta conta à Sofia, ela atualiza a data da primeira sessão no Hamilton e fecha a pendência. A data certa importa porque a confirmação da sessão sai 2 horas depois do horário.

O prazo de 24 horas continua contando até o toque no aviso. Depois do toque, se até a data do horário reservado não houver data da primeira sessão registrada, a pendência vai para a coordenadora e o supervisor; sem data registrada, a confirmação da sessão usa o horário reservado. Nos outros modelos da equipe, a pendência se fecha sozinha quando a resposta já resolve (confirmação da sessão, pagamento que cai), e o chamado para a coordenadora já é, ele mesmo, uma pendência.

## Descartado em 13 de dezembro: lista longa de horários

A primeira proposta (até 9 horários numa lista, com "Nenhum desses dá") foi trocada a pedido do Alan: perguntar antes quando a pessoa tem disponibilidade, conversando, e só então mostrar uma lista bem curta, já curada.

## Aprovado em 13 de dezembro: disponibilidade e lista curta

Alan: a lista mostra só o horário, sem o nome de quem atende (o nome aparece na mensagem do horário, depois da escolha), e deixa claro que, se nenhum der, a Sofia busca outras opções.

1. Pergunta, logo depois dos dados que faltam (texto fixo):

   > Agora vamos achar o seu horário. Em que dias e períodos costuma ficar melhor pra você? Por exemplo: "terça ou quinta, à noite".

   Se a descoberta anotou uma condição de horário, o modelo parte dela ("Você comentou que à noite fica melhor. Quais dias da semana?"). Se a resposta vier vaga, o modelo faz uma pergunta a mais, no máximo.

2. Lista curta (texto fixo, com até 3 horários):

   > Achei estes horários pra você:
   > 1. Quarta, 15h, a partir de 16/12
   > 2. Quinta, 19h, a partir de 17/12
   > 3. Sábado, 10h, a partir de 19/12
   >
   > Se nenhum der, é só me falar, que eu busco outras opções.

   Botões: um por horário ([Quarta, 15h] [Quinta, 19h] [Sábado, 10h]); com menos horários, menos botões. Sem o nome do terapeuta, a lista nunca mostra duas opções no mesmo dia e horário. Entre elas, a Sofia escolhe nesta ordem (Alan, 13 de dezembro): restrições fortes (`obrigatorio` da descoberta, como "não quero ser atendida por homem"), que na prática já tiram quem não cumpre; restrições fracas (`preferencias`, como "queria alguém da psicanálise"); disponibilidade do terapeuta (distribuir os casos, sem lotar uns e deixar outros quase sem caso); e a impressão que a Sofia teve na descoberta. Confirmado em 13 de dezembro: a mesma ordem escolhe os 3 horários da lista. As tags do Hamilton (arquitetura, seção 3.4) operam os critérios: Homem / Mulher, Abordagem, Atende presencial, Atende na Clínica Allos e Não atende X nas restrições; Prioridade e Poucos horários na disponibilidade.

3. Se nenhum servir, a Sofia busca de novo, em até 3 rodadas de horário no total (Alan, 13 de dezembro). Se ainda assim nada bater, ela chama a coordenadora, que resolve. Texto aprovado em 13 de dezembro:

   > Vou chamar a coordenadora da clínica pra encontrar um horário pra você. Ela fala com você por aqui mesmo.

   Sem o nome da coordenadora, que não chega ao paciente (arquitetura, seção 3.2; Alan, 14 de dezembro).

   Vira pendência da coordenadora no Hamilton.

Por que: depois do pagamento, uma pergunta a mais custa pouco; perguntar antes faz a lista acertar, em vez de mostrar muitos horários que podem não servir; e mantém o tom de conversa da descoberta, que não fala de horário. Do desenho anterior ficam o toque único (botões, e não lista que precisa abrir) e o "a partir de".

## Aprovado em 13 de dezembro: pagou e não terminou

Alan: cuidado para não repetir "o seu pagamento caiu" para a mesma pessoa. Aprovado em 13 de dezembro: a confirmação do pagamento é dita uma vez, na primeira frase do passo de dados ("Recebi o seu pagamento. Agora só faltam uns dados, e aí a gente acha o seu horário."; sem o contrato, que saiu com a LGPD), e os lembretes ficam sem ela, abrindo com "Oi, {{nome}}! Falta só…".

Um lembrete só, no horário da segunda retomada (23 horas depois da última mensagem; entre 22h e 6h, às 18h), para quem pagou e parou nos dados ou no horário. Ele repete o que ficou pendente, com os botões. Sem resposta, vira pendência da coordenadora (arquitetura, seção 3.1). É o único caso em que a Sofia insiste, porque a pessoa já pagou.

1. Parou nos dados:

   > Oi, {{nome}}! Falta só conferir os seus dados pra gente achar o seu horário.

   Em seguida, o resumo dos dados de novo, com [Tudo certo] [Corrigir].

2. Parou na pergunta de disponibilidade:

   > Oi, {{nome}}! Falta só achar o seu horário: em que dias e períodos costuma ficar melhor pra você?

3. Parou na lista curta:

   > Oi, {{nome}}! Falta só escolher o horário:

   Em seguida, a mesma lista, com os botões e o "Se nenhum der, é só me falar, que eu busco outras opções". Se algum horário da lista tiver sido ocupado nesse meio-tempo, ele sai.

## Para ver depois

- Linha sobre ponto de exclamação no prompt da voz ("no máximo um por mensagem, e só em cumprimento, agradecimento, despedida ou boa notícia"): Alan vê com calma em outro momento; não alterar a voz por enquanto.
