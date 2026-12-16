# Sofia · registro das decisões

O caminho até a Sofia nova: o que foi decidido, quando e por quê, as versões recusadas e as opções descartadas. As especificações, os prompts e os textos descrevem a Sofia como ela vai ser; este registro serve para quem quiser mudar algo depois e precisar saber por que está assim. As decisões são do Alan, na conversa de refação de dezembro de 2026, salvo indicação. O histórico completo, com os arquivos de trabalho como estavam no fim da revisão, está em `arquivos-de-trabalho/`.

---

## 1. As decisões, por tema

**Desenho**

- **Fluxos acopláveis** (14/12, "fundamental"): a arquitetura precisa permitir acoplar fluxos novos com facilidade. Fluxo é um serviço da Allos; hoje são dois, terapia e avaliação neuropsicológica. Venda, paciente em atendimento, equipe, acompanhamento e cobrança são partes da terapia, para não se confundirem com a cobrança de alunos da pós ou o acompanhamento da venda de supervisão. Mecanismos no núcleo, com nome neutro.
- **Pacote final montado na própria conversa** (14/12, "jeito 1"): os arquivos separados por quem lê (prompts, Fatos, textos fixos, especificação, registro), com os textos aprovados palavra por palavra e sem decisão nova na montagem.
- **Neuro com fluxo próprio** (14/12): o fluxo de hoje, que funciona, escrito na especificação. Na primeira rodada da refação, a neuro tinha sido fundida, por engano, com os pedidos de quem não procura atendimento.
- **Princípios da refação** (14/12): o que funciona na Sofia de hoje fica até uma decisão tirar; instrução ambígua vira pergunta antes de virar mudança. Cada risco é pesado contra a fricção que cria: pergunta antes de cobrar é fricção problemática, e blindar caso improvável é paranoia que não compensa.
- **Nada entra "por causa da lei" se a lei não exige** (LGPD, 14/12).

**Venda e preço**

- Sem primeira sessão gratuita: a pessoa paga antes de marcar, na ordem pagamento, dados que faltam, horário.
- Duas clínicas: Clínica Allos, R$ 500, e clínica-escola, R$ 250. Critério da Clínica Allos conferido em 14/12: as três formas em que ele aparece nos textos (pelos pacientes; pelos supervisores e pelos pacientes; quem acumulou avaliações) são verdadeiras e dizem a mesma coisa com mais ou menos detalhe; ficam.
- Faixas: R$ 200, R$ 150 e até R$ 100. O R$ 150 entrou no lugar do R$ 160 em 13/12, porque múltiplos de 50 são mais fáceis de entender. A vaga sai das tags do Hamilton, sem consultar a supervisora (13/12).
- Fila das faixas (14/12): o `vaga_aberta` só sai quando os casos livres cobrem a fila inteira; enquanto houver fila, quem chega entra nela; reservas abertas descontam dos casos livres.
- Sem conferência de horário antes de cobrar (13/12; recusada, abaixo).
- Quem só pode começar mais tarde, antes de pagar (14/12, opção A): não paga agora; a Sofia combina o dia de chamá-la, perto da data.
- Quem pagou e só depois diz que começa mais tarde (14/12): o mês conta a partir da primeira sessão; a Sofia chama uma semana antes da data e só então mostra os horários, sem prender o horário de ninguém (opção B da revisão). Na primeira rodada, a regra do primeiro mês tinha sido aplicada para todo mundo, por engano.
- O valor que a pessoa viu vale por 60 dias; contestação vai para a coordenadora (14/12).
- "Conversa", para o pitch e os argumentos, é a venda aberta de uma pessoa, que recomeça depois de um fechamento dos 60 dias (14/12).

**Identificação e reconhecimento** (14/12)

- Idade antes de cobrar só quando a terapia é para outra pessoa; para si, nos dados, depois do pagamento.
- Número já cadastrado: a Sofia retoma direto, pelo nome da ficha, sem confirmação.
- Deficiência: a Sofia não pergunta; quem resolve e adapta é o terapeuta.
- Estágio, parceria, fornecedor e imprensa: só levar ao lugar certo; a equipe detalha os destinos depois.

**Marcação** (13/12)

- Saída escolhida: horário reservado, com o contato da pessoa passado ao terapeuta, que a chama e confirma; já conversada com a equipe. As outras duas saídas estão abaixo, em "Opções descartadas".
- Antes da lista, a pergunta de disponibilidade; lista curta, até 3 horários, sem o nome de quem atende.
- Ordem da escolha: restrições fortes, restrições fracas, disponibilidade do terapeuta e impressão da descoberta. A mesma ordem escolhe os 3 horários da lista.
- Até 3 rodadas de horário; depois, a coordenadora, que sempre dá um jeito.
- O terapeuta tem 24 horas para interagir com a notificação; sem isso, a pendência vai para a coordenadora e o supervisor.
- Toda mensagem que pede ação à equipe cria uma pendência no Hamilton, resolvida no Hamilton ou contando à Sofia (os dois caminhos existem no sistema completo).
- Remarcar se combina direto com o terapeuta; a coordenadora só entra se a pessoa não conseguir falar com ele (14/12). Sai a frase "Quem disse que é urgente vê primeiro os horários mais próximos" (14/12).
- Troca de terapeuta de quem paga faixa: entre os terapeutas com as tags da faixa; sem nenhum, a coordenadora (14/12).

**Hamilton** (13/12)

- Tags: Homem / Mulher, Abordagem, Atende presencial, Atende na Clínica Allos, Não atende X, Poucos horários (acima de 75% dos casos combinados), Prioridade (abaixo de 50%) e Novato (manual). Troca manual com sinal e sem prazo. Explicação de cada tag ao passar o mouse.

**Pagamento e mensalidades**

- Asaas para Pix e cartão; Pix Automático oferecido primeiro.
- Comprovante (14/12): a Sofia confere no Asaas; se o pagamento não aparecer em 15 minutos, a coordenadora recebe o arquivo.
- Vencimento: o dia do primeiro pagamento; a exceção é quem pagou e só pode começar mais adiante (14/12).
- Mensalidade em aberto (14/12): o clínico combina com a pessoa, na primeira sessão, o que acontece e depois de quanto tempo, como as faltas, porque dinheiro é questão clínica.
- Sem aviso de atraso ao paciente.

