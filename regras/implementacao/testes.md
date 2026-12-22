# Testes, laboratório e cenários de aceitação

Cada fase só está pronta com os testes dela passando, rodados pelo Claude Code, com o comando e a saída mostrados à equipe. Os testes automáticos usam relógio simulado no fuso de São Paulo, o sandbox do Asaas e dados de teste. O laboratório não usa conversas reais.

## 1. Testes automáticos, por fase

### T0 · Levantamento e base
- T0.1 O serviço e o banco da Sofia nova estão em Frankfurt.
- T0.2 As chamadas à OpenAI (texto e transcrição de áudio) usam o projeto com residência na Europa, com o compartilhamento para treino desligado.
- T0.3 Os registros técnicos não têm o texto das mensagens; nenhuma chave está no código.
- T0.4 `mapa-do-codigo.md` cobre todos os itens da seção 5 do guia.

### T1 · Núcleo: dados, montagem e garantias
- T1.1 Todos os textos fixos do pacote carregam, pelo nome, com as versões; nenhum nome citado nas especificações falta, e nenhum carregado sobra.
- T1.2 Botões: até 3 por mensagem, até 20 caracteres; listas: até 10 opções.
- T1.3 Os Fatos que vão ao modelo são só a seção "Fatos", com "o valor da mensagem de preço" no lugar de cada marcador de preço.
- T1.4 A primeira linha de cada prompt (o título) não vai ao modelo; `{{link_detalhes}}` sai trocado pelo valor do painel.
- T1.5 Para cada etapa, a chamada leva exatamente: voz + voz do fluxo + prompt da etapa + Fatos + resumo do estado + mensagens recentes, com as ferramentas da etapa e as gerais do núcleo.
- T1.6 Saída do modelo com valor em reais é barrada; nome de alguém da equipe não chega ao paciente (o do terapeuta da própria pessoa só por marcador); vocativo com nome errado é cortado; JSON, marcadores e lixo de formatação não saem.
- T1.7 A fala do modelo se divide em bolhas pela linha em branco.
- T1.8 Datas e horas no fuso de São Paulo, inclusive entre 21h e meia-noite.
- T1.9 Mensagem iniciada por modelo fora das 9h às 21h espera as 9h, menos as de crise e o chamado de motivo `risco`.
- T1.10 Cada mudança de etapa grava um evento com data, origem e fluxo.
- T1.11 Valor barrado: o modelo refaz a resposta, sem o valor.