**Acompanhamento** (14/12)

- Contato dos 60 dias de quem ainda espera para começar: 60 dias depois da primeira sessão, ou 60 dias depois de sair da fila sem começar.
- Pós-sessão de adulto marcado por outro adulto, quando o terapeuta chama o próprio paciente: o contato é com o paciente.

**LGPD** (13 e 14/12, conversa própria; resultado em `nucleo/lgpd.md`)

- Base na tutela da saúde, sem consentimento; OpenAI com residência na Europa e servidor em Frankfurt; CPF só no checkout do Asaas; sem contrato e sem página de termos; aviso de IA sem a frase da OpenAI; garantia na primeira bolha do pagamento; encarregado de dados: Victor Abdallah Rogana.

**Fatos** (13 e 14/12)

- O fato 4 diz "associação sem fins lucrativos" e nomeia o RAMA; a Casa Emanuel espera a autorização dela. O fato 10 ganhou que todos os que atendem, inclusive professores e supervisores, passaram pela mesma seleção. O fato 13 foi reescrito, para não ser lido como a clínica atendendo a equipe. O fato 22 (gravar as sessões) saiu: fica a cargo de cada terapeuta e não é assunto da Sofia; o número fica vago. O 23 ganhou o encontro de apresentação da neuro; o 24, por que a mensalidade é mensal; o 32, sobre o horário, entrou em 13/12, com "a equipe é grande" acrescentado em 14/12. Reembolso por convênio continua "não há": a Allos nunca combinou nada com plano de saúde.

**Textos** (13 e 14/12)

- Pagamento: a garantia está na bolha 1 (pela LGPD), e a bolha 2 começa em "Como prefere pagar?"; o travessão vale só nesse texto. Dados: "Recebi o seu pagamento. Agora só faltam uns dados, e aí a gente acha o seu horário." Aviso ao supervisor e à coordenadora: "{{Ontem}}", escrito pelo código.
- "Na sua região" virou "olhando o seu DDD": a Sofia não sabe onde a pessoa mora, só vê o DDD.
- Cuidado com "!" desnecessário; não repetir "o seu pagamento caiu"; reserva da vaga dita uma vez.

**Depois da entrega do pacote** (14/12)

- **Comprovante que não aparece no Asaas não trava a conversa.** A Sofia avisa que o pagamento ainda não apareceu e que, se não aparecer logo, a coordenadora confere e fala com a pessoa; a venda segue para os dados e o horário. A coordenadora tem até a primeira sessão para conferir. Antes, a conversa esperava a conferência.
- **Sem texto próprio para exceção rara** quando o modelo resolve bem, e versão de texto por regra (o mesmo texto aprovado sem um trecho) em vez de texto novo. Saíram: o texto para quando nenhum lugar da faixa de até R$ 100 atende a idade do paciente (o modelo diz em uma frase e chama a coordenadora); a abertura dos dados e o aviso ao terapeuta próprios do projeto pago pelo parceiro (os aprovados, sem o trecho do pagamento).
- **Parceiros como terceiro fluxo:** prefeituras e empresas ganham pipeline próprio, para cada parceiro novo ser só uma ficha que a equipe descreve; o fluxo usa as etapas da terapia a partir da descoberta. Todo parceiro é clínica-escola, e nenhuma outra opção é comentada. Não existe pitch, downsell nem indicação de outro lugar para parcerias: a instituição confiou na Allos. Quem não consegue pagar a parte dela é desligado do benefício.
- **Relatório obrigatório para todo parceiro,** padrão e sem dado sensível, tirado sobretudo do contato depois da primeira sessão e do de 60 dias (exemplos do Alan: NPS, antes e depois, tempo até a primeira sessão). O parceiro sabe quantos fazem terapia, nunca quem. A informação de quem vê os dados, na página de detalhes, vale para a terapia. Estrutura mínima no pacote, a revisar pela equipe.
- **Texto do comprovante aprovado,** sem o "logo".
- **Descoberta sempre para quem vem por parceiro:** o relatório faz parte do combinado com o parceiro, então a conversa inicial vira padrão, sem [Só pelo horário], com um aviso próprio que a explica como parte da parceria e deixa claro que nenhum dado sensível ou individual vai para o parceiro. O que contar continua sendo escolha da pessoa, como promete a página de detalhes; quem não quer falar segue no atendimento e fica fora só da média do antes e depois.
- **Fluxos independentes** (Alan, 14/12): um fluxo novo nunca muda os que existem, a não ser com aprovação explícita; se mudasse, não haveria por que dividir a arquitetura. O que um fluxo usa de outro, usa como está, e as diferenças ficam nele. A terapia voltou ao aprovado, sem nenhuma menção a parceiros, e a página de detalhes da terapia também.
- **NPS só para quem vem por parceiro,** a princípio no contato depois da primeira sessão, como passo do fluxo de parceiros. A escala de 1 a 10 (a lista do WhatsApp tem no máximo 10 opções) é proposta de Claude e vai para a revisão da equipe.
- **Conferência detalhada do que o fluxo de parceiros usa da terapia** (pedido do Alan): o resultado está na especificação de parceiros, seção 3. Decisões de Claude nela, que o Alan achou razoáveis e passou para a equipe revisar (`o-que-falta.md`, seção 3): o vínculo confirmado faz o papel do pagamento quando o parceiro paga tudo (marcação, lembrete e pendência de quem parou nos dados ou no horário); aviso próprio ao terapeuta (`paciente_novo_parceiro`), porque ele precisa saber que a pessoa vem pelo parceiro e quem paga; contato depois da primeira sessão sem "com o pagamento" para quem não pagou nada (`pos_primeira_sessao_parceiro`); página de detalhes própria, porque a da terapia promete indicação fora da Allos e o botão "Só pelo horário", e não diz o que o parceiro fica sabendo.
- **Rede Cidadã:** pelo Alan, não existe mais; não ganha ficha (a equipe confirma).

---

## 2. Versões recusadas e opções descartadas

### Marcação: as três saídas avaliadas (13/12)

- **Marcação em cima da hora** (decidido em 13 de dezembro: horário reservado, com o contato da pessoa passado ao terapeuta, que a chama e confirma; sem interação dele com a notificação em 24 horas, a pendência vai para a coordenadora e o supervisor; ver seção 1, Marcação). A marcação automática já deu problema: um terapeuta com a sexta à tarde livre no Hamilton recebeu, na quinta, paciente para o dia seguinte, quando já tinha outro compromisso. Horário livre na agenda não garante que ele ainda esteja livre quando a sessão é próxima. Uma de três saídas entra antes da marcação automática:
  - **Semana de folga.** A lista da etapa 11 só mostra horários a partir de 7 dias depois da marcação. Não depende de ninguém responder. A primeira sessão fica sempre a uma semana ou mais, inclusive para quem disse que é urgente.
  - **Confirmação do terapeuta.** Depois que a pessoa escolhe, a Sofia pergunta ao terapeuta se o horário continua livre e só confirma à pessoa depois do sim. Permite horários próximos, mas a pessoa espera a resposta. Pede prazo de resposta, o que fazer se o terapeuta não responder ou disser não, e um caminho para falar com ele fora da janela de 24 h (modelo da Meta ou o mecanismo de pendências, seção 3.1).
  - **Horário a princípio, com o contato do terapeuta.** A Sofia diz que o terapeuta, a princípio, tem aquele horário livre e manda o contato dele para os dois combinarem. É a mais próxima do que se faz hoje, em que o terapeuta chama o paciente para se apresentar, e permite horários próximos sem a pessoa esperar uma resposta do sistema. Pede quatro coisas: um texto que deixe claro que o horário ainda será confirmado, porque a pessoa já pagou; o horário reservado no Hamilton até os dois fecharem, e atualizado se mudar; um caminho para quando não fecharem (outro horário, outro terapeuta ou a devolução); e a autorização de cada terapeuta para repassar o número dele, que é dado pessoal (LGPD), ou um número profissional.
  - A escolha mexe em três pontos já escritos: a regra de urgência (seção 3.1, Marcação), a conferência de horário antes de cobrar (que saiu: seção 3.1) e o que a decisão pode dizer sobre quando a pessoa começa.
  - Jurídico: nas duas primeiras saídas, a Sofia só confirma à pessoa um horário garantido; na terceira, a escolhida, o texto diz com clareza que o horário ainda será confirmado. Como a Sofia passa o contato da pessoa ao terapeuta, e não o dele à pessoa, não é preciso a autorização do terapeuta para repassar o número dele; a mensagem avisa a pessoa de que o contato dela vai para o terapeuta. Horário prometido como certo e depois desmarcado é oferta descumprida (CDC, art. 30 e 35), e a pessoa já pagou.

### Conferência de horário antes de cobrar: saiu (13/12)

- **Sai · Conferência de horário antes de cobrar** (Alan, 13 de dezembro). A pessoa sempre paga e vê o horário depois. A Allos mantém uma sobra razoável de terapeutas e, em três anos, nunca teve falta de horário: com atendimento online e sem restrições demais, praticamente sempre há um horário que bate. O presencial longe da sede se resolve antes, nas objeções; em BH, o presencial tem poucas vagas (fato 17), e a coordenadora cuida do caso raro. No caso raro em que nada bate depois de 3 rodadas de horário, a Sofia chama a coordenadora, que dá um jeito, como sempre deu. Um aviso antes do pagamento seria impreciso, porque a pessoa só fala de horário depois de pagar, e criaria atrito à toa.

### Recusado em 13 de dezembro: aviso de falta de horário compatível antes de cobrar

A proposta (avisar antes do pagamento, com [Rever condições] [Me chama depois] [Opções fora da Allos]) foi recusada pelo Alan e saiu da arquitetura, junto com a conferência de horário antes de cobrar. Motivos dele: a pessoa só fala de horário depois de pagar, então o aviso seria impreciso; a Allos mantém sobra de terapeutas e nunca teve falta de horário em três anos; com online e sem restrições demais, praticamente sempre bate; o caso raro vai para a coordenadora, que sempre dá um jeito. O aviso era preguiçoso e criava atrito à toa. Ver `sofia-horario-v1.md` para o caminho que ficou.

### Descartado em 13 de dezembro: lista longa de horários

A primeira proposta (até 9 horários numa lista, com "Nenhum desses dá") foi trocada a pedido do Alan: perguntar antes quando a pessoa tem disponibilidade, conversando, e só então mostrar uma lista bem curta, já curada.

### Modelos para a equipe que saíram

- **Sai · Mensalidade paga:** o Hamilton mostra quem pagou, e o aviso de mensalidade em aberto pede para conferir lá antes de falar com o paciente.
- **Sai · Vínculo encerrado:** na devolução e na troca, a coordenadora já está no caso e avisa o terapeuta; é notícia que fica melhor dada por uma pessoa.

### Prazo na troca manual de tag: descartado (13/12)

**Sem prazo na troca manual** (Alan): o sinal já lembra que a troca é temporária, e um gatilho automático para terminá-la daria confusão. A proposta de prazo opcional foi descartada.

### Contrato terapêutico: saiu (LGPD, 14/12)

- **Contrato terapêutico: sai** (resultado da LGPD, 14 de dezembro). Não há contrato nem página de termos: antes de cobrar, a Sofia já diz o preço, que é mensal e que a primeira mensalidade é devolvida se a pessoa não gostar; faltas, como parar e o jeito de trabalhar ficam com o clínico, na primeira sessão.

### Lista de fora e faixas: versões anteriores

As versões anteriores da lista de fora da Allos (com IPq e PROVE, que saíram) e o registro das decisões das faixas estão em `arquivos-de-trabalho/sofia-lista-de-fora-v2.md`, `sofia-lista-de-fora-candidatos.md` e `sofia-faixas-v2.md`.

---

## 3. Por que os textos e as regras são assim

### Pagamento

**Por que assim:**

- A garantia volta na hora de pagar, que é quando pesa pagar antes de conhecer o terapeuta.
- O Pix Automático vem explicado porque é novo. A autorização se cancela pelo app do banco, a qualquer momento, sem falar com quem cobra (Serasa; TecMundo).
- A primeira bolha já diz o que vem depois, para o pagamento não parecer o fim da conversa.
- Se o Pix Automático não estiver liberado na conta da Allos (seção 3.6, Conferir), o botão e a explicação saem.