### T2 · Mecanismos do núcleo
- T2.1 Reconhecimento: uma ficha retoma pelo nome de quem tem o número (paciente, responsável ou quem marcou; sem nome, "Oi!"); mais de uma ficha manda a pergunta sobre o atendimento, com os primeiros nomes e [Outro assunto] (lista com mais de duas).
- T2.2 Identificação: roteia para terapia, neuro, parceiros e quem não procura atendimento; a idade não desvia ninguém (decisão 39); menor que procura para si recebe o pedido do responsável, e a venda não segue; a resposta escrita à pergunta sobre o atendimento vale como o toque; quem volta depois de um fechamento recebe a confirmação em uma frase e segue para a apresentação ou, se mudou, para o aviso.
- T2.3 Lembrete de cada etapa: 23 horas depois da última mensagem; os exemplos 9h, 14h, 23h30 e 2h da tabela da decisão dão os horários da tabela. Nenhum lembrete, nem retomada da decisão, sai com a conversa na coordenadora, com retomada combinada marcada, depois de "não vou seguir" ou sem pergunta pendente.
- T2.4 Retomada combinada: amanhã, semana que vem, mês que vem (dia 10), dia escrito, fim de semana só se a pessoa escreveu, mesmo horário da resposta, e 18h fora das 9h às 21h.
- T2.5 Pendências: abrem com dono e prazo, sobem de nível no prazo e fecham pela resposta, pelo Hamilton ou pelo que a pessoa conta à Sofia.
- T2.6 Cada motivo de `contratos.md`, seção 3, manda a frase certa e passa a conversa ou só avisa, como a tabela diz; no modo equipe, nenhum passa. Com a conversa na coordenadora, `conversa.na_coordenadora` sai uma vez, nenhum texto de etapa sai e depois as mensagens só vão ao painel; quando ela devolve no painel, ou fecha o chamado no Hamilton, `conversa.sofia_de_volta` vai na frente da resposta.
- T2.7 Crise: `acionar_crise`, ou uma mensagem da lista `SINAIS_CRISE`, manda `crise.pessoa` (CVV, SAMU e 190), chama a coordenadora com o motivo `crise`, a qualquer hora, com o trecho numa linha só, e passa a conversa para ela; o relato de risco de outra pessoa (quem vai ser atendido, alguém próximo) também aciona; o risco de quem escreve, mesmo da equipe, também.
- T2.8 Comprovante com cobrança aberta: confere no Asaas; se não caiu, `comprovante.em_conferencia` e a venda segue; 15 minutos depois, a pendência `pagamento_nao_aparece`; nenhum texto diz "recebi" enquanto o pagamento está em conferência.
- T2.9 Áudio sem transcrição, arquivo que não é comprovante e falha do modelo mandam o texto e o chamado; mensagem sem texto recebe `mensagem.sem_texto`; reação não tem resposta.
- T2.10 Pedido sobre os próprios dados abre a pendência do encarregado; pedido para apagar o que a pessoa contou para de mandar isso ao modelo na mesma conversa.
- T2.11 Modelos: nenhuma variável com quebra de linha, tabulação ou mais de quatro espaços; nenhuma vazia; {{quem}} e {{motivo}} numa variável só no chamado.

### T3 · Integrações
- T3.1 Hamilton: leituras e escritas da Fase 3, inclusive a troca (vínculo encerrado com motivo "troca" e marcação com o novo terapeuta).
- T3.2 Asaas: checkout sem dados do cliente; cliente e assinatura ligados à ficha pelo aviso de pagamento; avisos de pago, vencido, estornado e cartão recusado; mudança da data da próxima cobrança, inclusive da cobrança que o Asaas já gerou; troca da forma de pagar.
- T3.3 O fim do vínculo cancela a assinatura e o Pix Automático, menos na troca de terapeuta.
- T3.4 Fora da janela, só modelo; dentro, direto; lista com até 10 opções.

### T4 · Terapia: a venda
- T4.1 Cada transição da ficha da terapia (etapas 2 a 11) acontece com o evento certo, e só com ele.
- T4.2 Resposta escrita vale como o toque em toda etapa com botões, inclusive no aviso de IA; a escolha escrita do aviso fica registrada como o toque (número, data e hora, o que ela escreveu, versão do texto).
- T4.3 Descoberta: notas e formulação só para quem procura para si; a ponte marca `aviso_60_dias`; nada da descoberta vai para o Hamilton nem para o terapeuta.
- T4.4 Decisão: retomada 1 em 40 minutos; retomada 2 em 23 horas (ou 18h); as que faltam contam da nova mensagem.
- T4.5 Objeções: o modelo só recebe argumentos não usados e que valem para a pessoa; o "E" do começo sai quando o argumento não vem logo depois de outro; o pitch acontece uma vez por conversa, com no máximo três argumentos; a sequência do valor tem sempre quatro bolhas, com o fechamento (três, quando a `tabela_honorarios` já saiu como argumento solto).
- T4.6 Frase do trabalho: com zero ou uma vez ouvida, sai a versão com a frase e soma um; com duas, sai a sem frase, em todas as conversas da pessoa.
- T4.7 Valor visto vale 60 dias, mesmo com o painel mudado; o [Me relembra] repete os mesmos valores.
- T4.8 Indicações fora: o lugar dito vence o DDD; no máximo uma pessoa e uma instituição; alternância entre pessoas do mesmo DDD; só quem autorizou.
- T4.9 Faixas: resposta em 5 minutos; vaga pelas tags (Prioridade; Prioridade e Novato), só sem fila e com caso livre depois das reservas abertas (duas pessoas nunca ouvem "tem vaga" pela mesma vaga); reserva até as 21h do dia seguinte, com o link; enquanto houver fila, quem chega entra nela; o aviso de vaga aberta só sai quando os casos livres cobrem a fila inteira, para todos dela, das 9h às 21h; quem saiu da fila e volta passa pela conferência de novo; até R$ 100 só com os lugares que atendem a idade; com a reserva vencida, qualquer toque ou mensagem passa pela conferência da vaga antes do link; "quanto fica?" com uma faixa manda o texto da faixa; com o interruptor da frase da fila desligado, `faixas.sem_vaga` sai sem ela.
- T4.10 Pagamento: a mensagem sai depois de cada escolha que leva a ele; a linha da reserva só nas faixas; o lembrete nas faixas sai no máximo às 18h do dia em que a reserva vence; `pagamento.recebido` só com a janela fechada e a conversa ainda esperando o pagamento; "quanto é?" numa faixa manda `preco.valores_faixa`.
- T4.11 Quem só pode começar mais tarde, antes de pagar: com a data a mais de duas semanas, a escolha não cobra, e a retomada é combinada; a escolha seguinte (no dia combinado, ou antes, se ela preferir pagar) segue para o pagamento, sem voltar às objeções; com a data a até duas semanas, ela paga como todo mundo, e a lista de horários começa na data. Quem para depois do fechamento do pitch e pede para ser chamada volta ao fechamento.
- T4.12 Dados: sem checkout, ou com o primeiro nome do checkout diferente do de quem faz a terapia, o pedido inclui o nome completo; o resumo sai na versão certa; para menor, o terapeuta chama o responsável, sem pergunta, e o aviso diz "{{nome}}, responsável por {{paciente}}"; menor que procura para si e só aparece nos dados não recebe o resumo, e a coordenadora é chamada.
- T4.13 Horário: a lista segue a ordem da escolha (restrições fortes; clínica, com a equipe da Clínica Allos por último para quem é da clínica-escola, inclusive nas faixas; preferências; Prioridade antes, Poucos horários por último; impressão da descoberta); nunca duas opções no mesmo dia e hora; nenhuma data antes da data de começo; busca sem horário não manda lista e conta como rodada; três buscas e a coordenadora.
- T4.14 Marcação: reserva no Hamilton; `horario.reservado` com o gênero do terapeuta; aviso ao terapeuta (com ou sem o trecho do pagamento); [Vou chamar] fecha a pendência, e a primeira sessão fica no horário reservado até o terapeuta contar outro dia; 24 horas sem toque escalam. [Não posso atender] e troca antes da primeira sessão liberam o horário e cancelam a confirmação e as pendências dele; troca depois da primeira sessão não abre confirmação.
- T4.15 Até a primeira sessão, o que a pessoa escreve vai para o prompt de pagamento, dados e horário: "ninguém me chamou" chama a coordenadora; não conseguiu combinar recomeça a escolha; começar mais tarde depois da marcação registra a data e acerta o vencimento.
- T4.16 Pagou e não terminou: a pendência abre 24 horas depois do lembrete ou, com a janela fechada, do `pagamento_recebido_horario`.
- T4.17 Devolução e fim do vínculo encerram a venda: quem volta a escrever recomeça pela apresentação ou pelo aviso, e o pitch e os argumentos recomeçam.