### Decidido em 13 de dezembro (varredura do "já falou, tá falado")

1. Não adotado: a frase da reserva continua na bolha 1 também para quem vem do `vaga_aberta` (Alan: não precisa tirar).
2. Aprovado: no prompt da voz, nos limites gerais, a linha das objeções passa a valer para tudo e cobre o prazo real: "Você não pressiona: não inventa urgência nem escassez, e um prazo que um texto fixo já deu você só repete se a pessoa perguntar."

### Horário

**Decidido em 13 de dezembro.**

Saída C para a marcação, na variante do Alan, já conversada com a equipe: o horário escolhido fica reservado, a Sofia passa o contato da pessoa para o terapeuta, e ele a chama para se apresentar e confirmar. Se não der para começar já na primeira data (por exemplo, marcação na terça para a quarta), os dois combinam. A qualidade da escrita é o que mais importa aqui.

- "Reservei" e "tem livre na agenda" deixam o horário praticamente marcado e dizem de onde ele veio.
- "Confirmar com você" e a última frase deixam o terapeuta livre para decidir sobre a primeira data, que é onde mora o problema, sem soar como falha.
- "Pelo número dela" prepara a pessoa para atender um número que ela não conhece.
- Jurídico: a pessoa já pagou, e a mensagem não promete o horário como certo.

**Exclamação:** o "Pronto, {{nome}}!" saiu (Alan: cuidado com "!" desnecessário); "Pronto" também afirmava mais certeza do que há antes da confirmação.

Por que perguntar: a descoberta registra se o paciente sabe e topa, mas quem vai só pelo horário pula a descoberta; e um terapeuta ligar de surpresa para alguém que nem sabe da terapia pode constranger essa pessoa e expor quem marcou. Quem marcou sabe melhor qual caminho funciona.

Por que: depois do pagamento, uma pergunta a mais custa pouco; perguntar antes faz a lista acertar, em vez de mostrar muitos horários que podem não servir; e mantém o tom de conversa da descoberta, que não fala de horário. Do desenho anterior ficam o toque único (botões, e não lista que precisa abrir) e o "a partir de".

### Lembrete das objeções

**Por que este formato.** O lembrete sai perto do fim da janela de 24 h, e qualquer toque a reabre; por isso todos os botões levam a pessoa adiante, e não há [Me chama depois]: quem precisar de tempo escreve, e a Sofia marca o dia. Com a negociação em andamento, propor o próximo passo concreto rende mais do que um pedido aberto ou uma pergunta de interesse (Gong, e-mails de venda: 37%, 32% e 25% de sucesso). Perguntar pelo objetivo da pessoa, começar terapia, aumenta um pouco a chance de ela fazer (Wood e colegas, 2016, meta-análise com 116 testes, d = 0,24). A garantia e a ajuda para achar outro lugar vêm da segunda retomada, para o lembrete não ficar mais fraco que ela num momento igual.

### Mensalidades: por que o Asaas, e não o extrato

| | Extrato toda semana | Aviso do Asaas |
|---|---|---|
| Como | a coordenadora baixa o extrato e envia; a IA confere cada pagamento contra o cadastro | o Asaas avisa o sistema a cada pagamento, vencimento ou cartão recusado |
| Primeira mensalidade, durante a venda | não resolve: precisa do Asaas de qualquer jeito | resolve |
| Trabalho da equipe | toda semana | nenhum |
| Quando o atraso aparece | até uma semana depois | no dia |
| Como se sabe quem pagou | pelo nome de quem fez o Pix, que pode ser a mãe, o marido, uma empresa | cada código de Pix pertence à cobrança de um paciente |
| Se a coordenadora estiver de férias | a conferência para | segue igual |
| Tarifa por Pix | a da chave (depende de onde ela está) | R$ 1,99 |

**Quanto custa a tarifa** (tabela padrão do Asaas)

| Mensalidade | Pix | Cartão |
|---|---|---|
| R$ 500 | R$ 1,99 (0,4%) | R$ 15,44 (3,1%) |
| R$ 250 | R$ 1,99 (0,8%) | R$ 7,97 (3,2%) |
| R$ 200 | R$ 1,99 (1,0%) | R$ 6,47 (3,2%) |
| R$ 150 | R$ 1,99 (1,3%) | R$ 4,98 (3,3%) |

Com 50, 100 ou 200 pacientes pagando no Pix: R$ 99,50, R$ 199 ou R$ 398 por mês.

---

## 4. O que foi aplicado no passo 0

- **Muda · Fatos da Allos** (aplicado no passo 0). O fato 4 ganha os projetos sociais com nome: o RAMA, projeto da Allos que apoia mães atípicas na favela da Maré, e o trabalho com pessoas em situação de rua na Casa Emanuel, inspirado em Nise da Silveira (Alan, 13 de dezembro). Os argumentos 24 e 34 nomeiam um projeto cada. Entra o fato 32, sobre o horário (Alan, 13 de dezembro, com "a equipe é grande" acrescentado em 14 de dezembro). Em 14 de dezembro, o fato 22 saiu (gravar as sessões fica a cargo de cada terapeuta e não é assunto da Sofia); o 23 ganhou o encontro de apresentação da neuro; o 4 passou a dizer "associação sem fins lucrativos" e deixou a Casa Emanuel para depois da autorização; o 13 foi reescrito, para não ser lido como a clínica atendendo a equipe; e o 24 ganhou por que a mensalidade é mensal (da base de hoje).

- **Muda · Faixas** (aplicado no passo 0). O R$ 160 virou R$ 150 na pergunta e nos botões das faixas (`sofia-textos-preco-e-decisao.md`, seção 6) e nas tags da especificação dos contatos (seção 7); e os textos depois de cada faixa, de `sofia-faixas-v2.md`, entraram na seção 6 dos textos de preço.

- **Muda · Objeções** (`sofia-objecoes.md`, aplicado no passo 0). Na linha "Horário e presencial", sai "Não prometa disponibilidade" (Alan, 13 de dezembro), entra o fato 32 nos Fatos, e a linha passa a mandar registrar a condição, dizer que o horário se acerta logo depois do pagamento e tranquilizar a pessoa: a equipe é grande, e é fácil achar um que sirva (Alan, 14 de dezembro). Entra a seção "Quando ela só pode começar mais tarde" (Alan, 14 de dezembro; etapa 9). Ganha `indicar_fora`, com o motivo (presencial ou plano), e os textos do encaminhamento que não é pelo preço (seção 1).

---

## 5. Rodadas de decisão de 14 de dezembro

Como foram registradas na conferência do passo 0 (`arquivos-de-trabalho/passo0-conferencia.md`).

### Decisões do Alan (14/12)

1. **Nome da coordenadora:** A. O texto de quando nada bate depois de três rodadas fica sem o nome: "Vou chamar a coordenadora da clínica pra encontrar um horário pra você. Ela fala com você por aqui mesmo." Aplicado em `sofia-horario-v1.md`.
2. **Horário em qualquer momento:** a Sofia escuta, registra, diz que daqui a pouco trata disso e tranquiliza a pessoa (a equipe é grande, e é fácil achar horário). Pode prometer que vai ter horário; o que não pode é ficar receosa por causa do CDC. Aplicado, com fraseamento a aprovar, na descoberta ("Restrições práticas"), nas objeções ("Horário e presencial"), no fato 32 ("A equipe é grande") e na voz (arquitetura, seção 3.3).
4. **Botão [Chamar {{paciente}}]:** primeiro nome; acima de 20 caracteres, [Chamar direto]. Aplicado.
6. **Fechamento dos 60 dias pelo modelo sem "fora da Allos":** aprovado.
9. **Papéis da equipe:** aprovado.

### Decisões do Alan (14/12, segunda rodada)

2. **Horário:** fraseamento aprovado como está.
3. **Pedido de opções fora por escrito:** aprovado. Quem escreve pedindo opções fora sem dizer o motivo recebe a mesma pergunta do botão (`como_botao` com "Opções fora da Allos"); "não consigo pagar" continua no caminho do valor. Aplicado no prompt das objeções, nos textos de preço (seção 6) e na arquitetura (etapa 8). A regra da versão sem a frase do trabalho passou a ser geral: sai sem ela quando a mensagem anterior da Sofia acabou de dizer a mesma ideia.
5. **Seção "Quando ela pede ajuda para escolher":** fica.
7. **Linha dos limites da descoberta:** fica; o resultado da conversa da LGPD chega em seguida.
8. **Contatos ativos:** aprovado, sem a linguagem restritiva. Arquitetura: "Os de acompanhamento são três: ... A Sofia também puxa conversa quando ...". Especificação: diz por que não há contato depois de troca de terapeuta (não mandar mensagens demais) e termina em "Em qualquer momento, ela responde a quem a procura."
10. **Textos da faixa de até R$ 100:** sem veto.

### Decidido em 14 de dezembro (duas rodadas)

1. **Idade.** Antes de cobrar, só quando a terapia é para outra pessoa (a idade dela), porque criança com menos de 11 anos vai para a coordenadora antes de qualquer cobrança. Para quem procura para si, a idade entra nos dados, depois do pagamento: antes, é fricção. Menor que procura para si é tratado quando aparece na conversa; se só aparecer nos dados, os dados e o contrato passam a ser do responsável. Arquitetura, etapas 2 e 10; descoberta.
2. **Quem só pode começar mais tarde: A.** Não paga agora (pagaria muito antes de começar); a Sofia combina o dia de chamá-la, perto da data, e no dia segue do que viria depois da escolha (pagamento ou, no R$ 200 e no R$ 150, a conferência da vaga). Arquitetura, etapa 9 e voz; descoberta; objeções; textos de preço e decisão, seção 5; pagamento.
3. **Quem paga e só depois diz que só pode começar mais adiante:** o primeiro mês dessa pessoa conta a partir do dia em que a terapia começa (no lugar da chamada à coordenadora). Só para esse caso: na primeira rodada, apliquei para todo mundo, e o Alan corrigiu (dá confusão). Para os outros, o vencimento continua sendo o dia do primeiro pagamento. A equipe confere se o Pix Automático aceita mudar a data depois de autorizado. Arquitetura, etapa 11 e seções 3.4 e 4.
4. **Comprovante.** Com cobrança aberta, a Sofia confere no Asaas; se não aparecer em 15 minutos, a coordenadora recebe o arquivo (pagamento fora do link, como na chave antiga); os outros arquivos vão para a coordenadora. Arquitetura, seção 3.1.
5. **Número já cadastrado.** A Sofia retoma direto, pelo nome da ficha, sem confirmação; com mais de uma ficha no número, pergunta qual das pessoas está escrevendo. Alan: blindar o caso de alguém mexendo no celular da pessoa é paranoia que não compensa a fricção. Arquitetura, seção 3.1.
6. **Deficiência.** A Sofia não pergunta; quem resolve e adapta é o terapeuta. Se a pessoa contar, a Sofia acolhe, diz que quem atende adapta com ela e que vale contar ao terapeuta no primeiro contato, porque ele não recebe o que ela conta à Sofia. Arquitetura, voz.
7. **Neuro: fluxo próprio, o de hoje, que funciona.** Na primeira rodada, a neuro foi fundida, por engano, com os pedidos de quem não procura atendimento; voltou inteira, escrita na arquitetura (seção 2.2), com `neuro_reuniao`. Estágio, parceria, fornecedor e imprensa seguem com destino configurado no painel e a coordenadora como padrão (`nao_e_paciente`).
8. **Fluxos acopláveis (fundamental).** A arquitetura precisa permitir acoplar fluxos novos com facilidade. Fluxo é um serviço: hoje, terapia e neuro; venda, paciente, equipe, acompanhamento e cobrança são partes da terapia (o Alan corrigiu a primeira lista, que tratava essas partes como fluxos). Registrado na seção 1 da arquitetura; o desenho é o primeiro ponto do planejamento do pacote final.

### Decidido em 14 de dezembro, depois da revisão minuciosa

Decisões do relatório `passo0-revisao.md`. O Alan respondeu 1, 3, 4, 5, 7, 9, 10, 12 e 14 e deixou o resto comigo ("faça tudo o que precisa no passo 0"); nesses, valeu a minha recomendação.