### T5 · Terapia: depois da venda
- T5.1 Confirmação da sessão: o terapeuta recebe 2 horas depois do horário e tem 24 horas; sem resposta, o supervisor, que tem 3 dias; depois, a coordenadora; resposta escrita vale como o botão; remarcada recomeça 2 horas depois do novo horário; não resolvida abre um chamado só, com a frase própria, a não ser que quem respondeu seja a coordenadora; "ainda não sei" não fecha a pendência; o registro da sessão no Hamilton dispensa a pergunta.
- T5.2 Contato depois da primeira sessão: sai depois de "Aconteceu" ou do registro da sessão no Hamilton; problema, troca, fechamentos; pedido de avaliação só para quem continua e não relatou problema; o chamado de problema só avisa, e a pergunta sobre o terapeuta segue; outro assunto (o link do Pix, parar) vai para o modo paciente e fecha o contato, e o mesmo vale para qualquer mensagem de quem ainda não tinha respondido nada ao contato; quem não está em terapia na Allos e escreve sobre outro assunto segue como quem volta a escrever.
- T5.3 Contato dos 60 dias: grupos A, B e C; "melhorou"; fechamentos; nunca os dois pedidos no mesmo contato; recusa (botão ou escrita) encerra; "agora não posso" combina a retomada; quem continuou a terapia fora não recebe oferta para voltar, nem no fechamento escrito pelo modelo; a pergunta das indicações vai como lista, com o nome curto.
- T5.4 Modo paciente: troca de terapeuta (a escolha do horário lida pelo prompt do horário), segunda via, troca da forma de pagar, conferência, valor e vencimento, devolução, e o que vai ao terapeuta e à coordenadora; a Sofia nunca fala de pausar ou encerrar por conta própria.
- T5.5 A troca mantém a assinatura; a devolução segue o protocolo e encerra o vínculo.
- T5.6 Modo equipe: respostas às pendências por botão e por escrito; data da primeira sessão; férias como hoje; paciente em risco contado pela equipe chama a coordenadora a qualquer hora; risco de quem escreve, da equipe, aciona a crise.
- T5.7 Mensalidades: vencimento no dia do primeiro pagamento; Pix do mês de manhã; V + 7 para os três; [Tô ciente] e [Já foi pago]; o pagamento fecha a pendência, sem aviso; nenhum aviso de atraso ao paciente; o vencimento de quem pagou e começa mais tarde muda também na cobrança que o Asaas já gerou.

### T6 a T10
- T6: as personas da neuro e dos parceiros passam, e os testes T4 e T5 continuam passando sem mudança.
- T7: o painel configura o que as especificações pedem, mostra o funil e as pendências e registra todo acesso às conversas.
- T8: todos os testes e cenários deste arquivo passam no laboratório completo; nada do roteiro de hoje vaza ("Menos de 5%", "menos de R$ 50", "100% online", "primeira sessão gratuita", "nada é cobrado antes").
- T10: a análise semanal organiza os dados, só gera alerta com os limiares e cada supervisor vê só os próprios supervisionados.

## 2. Laboratório

Personas de todos os fluxos: por jeito de escrever (curto, longo, formal, com humor); por caminho (estágio, neuro, prefeitura e outros parceiros, áudio, anexo e comprovante, comprovante de um pagamento que não aparece, criança, quem só pode começar mais tarde antes e depois de pagar, número já cadastrado, deficiência contada pela pessoa); da terapia: por objeção (inclusive quem vai decidir com alguém e quem já fez terapia e não deu certo) e por caminho (para outra pessoa, menor de idade, "Só pelo horário", preço logo de cara, fala ambígua sobre risco). A grade tem piso de qualidade em qualquer persona e pega também o excesso de ressalva. Confere se a ponte avisou do contato dos 60 dias. Fontes: `nucleo/especificacao.md` e `fluxos/terapia/especificacao.md`, Laboratório.

## 3. Cenários de aceitação

Cada cenário roda de ponta a ponta no laboratório, com relógio simulado. O resultado esperado está nas especificações; a equipe confere o caminho inteiro, mensagem por mensagem.