1. Fila do R$ 200 e do R$ 150: o `vaga_aberta` só sai quando os casos livres cobrem a fila inteira; enquanto houver fila, quem chega entra nela; reservas abertas descontam dos casos livres.
2. Contato dos 60 dias de quem ainda espera para começar: sai 60 dias depois da primeira sessão, ou 60 dias depois de sair da fila sem começar.
3. Quem pagou e só começa daqui a meses (B): a Sofia chama uma semana antes da data e só então mostra os horários.
4. Frases: a bolha 2 do pagamento começa em "Como prefere pagar?"; a primeira frase dos dados fica "Recebi o seu pagamento. Agora só faltam uns dados, e aí a gente acha o seu horário."; o lembrete ao terapeuta usa {{Ontem}}.
5. Mensalidade em aberto: o clínico combina com a pessoa na primeira sessão.
6. Remarcar: direto com o terapeuta; a coordenadora só se a pessoa não conseguir falar com ele.
7. O valor visto vale por 60 dias; contestação vai para a coordenadora.
8. Sai a frase da urgência na marcação.
9. Reembolso por convênio: continua "não há"; a Allos nunca combinou nada com plano.
10. Todos os que atendem passaram pela mesma seleção (fato 10).
11. Pós-sessão de adulto marcado por outro adulto, quando o terapeuta chama o paciente: o contato é com o paciente.
12. Troca de terapeuta de quem paga faixa: entre os terapeutas com as tags da faixa; sem nenhum, a coordenadora.
13. "Conversa", para o pitch e os argumentos: a venda aberta de uma pessoa, que recomeça depois de um fechamento dos 60 dias.
14. Critério da Clínica Allos: conferido e mantido. As três formas são verdadeiras e dizem a mesma coisa com mais ou menos detalhe: a entrada depende das avaliações dos supervisores e dos pacientes, e os textos para o paciente falam dos pacientes, o que é verdade e convence mais.

### Fatos que vieram só da base antiga: confirmados em 14 de dezembro

Todos confirmados (1, 2, 6, 16, 17, 18, 20, 21, 23 e 24, e o encontro de apresentação da neuro, que entrou no fato 23), menos o 22, que saiu: gravar as sessões fica a cargo de cada terapeuta e não é assunto da Sofia. O número 22 fica vago, para não mudar as referências aos outros fatos.
- **Apresentação:** fica a que o Alan escreveu no começo da refação, achada depois de aprovada a versão nova ("a minha é melhor"), com a frase sobre quem passa para a Clínica Allos e quem avalia, e a do Google. A missão e a bolsa dos alunos entraram nos fatos.
- **Escolha aprovada:** a do Alan, com a promessa atualizada ("minha tá boa").
- **Apresentação aprovada antes** (14/12), com o fato do Google, na versão nova, depois trocada pela do Alan. As duas respostas prontas das objeções que repetem parte dela (quem é mal avaliado sai; conta o desempenho, não o diploma) ficam (Alan: "são de boa").
- **Apresentação nas palavras do Alan** (14/12): a versão mostrada a ele como "a sua" tinha três trechos mexidos; voltaram às palavras dele. A frase sobre quem avalia e quem passa para a Clínica Allos, trazida da outra versão, espera o ok dele.
- **Sem preferência pela opção mais cara**, com todas as letras (pedido do Alan no começo da refação, achado na varredura): nas regras de voz da terapia.
- **Aprovados** (14/12, "aprovo tudo"): a frase da apresentação sobre quem avalia e quem passa para a Clínica Allos; o "Não entendi"; as opções para quem chega sem dizer o que procura.
- **Os argumentos do começo voltam** (14/12, "volta tudo"): supervisão, treino com pacientes simulados e a Allos como ICT, no banco, com os fatos 34 a 37; a bolsa espera o lugar da avaliação dos pacientes.
- **Argumentos e orientações do Alan entram sem nova aprovação** (14/12): o que ele fez e já aprovou vai direto para o pacote. Entraram: supervisão, treino com pacientes simulados e a Allos como ICT, no banco; a pergunta sobre a preocupação de quem decide junto, no prompt das objeções; a abertura do vínculo para quem já fez terapia e não deu certo; os vídeos na resposta sobre o online; o "pior caso" na devolução.
- **Bolsa sem frase** (14/12): não é necessária. A avaliação dos pacientes é a medida de antes e depois (as notas do começo e dos 60 dias).
- **Conferência das mudanças de 14/12** (detalhes na conferência, item 15): link próprio para ver as notas do Google; interruptor dos vídeos; abertura do vínculo só nas objeções, e troca "por outra pessoa da equipe"; o fato da bolsa saiu; os vídeos viraram o fato 37.
- **Respostas do Alan à conferência** (14/12): versão sem a playlist até ela existir (a mensagem das clínicas e a resposta sobre o online, sem a frase dos vídeos); as repetições entre a apresentação e os argumentos não são problema, e os argumentos da supervisão e da pesquisa voltaram ao texto anterior; o fato da bolsa sai ("pode tirar").
- **Voz, voz da terapia e crise escritas** (14/12, Alan: "resolve tudo"):
  - exclamação: no máximo uma por mensagem, e só em cumprimento, agradecimento, despedida ou boa notícia (fecha o que estava em aberto, a partir do "cuidado com '!' desnecessário");
  - a voz junta as regras de escrita da Sofia de hoje que corrigiram erros reais, os cinco erros que o revisor pegava e o que a refação decidiu sobre conversar (a escuta no que se faz com a resposta, a reação curta ou nenhuma, o teste da fórmula, nada se repete, coloquial sem erro, nada de "investimento", sem ressalva por medo);
  - crise: a Sofia não escreve a mensagem (vai `crise.pessoa`); até alguém assumir, se a pessoa escrever, ela só fica com a pessoa; quem toca em [Vou atender] recebe o número; os outros são avisados; sem toque em 10 minutos, o alerta sai de novo, uma vez;
  - pedido sobre dados pela ferramenta `registrar_pedido_dados`; o link da página de detalhes entra no prompt de voz por marcador, trocado na montagem.
- **Voz refeita por princípios** (14/12, Alan: "nada de colchão de retalhos"): seis princípios com as práticas como consequência; detalhes na conferência, item 17.
- **Neuro:** a equipe escreve o prompt e o texto do valor na implementação (Alan, 14/12).
- **Prompt das faixas escrito** (14/12): a faixa é a mais alta que a pessoa diz que cabe no mês (valor entre duas vai para a de baixo; por sessão, compara com o valor por sessão da pergunta); se cobre o valor normal, oferece a clínica-escola; quem, na vaga aberta, só pode começar mais adiante sai da fila, como em [Agora não dá], e a Sofia confere a vaga perto da data; depois das indicações de fora, se nenhum lugar serve e a Sofia não resolve, chama a coordenadora.
- **Prompt de pagamento, dados e horário escrito** (14/12): um prompt só para o que a pessoa escreve nessas três etapas, com a regra de sempre (resposta ao que estava pendente segue como o toque; outra coisa se responde e volta ao passo pendente). A Sofia não insiste antes do pagamento. A pergunta dos dias e períodos parte do que a descoberta anotou. Ferramentas novas, com nomes provisórios: `conferir_pagamento` (do núcleo), `registrar_dados`, `registrar_disponibilidade`; `oferecer_escolha` com o mesmo papel das faixas.
- **Prompt de pagamento, dados e horário vai até a primeira sessão** (14/12): cuida também de quem não foi chamada pelo terapeuta (coordenadora na hora) e de quem não conseguiu combinar com ele ou quer outra pessoa antes de começar (`iniciar_troca`). Remarcar se combina com o terapeuta.
- **Pedido de devolução em qualquer etapa depois do pagamento** (14/12): regra única na voz da terapia (sempre, assim que pede, sem perguntar o motivo e sem oferecer outra coisa no lugar), ferramenta `iniciar_devolucao`. A garantia é da primeira mensalidade; pedido de outra vai para a coordenadora.
- **Textos escritos, a aprovar** (14/12): `pagamento.recebido` (leva a frase aprovada da abertura dos dados, com [Vamos lá]); a segunda bolha de `dados.abertura` e o novo `dados.resumo`; `lembrete.geral` (o de hoje, sem a pergunta de interesse e sem os botões); `mensalidade.to_ciente`; `paciente.devolucao`; `transicao.migracao_asaas`.
- **Crise no imperativo da conversa** (14/12): os textos de crise passaram ao imperativo dos outros textos ("liga pro SAMU", "toca em Vou atender", "me conta aqui"), e as respostas a quem assume não dependem mais do nome.
- **Abordagens, modo paciente e modo equipe escritos** (14/12): no modo paciente, a Sofia resolve o prático (troca, segunda via, forma de pagar, valor, devolução) e passa o resto (parar, reclamar, nota fiscal, pagar menos ou mudar de clínica) à coordenadora; remarcar e dificuldade para pagar são com quem atende; nunca fala de pausar ou encerrar o atendimento por conta própria. No modo equipe, respostas às pendências, férias como hoje e o resto para a coordenadora; risco de paciente contado pela equipe vai para a coordenadora na hora.
- **Chamado para a coordenadora escrito, a aprovar** (14/12): "Oi, {{nome}}! Aqui é a Sofia, da Allos. {{quem}} {{motivo}}. A conversa está no painel.", com as frases de cada motivo.
- **Textos de hoje que ficam, reescritos, a aprovar** (14/12): áudio que não abriu, arquivo, mensagem sem texto, falha do modelo (para a pessoa e para a equipe), mensagem enquanto a conversa está com a coordenadora, volta da Sofia ("Aqui é a Sofia de novo, a assistente virtual da Allos."), botão do lembrete de agenda e reconhecimento pelo telefone, com a pergunta sobre o atendimento quando o número tem mais de uma ficha.
- **Pedido de devolução chama a coordenadora** (14/12, Alan: "Chamar a coordenadora"): sai a ferramenta própria; a Sofia chama a coordenadora com o motivo `devolucao`, sem perguntar o motivo, a pessoa recebe "Vou chamar a coordenadora da clínica, que faz a devolução e te manda o comprovante por aqui mesmo." e a coordenadora segue o protocolo.
- **Tudo o que Claude escreveu ou decidiu sem revisão do Alan fica para revisar na implementação** (14/12, Alan: "Você tá tomando muitas decisões de uma vez sem me dar contexto"): a lista, com o contexto de cada decisão, está no `o-que-falta.md`.
- **Guia visual para a equipe publicado** (14/12, Alan: antes do guia para a IA, no formato do slide para a Aura): um mapa com zoom, em 44 quadros (por que mudar, como funciona, a jornada etapa por etapa, depois da marcação, a equipe, cuidado e segurança, outros fluxos, antes de implementar). Os textos das mensagens são lidos do próprio pacote, e o que está a revisar na implementação aparece marcado.
- **Conferência antes do guia de implementação** (14/12, Alan: "confira tudo, especialmente a mensagem logo antes e logo depois de 'vai tocando'"; "não solucione problemas que não existem"): leitura do pacote inteiro, com atenção ao prompt das faixas e ao lote de pagamento, dados e horário, modos paciente e equipe, abordagens e textos novos, e uma revisão independente. Os ajustes, todos no que Claude escreveu sem revisão, estão no `o-que-falta.md` (itens 20 a 28): modelo próprio para o aviso de que alguém assumiu a crise; versão do valor para quem paga faixa; troca para o Asaas sem cobrança dupla para quem já paga no cartão; nome de quem tem o número no reconhecimento e a pergunta sem "cadastro"; ferramentas gerais do núcleo em toda chamada; sessão não resolvida chamando a coordenadora uma vez só, com a frase pronta; quem saiu da fila e volta passa pela conferência da vaga; pagamento recebido só quando a conversa ainda espera; crise com a conversa na coordenadora. Os textos do Alan e o que ele aprovou não mudaram.
- **Achados da revisão independente aplicados** (14/12): 23 achados, todos conferidos no pacote; quatro coincidiam com os da conferência. O resto, com o contexto, está no `o-que-falta.md` (itens 29 a 47), inclusive as mudanças mínimas em texto e prompt aprovados (horário reservado com marcadores de gênero; ferramentas e recusa no prompt do acompanhamento; crise de quem vai ser atendido nas definições da descoberta, das objeções e do acompanhamento).
- **Tag Atende na Clínica Allos na escolha de quem atende** (Alan, 14/12: "se um paciente da clínica-escola (250/mês) pode receber terapeuta da clínica-escola ou da Clínica Allos, dê prioridade forte para enviar da clínica-escola"): na ordem da escolha, logo depois das restrições fortes, quem é da clínica-escola (inclusive nas faixas, que são da clínica-escola) vai primeiro para quem não tem a tag; a equipe da Clínica Allos fica para os casos da Clínica Allos e só entra na lista de horários da clínica-escola quando os outros não a completam. A posição na ordem (antes das preferências) e o alcance nas faixas são leitura de Claude da "prioridade forte".
- **Guia visual abandonado** (Alan, 14/12: "já foi usado para explicar e cumpriu seu propósito"). O pacote não aponta mais para ele.
- **Segunda revisão, com mais rigor** (Alan, 14/12: "conferir novamente para ter certeza que nada passou. Com mais rigor. Os erros que você encontrou são graves"). Quatro revisores independentes, cada um por um ângulo: a jornada da venda simulada pessoa por pessoa; o depois da venda, o dinheiro e os registros; segurança, verdade e tudo o que chega a uma pessoa; os contratos da implementação. Somaram 85 achados, com muitas repetições entre eles; todos foram conferidos no pacote, e os reais foram para o `o-que-falta.md`. Uma revisão independente das próprias correções achou mais 22 pontos, quase todos arquivos que ainda carregavam a regra antiga ou correções que conflitavam entre si. Duas decisões ficaram para o Alan, com o contexto: os textos sobre quem atende na clínica-escola diante da ordem nova, e o contato depois da primeira sessão com o adulto que outra pessoa marcou (decisão da LGPD e regra de consentimento da Meta).
- **Pacote de implementação** (Alan, 14/12: "montar tudo que é necessário mandar para a equipe enviar e acompanhar o Claude Code"): `CLAUDE.md` na raiz do pacote, com as regras que não têm exceção; `implementacao/`, com o guia por fases, os contratos, os relógios, os modelos da Meta, o estado e os eventos, os testes, o que o Alan revisa e o que a equipe confere antes de cada fase, o progresso e as dúvidas, a troca e, para a equipe, como mandar e acompanhar o Claude Code; e um hook do Claude Code que impede a edição do pacote. Padrões assumidos, sem resposta do Alan: o Claude Code trabalha no repositório da Sofia de hoje, com ambiente de teste montado na Fase 0; o Alan revisa o que está a revisar fase a fase, antes de cada uma.
- **Revisão final, com corte do que é complexo para caso improvável** (Alan, 14/12: "NÃO CRIE SOLUÇÕES COMPLEXAS PARA PROBLEMAS IMPROVÁVEIS"; "eu não preciso de uma solução pra alguém que vai se matar 3h da manhã. Isso não faz parte do MVP"; "eu preciso do pipeline principal rodando liso, inclusive sem ser atrapalhado pelas soluções de problemas que nem existem"; "não se preocupe com pacientes antigos"; "essa é a revisão final, tudo que você não resolver fica para o time"). As correções das revisões foram revistas uma a uma: ficou o que é do caminho principal e se resolve com uma regra simples; saiu o que era solução complexa para caso raro. A crise ficou no essencial (a mensagem fixa com o CVV, o SAMU e o 190; o chamado da coordenadora, que sai a qualquer hora, como hoje, e passa a conversa para ela; a lista de palavras de hoje com o mesmo efeito); saíram o aviso a um terapeuta livre, o [Vou atender], o aviso de que alguém assumiu, o segundo alerta, a pendência com prazo, o modo de crise na chamada ao modelo e a leitura de crise com a conversa na coordenadora. Saíram também: a suspensão da cobrança no pedido para parar, o Pix Automático cancelado no banco, o registro por atendimento, o outro atendimento pelo modo paciente, os prazos e a parada do menor no meio da venda, o fechamento dos contatos em 7 dias, as versões da lista de até R$ 100 para um lugar só, o contato dos 60 dias de quem não começou por outro motivo e tudo o que era da transição dos pacientes antigos, que fica com a equipe. A regra dos lembretes ficou em quatro condições. Os casos raros sabidos ficaram listados para a equipe no `o-que-falta.md`.
- **Revisão final, no caminho principal** (14/12; onze conversas comuns percorridas, mensagem por mensagem). Quem só pode começar mais tarde: mais adiante quer dizer a mais de duas semanas (com a data mais perto, paga como todo mundo, e a lista de horários começa nela), e o desvio da cobrança acontece uma vez só por venda, no lugar da regra de qual retomada o desliga; as decisões do Alan (antes de pagar, não paga agora; depois de pagar, o mês conta da primeira sessão) ficam. O toque em [Vou chamar] fecha a pendência do aviso de paciente novo, e a primeira sessão é a do horário reservado até o terapeuta contar outro dia (saiu o nível que subia, no dia, para a coordenadora e o supervisor). O contato depois da primeira sessão sai também com o registro da sessão no Hamilton. O contato de acompanhamento que a pessoa não respondeu fecha quando ela escreve outra coisa. A troca depois da primeira sessão não abre confirmação. Coerência: o cliente e a assinatura do Asaas nascem no pagamento; ter vaga numa faixa é não ter fila e sobrar caso livre depois das reservas; as indicações de fora recebidas ficam no estado, para a pergunta dos 60 dias.
- **Clínica Allos e clínica-escola: os textos aprovados ficam** (Alan, 14/12: "As pessoas q atendem na clínica Allos factualmente atendem mais pacientes na clínica escola do que na clínica Allos. Isso é só uma forma de priorizar e obviamente n viola cdc"; "Não mude nada relativo às explicações das clínicas, mantenha o aprovado previamente"). A prioridade da clínica-escola na escolha de quem atende fica, e nenhum texto, fato ou argumento sobre as clínicas muda. A leitura de que a regra contradizia os textos estava errada.
- **Terapia para outro adulto sai do contato depois da primeira sessão** (Alan, 14/12: "não faz sentido enviar uma pergunta de como foi a primeira sessão para alguém que não fez a primeira sessão"). Quem marcou não esteve na sessão, e o número do paciente serve só para o terapeuta chamá-lo; por isso, nesse caso, não há contato depois da primeira sessão (o dos 60 dias já não havia para terapia de outra pessoa). Vale para os dois jeitos de o terapeuta começar (chamando o paciente ou falando antes com quem marcou). Para menor de idade, o contato continua com o responsável.