1. Para si, "Só pelo horário", clínica-escola, Pix Automático, primeira sessão marcada e confirmada.
2. Para si, com descoberta, "tá caro", pitch do valor, [Quero outras opções], R$ 200 com vaga, pagamento, horário.
3. O mesmo, com R$ 150 sem vaga: fila, [Fico na fila], vaga aberta dias depois, [Quero começar].
4. Fila, [Agora não dá], e a pessoa volta uma semana depois querendo começar.
5. Até R$ 100, paciente de 13 anos: só os lugares que atendem a idade; nenhum serve, e a coordenadora é chamada.
6. "Só posso começar depois das férias" antes de escolher a clínica: retomada combinada, escolha no dia, pagamento.
7. Pagou e depois diz que só começa em março (antes da marcação): chamada uma semana antes, vencimento acertado.
8. Já com horário reservado, diz que só começa no mês que vem: combina com o terapeuta, vencimento acertado.
9. Mãe para a filha de 15 anos: idade e responsável nos dados, terapeuta fala com a mãe, resumo certo, cumprimento da mãe pelo nome dela quando ela volta.
10. Para outro adulto que o terapeuta chama direto: WhatsApp do paciente, mensagem do horário para outro adulto, nenhum contato depois da sessão.
11. Criança de 8 anos: a Sofia avisa do termo, pede o nome do responsável e segue; o terapeuta recebe o aviso do termo.
12. Menina de 16 anos para si: a Sofia pede o nome do responsável e segue; se ela não quer dar, a coordenadora é chamada.
13. Comprovante de Pix na chave antiga: pagamento em conferência, venda segue, pendência em 15 minutos, coordenadora registra o pagamento por fora e nenhuma mensagem de "agora só faltam uns dados" sai.
14. Pagamento cai com a janela fechada antes dos dados: `pagamento_recebido_horario` e o pedido dos dados.
15. Nada bate em três buscas: a coordenadora encontra o horário.
16. Terapeuta toca em [Não posso atender]; outro terapeuta é escolhido pela coordenadora.
17. "Ninguém me chamou" um dia depois da marcação.
18. Pede a devolução logo depois de pagar; e outra pessoa pede depois de três meses.
19. Troca de terapeuta depois da primeira sessão, pelo contato pós-sessão e pelo modo paciente: assinatura mantida.
20. Primeira sessão que não aconteceu e não tem data nova: um chamado só.
21. Contato dos 60 dias: grupo A que melhorou, grupo B que não continuou, grupo C que começou fora por uma das indicações; e alguém que recusa por escrito.
22. Pix mês a mês esquecido: Pix do mês, V + 7 aos três, [Tô ciente], pagamento cai.
23. Crise na descoberta: a mensagem com o CVV, o SAMU e o 190, o chamado da coordenadora e a conversa com ela até ela devolver.
24. Mãe conta que a filha disse que vai se matar: protocolo de crise.
25. Terapeuta conta às 23h que um paciente está em risco: chamado na hora.
26. Pede para falar com uma pessoa na descoberta: chamado, conversa passa para a coordenadora, ela devolve.
27. Pede para apagar o que contou, no meio das objeções: o pitch não usa mais a descoberta.
28. Número com duas fichas (mãe com dois filhos): pergunta sobre o atendimento.
29. Escreve "pode perguntar" em vez de tocar no aviso de IA.
30. Quem procurava terapia pede avaliação neuropsicológica nas objeções.
31. Escolha de quem atende: na clínica-escola, com R$ 250 e numa faixa, a lista vem primeiro de quem não tem a tag Atende na Clínica Allos, e a equipe da Clínica Allos só completa a lista quando os outros não bastam; na Clínica Allos, só quem tem a tag.
32. Paga e diz que só começa em março: a cobrança de janeiro não sai, em nenhuma das três formas de pagar.
33. Terapeuta toca em [Não posso atender] na véspera: no dia, ninguém recebe a confirmação da sessão do horário liberado.
34. Estagiária escreve às 23h que vai se matar: crise, com o chamado na hora.
35. Na descoberta, diz "só consigo a partir de segunda": paga como todo mundo, e a lista de horários começa na segunda.
36. O terapeuta registra a sessão no Hamilton antes das 2 horas: a confirmação não sai, e o paciente recebe o contato depois da primeira sessão.
37. O paciente não responde ao contato depois da primeira sessão e, três semanas depois, escreve só "oi, tudo bem?": o contato fecha, e a resposta não volta à pergunta sobre a primeira sessão.
38. Mãe marca para o filho de 25 anos: nenhum contato depois da primeira sessão, nem para ela, nem para ele.

