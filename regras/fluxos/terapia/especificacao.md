# Sofia · fluxo de terapia · especificação

O fluxo de terapia vende a terapia da Allos, marca a primeira sessão, acompanha o paciente e cuida das mensalidades. As partes dele são: venda (etapas 2 a 11), paciente em atendimento (modo paciente), equipe (modo equipe), acompanhamento (depois da primeira sessão e aos 60 dias, em `acompanhamento.md`), mensalidades e análise semanal. Ele usa os mecanismos do núcleo (`nucleo/especificacao.md`); a ficha (`ficha.md`) resume o que o núcleo precisa saber dele. As marcas (Novo, Muda, Sai, Fica, Conferir) são as mesmas do núcleo.

Os textos fixos citados pelo nome estão em `textos-fixos.md`; os argumentos, em `argumentos.md`; os prompts, em `prompts/`.

---

## 1. O que já está decidido

- **Venda.** Não há mais primeira sessão gratuita. A pessoa paga antes de marcar, nesta ordem: pagamento, dados que faltam, horário.
- **Duas clínicas.** Clínica Allos, R$ 500 por mês (professores, supervisores e os estagiários e alunos da pós mais bem avaliados pelos pacientes), e clínica-escola, R$ 250 por mês. Nas duas, a pessoa troca de terapeuta quando quiser e, se se arrepender, recebe de volta a primeira mensalidade.
- **Faixas para quem não pode pagar a clínica-escola.** As três aparecem sempre, sem dizer o que é na Allos e o que é fora. Não há desconto negociado. O valor é o da tabela (R$ 250 na clínica-escola, R$ 500 na Clínica Allos). As faixas são exceção que a Sofia vê, caso a caso, se consegue. Os valores delas podem aparecer, como opções, no caminho das faixas; o que nenhum texto faz é apresentar uma faixa como o preço da Allos ou dizer qual é o menor valor que a Allos faz, porque isso diria a quem paga a tabela que pagou a mais. Como cada faixa funciona está na etapa 8.
- **Aviso de IA.** Depois da identificação, a Sofia diz que é uma inteligência artificial e que a pessoa pode não contar nada sensível, com o link da página de detalhes. A pessoa escolhe entre conversar, seguir só pelo horário ou pedir explicação.
- **Descoberta.** O que a pessoa conta serve só para ajudá-la a escolher a melhor opção e quem vai atender, e para saber, aos 60 dias, como ela está em comparação com antes. O terapeuta não recebe.
- **Objeções.** O que mais importa é a pessoa começar terapia, na Allos ou fora dela: a Sofia pode ser persuasiva para a pessoa fazer terapia, mas não pode ser agressiva na venda da terapia da Allos. Ela ajuda a pessoa a escolher a melhor opção, usando o que ela contou na descoberta. Achar caro não leva direto às faixas: antes, a Sofia ajuda a pessoa a pensar se dá. Para quem diz só que é o valor, o pitch é uma sequência fixa de quatro bolhas: o custo de não fazer, o de que quem paga dá mais valor, a tabela de honorários e o fechamento. Os dois primeiros só saem nessa sequência, nunca como argumento solto, e o fechamento nunca falta, porque é ele que tira a agressividade: devolve a escolha e abre o caminho para as outras opções. Nos outros casos, o pitch tem até três argumentos do banco. Até o fim do pitch, a pessoa ouve que o trabalho da Sofia é ajudar a encontrar um lugar que dê para pagar, mesmo fora da Allos. Essa ideia, com quaisquer palavras, chega à mesma pessoa no máximo duas vezes, contando todas as conversas: repetida, soa como insistência. Quando o que trava não é o preço (presencial longe da sede, ou usar o plano de saúde) e a pessoa mantém a condição depois de uma resposta, a Sofia indica fora com texto fixo (`indicar_fora`). Para presencial, usa dois arquivos que crescem com o tempo: instituições por DDD e pessoas de confiança da Allos (ex-associados, associados e gente que a Allos conhece, sem informação de preço). Manda no máximo uma de cada, pelo lugar que a pessoa disse ou, sem isso, pelo DDD; nesse caso, o texto diz que olhou o DDD, porque o DDD não diz onde a pessoa mora, e, se ela corrigir, a Sofia refaz a indicação. Sem indicação, a Sofia admite que ainda não tem uma e sugere procurar uma instituição mais tradicional ou pedir indicação a alguém de confiança. Para plano de saúde, diz onde achar a lista de credenciados e que, desde 2022, a ANS não deixa o plano limitar as sessões com psicólogo.
- **Medida.** Só idiográfica e só quando a terapia é para quem escreve: nota geral, formulação confirmada pela pessoa e nota do problema, de novo aos 60 dias. Manter a nota conta como não ter melhorado.
- **Contatos ativos.** Os de acompanhamento são três: a venda, uma vez depois da primeira sessão (depois de o terapeuta confirmar que ela aconteceu) e aos 60 dias. A Sofia também puxa conversa quando a própria pessoa pede (retomada combinada), quando abre a vaga de quem está numa fila, quando o pagamento cai com a janela de 24 h fechada e a conversa ainda espera por ele (`pagamento_recebido_horario`) e, para quem paga o Pix mês a mês, no dia do vencimento. A pesquisa de encerramento sai; o motivo da saída vira uma pergunta do contato dos 60 dias.
- **Pedidos.** Avaliação no Google logo depois da primeira sessão, só para quem continuou e não relatou problema. Aos 60 dias, para quem melhorou: avaliação, se ainda não recebeu o pedido; senão, indicação. Nunca os dois no mesmo contato. A Allos não coleta contato de indicado.
- **Marcação.** A pessoa escolhe entre os horários livres no Hamilton, e o terapeuta, avisado, chama o paciente para se apresentar e os dois combinam, como hoje. Horário livre na agenda não basta como aceite quando a sessão é próxima: já houve terapeuta com a sexta à tarde livre que recebeu, na quinta, paciente para o dia seguinte, quando já tinha outro compromisso. Por isso, a Sofia apresenta o horário escolhido como reservado, um horário que o terapeuta tem livre na agenda, e passa o contato da pessoa para o terapeuta, que a chama para se apresentar e confirmar; se não der para começar já na primeira data, os dois combinam a melhor data. A escrita dessa mensagem é o que mais importa aqui.
- **Confirmação da primeira sessão.** Terapeuta (24 h), supervisor (três dias), coordenadora da clínica, um de cada vez. Sessão que não aconteceu só vai para a coordenadora se não estiver resolvida: remarcada, com data, está resolvida; paciente que não respondeu, não.
- **Mensalidades pelo Asaas.** Pix Automático, oferecido primeiro, Pix mês a mês ou cartão, sem destaque. O Asaas confere sozinho quem pagou. Não há aviso de atraso ao paciente: questão de dinheiro é questão clínica. Uma semana depois do vencimento sem pagamento, terapeuta, supervisor e coordenadora são avisados juntos. Depende de a equipe implementar bem a ligação com o Asaas. Se tudo funcionar, a conferência manual é no máximo mensal.
- **Devolução da primeira mensalidade.** Sempre acontece, assim que a pessoa pede. A Sofia avisa a coordenadora na hora, já com o protocolo; ela faz o estorno e manda o comprovante com um convite para uma ligação, para entender a insatisfação em detalhe.
- **Análise semanal** no lugar do revisor, com prioridade menor na implementação.

---

## 2. A venda, etapa por etapa

A etapa 1 (chegada) e a identificação são do núcleo. A terapia começa quando a identificação vê que a pessoa procura terapia, para si ou para outra pessoa.

### Etapa 2 · Identificação: o que é da terapia

A identificação não pergunta nome, idade nem para quem é a terapia (decisão 39): registra o que a pessoa disser, e os dados vêm depois da escolha da clínica (etapa 10). Quem não diz para quem é, é para si. O menor de idade segue a venda como todo mundo: o responsável é pedido na etapa dos dados.

### Etapa 3 · Aviso e escolha · texto fixo

Só no fluxo de terapia: `aviso.ia`, sem a frase da OpenAI, e `aviso.escolha`, com os botões [Pode perguntar] [Só pelo horário] [Não entendi]. [Não entendi] leva a `aviso.nao_entendi`. [Pode perguntar] leva à descoberta; [Só pelo horário], à apresentação. O toque em [Pode perguntar] fica registrado: número, data e hora, botão e versão do texto (resultado da LGPD, lista da equipe). Quando a pessoa escreve em vez de tocar, e no segundo toque em [Não entendi], quem responde é o prompt do aviso (`prompts/aviso.md`, a revisar na implementação): a escolha escrita vale como o toque e fica registrada do mesmo jeito, com o que ela escreveu.

### Etapa 4 · Descoberta · prompt pronto

Prompt em `prompts/descoberta.md`. Nota geral, conversa, formulação, nota do problema e ponte, que avisa que a Sofia volta de vez em quando para saber como a pessoa está. Quem tocou em "Só pelo horário" pula. Quem quiser desistir só da descoberta pode: apaga-se o que contou nas perguntas, segue no atendimento, e some só a comparação dos 60 dias. O que o sistema envia na descoberta (as notas, a formulação, a ponte) e o que registra estão em `acompanhamento.md`, na parte da descoberta.

### Etapa 5 · Apresentação · texto fixo

`apresentacao`: o que a Allos é e por que pode ser exigente com quem atende, antes do preço, nas palavras do Alan; e a nota do Google, com o link para as avaliações.

### Etapa 6 · Decisão · texto fixo

`decisao.escolha`: as duas clínicas, com o valor por mês e por sessão, a troca e a garantia, e os botões [Clínica Allos] [Clínica-escola] [Opções fora da Allos].

- [Clínica Allos] e [Clínica-escola]: pagamento (etapa 9).
- [Opções fora da Allos]: etapa 8.
- Se a pessoa escrever em vez de tocar: objeções (etapa 7).

**Retomadas.** Duas no total, com mensagens diferentes, contadas da última mensagem da pessoa: a primeira (`decisao.retomada_1`) 40 minutos depois, a qualquer hora; a segunda (`decisao.retomada_2`) 23 horas depois, perto do fim da janela de 24 h, e, se esse horário cair entre 22h e 6h, ela é antecipada para as 18h. Se a pessoa responder, a retomada pendente cai; se ela voltar a ficar em silêncio na mesma etapa, as que faltam contam da nova mensagem. A segunda retomada leva direto à escolha, com os mesmos três botões da decisão; o [Opções fora da Allos] dela leva à versão sem a frase do trabalho (`fora.motivo_sem_frase`), porque a retomada acabou de dizer a mesma ideia.

| Última mensagem da pessoa | Primeira retomada | Segunda retomada |
|---|---|---|
| 9h | 9h40 | 8h do dia seguinte |
| 14h | 14h40 | 13h do dia seguinte |
| 23h30 | 0h10 | 18h do dia seguinte |
| 2h | 2h40 | 18h do mesmo dia |

**Retomada combinada.** Quando a pessoa pede para ser chamada depois, o prompt das objeções marca a retomada combinada (mecanismo do núcleo): amanhã, semana que vem no mesmo dia da semana, ou mês que vem no dia 10. No dia, [Vamos retomar] leva a `decisao.vamos_retomar`, com [Clínica Allos] [Clínica-escola] [Me relembra]; [Me relembra] manda de novo a decisão, com os valores que a pessoa viu. Quem já tinha escolhido e só esperava a data para começar vai direto ao que viria depois da escolha (etapa 9). Nas outras etapas (pagamento, faixas, fila), [Vamos retomar] volta à pergunta pendente, de onde a pessoa parou; quem parou depois do fechamento do pitch volta ao fechamento (`valor.fechamento`), e não às duas clínicas (a revisar na implementação).

### Etapa 7 · Objeções · prompt e banco de argumentos

Prompt em `prompts/objecoes.md`; argumentos em `argumentos.md`. Começa quando a pessoa escreve em vez de tocar num botão da decisão, ou quando conta o motivo depois de tocar em [Opções fora da Allos]; o mesmo prompt faz o pitch do caminho do valor. A Sofia entende o que trava a pessoa e responde com os Fatos da Allos ou com o banco, escolhendo os argumentos pelo que ela disse na objeção e na descoberta. Quem mantém a condição de presencial fora do alcance da sede, ou de usar o plano de saúde, recebe indicações fora da Allos (`indicar_fora`). Termina numa escolha: uma das clínicas, as faixas, as indicações de fora, um dia para retomar ou a coordenadora. Quem some recebe um lembrete só (`objecoes.lembrete`), no horário da segunda retomada, com [Clínica Allos] [Clínica-escola] [Opções fora da Allos]. Ele não sai se a pessoa disse que não vai seguir, se marcou um dia para ser chamada ou se a conversa foi para a coordenadora; se ela parou depois do fechamento do pitch, vale o lembrete do caminho do valor. O [Opções fora da Allos] do lembrete leva a `fora.motivo_sem_frase`, porque o lembrete acabou de dizer a mesma ideia.

**As objeções**

1. **Preço:** "tá caro", "não cabe", "vou procurar mais barato". Banco.
2. **Pagar antes de conhecer o terapeuta.** Banco.
3. **Quem atende:** "é estagiário?", "quero psicólogo formado". Banco.
4. **Por que a Clínica Allos custa o dobro.** Banco.
5. **Online:** "funciona?". Banco. O presencial só aparece se a pessoa pedir, e segue o caminho próprio (etapa 11, Presencial). Se a sede fica fora do alcance dela: `indicar_fora`.
6. **"Vou pensar" ou "preciso falar com alguém".** Sem argumento: a Sofia pergunta o que falta (a quem vai decidir com alguém, qual seria a preocupação dessa pessoa) e oferece chamar depois.
7. **"Não sei se funciona pra mim" ou "já fiz e não deu certo".** Banco.
8. **Confiança e CRP.** Banco.
9. **Horário e compromisso** (faltas, viagens, parar). Fatos.
10. **Plano de saúde, reembolso, nota fiscal.** Fatos. Se ela mantém que quer usar o plano: `indicar_fora`.
11. **Sigilo, dados, IA.** Sigilo, pelos Fatos; dados e IA, pelo prompt de voz, que diz o que a Sofia é e faz.
12. **Abordagem e escolha do terapeuta.** Fatos. Não leva a `indicar_fora` (fato 19).

Seleção e Google ficam reservados para a apresentação. A avaliação dos pacientes e o desempenho também voltam em duas respostas das objeções (`avaliacao_ruim_sai` e `desempenho_nao_diploma`), que o Alan manteve.

**O que o sistema faz nesta etapa**

- **Ordem das mensagens.** O texto do modelo sai primeiro. Depois, os textos fixos chamados na mesma resposta, na ordem das chamadas, um por mensagem, com o intervalo de digitação de sempre.
- **O "E" do começo.** Vários argumentos começam com "E" porque foram escritos para vir logo depois de outro. O "E" fica quando o argumento sai logo depois de outro, sem mensagem da pessoa no meio. Nos outros casos, o sistema tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula.
- **Filtro do banco.** O modelo só recebe argumentos ainda não usados e que valem para a pessoa: `escolha_pelo_que_contou`, só para quem fez a descoberta; `acompanhamento`, na versão curta para quem não recebe o contato dos 60 dias; no caminho do valor, nenhum que leve para a Clínica Allos (`clinica_allos_opcao`, `garantia_clinica_allos`, `quem_pode_financia`). O `custo_de_nao_fazer` e o `quem_paga_valoriza` nunca vão para o modelo.
- **Versões pelo campo de para quem é a terapia.** `clinica_allos_opcao` e `imposto_de_renda` têm uma versão para quem procura para si e outra para quem procura por outra pessoa; o sistema escolhe.
- **Versão do `vinculo` para quem já fez terapia e não deu certo,** com a abertura do Alan. Só quando é isso que ela traz nas objeções, para a abertura não repetir uma reação da descoberta; o modelo indica ao chamar `usar_argumento`.
- **Ordem do banco.** Dentro de cada grupo, a ordem é a de preferência, usada quando nada no que a pessoa disse aponta para um argumento. A equipe muda a ordem pelo que a análise semanal mostrar.
- **Sequência do valor.** Quem diz só que é o valor recebe sempre a mesma sequência de quatro bolhas: `custo_de_nao_fazer`, `quem_paga_valoriza`, `tabela_honorarios` e o fechamento. Se a `tabela_honorarios` já saiu antes, como argumento solto, a sequência segue sem ela, porque nenhum argumento se repete (a revisar na implementação). Os dois primeiros só saem nela, nunca como argumento solto: falam da terapia em geral, e a Sofia pode ser persuasiva para a pessoa fazer terapia, mas não agressiva na venda da terapia da Allos. O fechamento nunca falta. Mesmo sem a frase do trabalho, quando a pessoa já a ouviu duas vezes, ele devolve a escolha e abre o caminho para as outras opções.
- **Até três argumentos no pitch.** Shu e Carlson (2014, Journal of Marketing) testaram mensagens com uma a seis afirmações: três deixaram a melhor impressão e, a partir de quatro, quem percebia a intenção de convencer passava a desconfiar de todas.
- **`custo_de_nao_fazer`.** O sistema junta ao texto fixo o trecho que o modelo escreve. Quando a terapia é para quem escreve, a frase termina em "já tá te custando hoje"; para outra pessoa, em "já tá custando hoje". Sem descoberta, o trecho vira "o que te trouxe até aqui". Na análise semanal, esse trecho aparece mascarado, como o resto da descoberta.
- **Versão do fechamento.** Quem chegou ao caminho do valor escrevendo, sem passar por [Opções fora da Allos], recebe `valor.fechamento_com_frase`, a não ser que já tenha ouvido a frase duas vezes. Quem passou pelo botão recebe `valor.fechamento`, sem a frase, porque já ouviu a ideia: na resposta ao botão, na segunda retomada ou no lembrete desta etapa. Até o fim do pitch, a pessoa ouviu a ideia pelo menos uma vez.
- **No máximo duas vezes.** A ideia de que a Sofia ajuda mesmo fora da Allos só sai pelos textos fixos, com a conta por pessoa (O que o código garante, abaixo). O prompt não a diz com palavras próprias, a não ser que a pessoa pergunte.
- **Botões.** `como_botao` chama o mesmo tratamento do toque. `oferecer_escolha` recebe só o texto; os botões saem do estado: antes do fechamento do pitch, os da decisão; depois, os do fechamento.
- **Pitch uma vez por conversa.** Se ele já aconteceu e a pessoa toca em [Opções fora da Allos] e diz que é o valor, a conversa vai direto à pergunta das faixas.
- **`indicar_fora`.** Os textos são os `fora.*`. As listas vêm da planilha "Clínicas-escola por capital (Sofia)": instituições por DDD (aba Capitais) e pessoas de confiança que autorizaram (aba Pessoas de confiança, só presencial, sem preço, crescendo com o tempo). O lugar que a pessoa disse vale mais que o DDD e fica registrado com a condição. Sai depois de a objeção ter sido respondida uma vez, se a pessoa mantém a condição: presencial fora do alcance da sede, ou usar o plano de saúde. Abordagem não entra (fato 19). No presencial, no máximo uma pessoa e uma instituição; com mais de uma pessoa no mesmo DDD, a Sofia alterna entre elas. Só entra quem tem "Autorizou" marcado. Associados atuais podem entrar: quem indica é a Allos, e só quando não pode atender.
- **Valores.** `enviar_valores` manda `preco.valores`, com os valores que a pessoa viu; os por sessão ficam no painel, ao lado dos mensais.
- **Eventos do funil.** `registrar_objecao` e `usar_argumento` viram eventos (objeção, argumento e o que veio depois), que alimentam a análise semanal. A objeção é registrada pelo tipo; em `outra`, com um resumo curto, sem nada que a pessoa tenha contado sobre si (LGPD, art. 6º, III, necessidade).
- **Base dos limites.** CDC, art. 39, IV (é vedado se prevalecer da fraqueza do consumidor, pela saúde ou pela condição social, para impingir um serviço), e art. 37, § 2º (é abusiva a publicidade que explora o medo). Código de Ética do Psicólogo, art. 20, e (previsão taxativa de resultados) e f (autopromoção em detrimento de outros profissionais). LGPD, art. 6º, I (finalidade), e art. 11 (dado de saúde): a promessa da descoberta diz que o que a pessoa conta serve para ajudá-la a escolher a melhor opção e quem vai atender, o que cobre o uso da descoberta na escolha da clínica e no `custo_de_nao_fazer`. O `custo_de_nao_fazer` não é empurrar o serviço (CDC, art. 39, IV): fala da importância de fazer terapia, não da Allos, e o mesmo fechamento oferece ajuda para achar outro lugar. Estagiário não é psicólogo nem tem CRP (registro, jurídico).

### Etapa 8 · Opções fora da Allos e faixas

Começa pelo botão [Opções fora da Allos], da decisão, da segunda retomada ou do lembrete das objeções, ou pelo mesmo pedido por escrito. A Sofia diz que o trabalho dela é ajudar a escolher a melhor opção, mesmo que fora da Allos (`fora.motivo`, dentro do limite das duas vezes), e pergunta o motivo. A resposta vai para o prompt das objeções: se for o valor, ele faz o pitch (para quem diz só que é o valor, a sequência fixa de quatro bolhas); se for outra coisa, é a objeção (etapa 7), inclusive presencial e plano de saúde (`indicar_fora`). O pitch acontece uma vez por conversa: se ele já aconteceu e a resposta é o valor, a conversa vai direto à pergunta das faixas. Quem chega ao valor escrevendo recebe o pitch direto, e a frase do trabalho vem no fechamento. Fecha com [Clínica-escola] [Quero outras opções].

Só depois pergunta qual valor cabe (`faixas.pergunta`): R$ 200, R$ 150 ou até R$ 100, sem dizer o que é na Allos e o que é fora. Se a pessoa escrever em vez de tocar, a resposta vai para o modelo, pelo prompt das faixas.

**R$ 200 e R$ 150** funcionam do mesmo jeito. A Sofia confere se há vaga na faixa pelas tags do Hamilton, sem consultar a supervisora: o R$ 200 só sai se houver terapeuta com a tag Prioridade e horário livre; o R$ 150, se houver terapeuta com as tags Prioridade e Novato e horário livre. Há vaga quando a faixa não tem fila e sobra caso livre nesses terapeutas, descontadas as reservas abertas (abaixo). Os casos de cada faixa vão só para esses terapeutas. Para fechar uma faixa, basta a troca manual das tags; não há interruptor no painel. Diz "Me dá uns minutinhos pra eu ver se tem vaga nesse valor" (`faixas.verificando`) e responde 5 minutos depois: resposta instantânea soa estranha, e espera longa no momento do preço arrisca perder a pessoa.

- Com vaga (`faixas.tem_vaga`), a venda segue para os dados, o horário e o pagamento. A mensagem também diz que às vezes forma fila: sem isso, a checagem parece truque, e quem indicar um amigo pode prometer uma condição que ele talvez não tenha. Quem soube que tem vaga fica com ela reservada até as 21h do dia seguinte ou, escolhido o horário, até o prazo dele, e o link da faixa vence junto; se a pessoa voltar depois, a Sofia confere a vaga de novo: com vaga, segue; sem vaga, fila.
- Sem vaga (`faixas.sem_vaga`), a pessoa entra na fila de espera daquela faixa e só paga quando a vaga abrir. A mensagem explica que a procura pela faixa é maior do que a Allos consegue atender de uma vez e oferece começar já no valor normal da clínica-escola, sem fila, com os botões [Fico na fila] [R$ 250, sem fila] [Opções fora da Allos]. [Fico na fila] leva a `faixas.fico_na_fila`. [R$ 250, sem fila] segue para o pagamento, no valor normal, e a pessoa sai da fila. [Opções fora da Allos] manda a mesma lista da faixa de até R$ 100 (bolhas 1 a 3); a pessoa continua na fila, porque as duas esperas podem correr juntas e o que importa é ela começar logo, na Allos ou fora.
- **A fila não anda de um em um:** as vagas abrem em grupo, quando a Allos traz mais gente para atender (pelo processo seletivo ou pelo banco de talentos), e a fila é o sinal de que é preciso trazer mais gente. O `vaga_aberta` (`faixas.vaga_aberta`) só sai quando os casos livres dos terapeutas com as tags da faixa cobrem a fila inteira, e então vai para todos da fila daquela faixa, entre 9h e 21h: quem responde no prazo tem a vaga garantida. Enquanto houver fila na faixa, quem chega entra nela, mesmo que algum terapeuta tenha um caso livre; e cada reserva aberta (`faixas.tem_vaga` ou `vaga_aberta`, até as 21h do dia seguinte) desconta dos casos livres até vencer.
- No `vaga_aberta`, [Quero começar] segue para o pagamento. Depois de [Agora não dá] (`faixas.vaga_aberta_agora_nao`), de [Não preciso mais] (`faixas.vaga_aberta_nao_preciso`) ou sem resposta até o prazo, a pessoa sai da fila e a Sofia não a procura de novo. Se ela escrever depois, a Sofia confere se há vaga: com vaga, a venda segue; sem vaga, ela recebe de novo a mensagem da fila. Quem já começou terapia em outro lugar sai sem receber oferta, como no contato dos 60 dias. Quem responde que só pode começar a partir de uma data mais adiante sai da fila como em [Agora não dá], e a Sofia a chama perto da data, quando confere a vaga de novo: com vaga, segue; sem vaga, fila.
- **Sai** o caminho de hoje do R$ 160, em que a Sofia procurava estagiário com a tag e voltava em cerca de 1 hora com os horários.

**Até R$ 100:** dois lugares online e nacionais, sempre (o APOIAR, do Instituto de Psicologia da USP, e a Clínica Social da ABPBE), e um regional, pelo lugar que a pessoa disse ou, sem isso, pelo DDD do número: a clínica-escola da federal ou da PUC da capital, quando houver; onde não houver, vão só os dois. Três bolhas (`faixas.ate_100_bolha_1` a `_3`). A mensagem diz que a Allos sempre dá prioridade ao rigor técnico, também quando indica outros lugares, e que por isso é bem provável que eles tenham fila. A terceira bolha, mandada junto, avisa do contato dos 60 dias: ele serve para conferir se as indicações fizeram sentido, e o que a pessoa contar ajuda a escolher melhor os lugares indicados. Ela só vai para quem recebeu o aviso dos 60 dias na ponte (`aviso_60_dias`). Aos 60 dias, as perguntas são as mesmas de quem faz terapia na Allos, com uma a mais para quem começou: se foi por uma das indicações (os nomes que a pessoa recebeu e [Outro lugar]), para saber a qual indicação atribuir o que ela conta. Quem não conseguiu começar recebe a oferta para começar. A intenção é mostrar cuidado com o encaminhamento e ter a comparação para a decisão da equipe. Quando a idade do paciente é conhecida, só vão os lugares que a atendem (APOIAR, a partir de 14 anos; Clínica Social da ABPBE, 18 ou mais; o regional, se atender a idade); sem nenhum, o modelo diz, em uma frase e com as próprias palavras, que ainda não tem indicação para essa idade, e chama a coordenadora (`outro`). É raro (paciente de 11 a 13 anos cuja família só pode pagar até R$ 100), por isso não tem texto fixo.

**Lembrete do caminho do valor.** Quem some depois da pergunta do motivo, do fechamento do pitch ou da pergunta das faixas recebe um lembrete só, no horário da segunda retomada, que repete a pergunta em que parou, com os botões dela (`valor.lembrete_*`). Nenhuma versão diz que a Sofia ajuda mesmo fora da Allos: quem chega a este lembrete já ouviu. Não há [Agora não]: quem não quer seguir não toca, ou escreve. [O valor] leva ao caminho do valor, com o pitch, ou direto às faixas se o pitch já aconteceu; [Outra coisa] leva a `valor.lembrete_outra_coisa`, e a resposta vai para o prompt das objeções.

**A ordem depois da escolha** (decisão 39): os dados (etapa 10), o horário (etapa 11) e, com o horário reservado, o pagamento (etapa 9). As etapas mantêm o número.

### Etapa 9 · Pagamento · texto fixo e código

Textos `pagamento.*`. A mensagem do pagamento sai logo depois de o horário ficar reservado (`horario.guardado`). Se o pagamento cair com a janela de 24 h fechada e a conversa ainda esperar por ele, a Sofia avisa pelo modelo `pagamento_recebido_horario` (`pagamento.recebido`); quem mandou comprovante e já seguiu, com o pagamento em conferência, não recebe.

**O horário reservado até o pagamento.** O horário escolhido fica reservado só na Sofia (o Hamilton não é marcado) até o fim do dia seguinte à escolha, e nenhuma outra conversa o vê; escolher de novo o mesmo horário não renova o prazo; duas pessoas no mesmo horário, fica com a primeira.

- 15 minutos sem a pessoa escrever: `pagamento.espera_forma`, `_cpf` ou `_link`, conforme onde parou, uma vez por reserva.
- O prazo acaba sem pagamento: o horário é solto, o terapeuta recebe `equipe.horario_liberado`, abre uma pendência no painel, e a pessoa não recebe nada. Se ela volta, o horário ainda livre é reservado de novo; senão, `horario.preenchido`.
- O pagamento cai: o horário é marcado no Hamilton, e a pessoa recebe `horario.confirmado`. Se a primeira data já passou, vale a próxima. Se ele cai depois do prazo e o horário está livre, é marcado do mesmo jeito; ocupado, `horario.preenchido_pago`, e ela escolhe outro.
- A pessoa muda de clínica ou de faixa: o horário é solto, e a busca recomeça, sem repetir os dados.

**Quem só pode começar mais tarde.** É quem disse que só pode começar a partir de uma data mais adiante (depois das férias, de uma viagem, de uma mudança): ela não recebe a cobrança agora, porque pagaria muito antes de começar. Mais adiante quer dizer a mais de duas semanas; com uma data mais perto, nada muda: ela paga como todo mundo, e a lista de horários começa nessa data (etapa 11). Antes de pedir os dados (nas faixas de R$ 200 e R$ 150, antes de conferir a vaga), o código confere essa data no estado da conversa (`comeca_a_partir_de`); se ela estiver a mais de duas semanas, passa a vez ao prompt das objeções, que combina com a pessoa o dia de chamá-la, perto de quando ela pode começar (`programar_retomada`). No dia, [Vamos retomar] leva direto ao que viria depois da escolha: os dados e o horário ou, nessas faixas, a conferência da vaga. O desvio acontece uma vez só por venda: a escolha seguinte, no dia combinado ou antes (se ela preferir pagar já, por exemplo), segue direto para o pagamento ou, nessas faixas, para a conferência da vaga (a revisar na implementação).

**Reserva nas faixas.** Até a pessoa escolher o horário, a do `vaga_aberta`: até as 21h do dia seguinte ao "Tem vaga, sim!". Quando ela escolhe, a vaga passa a valer até o mesmo prazo do horário, e, se ele vence sem pagamento, a vaga sai junto (decisão 39). Se a reserva já tinha vencido na escolha do horário, o sistema confere a vaga ali: com vaga, segue; sem vaga, `faixas.sem_vaga`, sem reservar o horário. Quem volta com o prazo vencido passa antes pela conferência da vaga, como o toque no botão da faixa. Enquanto uma conferência corre, pedir a mesma faixa não abre outra; pedir outra faixa ou a clínica-escola cancela a anterior. Motivo do prazo: a vaga da faixa é limitada; sem ele, a Sofia teria de segurar a vaga sem fim ou dizer "não tem mais" a quem ouviu "tem vaga".

**Lembrete.** Quem some depois da mensagem do pagamento recebe um lembrete só, no horário da segunda retomada, com o que ficou pendente: a escolha da forma de pagar (`pagamento.lembrete_forma`) ou o link (`pagamento.lembrete_link`), lembrando o horário reservado. Depois dele, a Sofia não procura mais. Ele sai no máximo às 18h do dia em que a reserva vence.

**Como paga.** Pix Automático, oferecido primeiro, Pix mês a mês ou cartão, sem destaque, pelo Asaas, com confirmação automática. Paga quem está conversando, seja ou não o paciente (pai, namorada); se a pessoa disser que outra pessoa vai pagar, a Sofia manda o link para ela repassar. Quando a terapia é para outro adulto, a venda segue igual, e o terapeuta chama o paciente; se ele não sabia ou não topou, a coordenadora resolve depois.

### Etapa 10 · Dados que faltam · texto fixo

Não há contrato. A Sofia pede só o que o Hamilton precisa e ainda não tem (a lista final é levantada pela equipe: `o-que-falta.md`) e confirma num resumo com [Tudo certo] [Corrigir] (`dados.nome_e_idade`, `dados.resumo`), antes do horário: o nome completo e a idade de quem vai fazer a terapia; para outro adulto, também quem o terapeuta chama primeiro.

- **Menor de 18 anos,** qualquer que seja a idade e quem quer que escreva: a Sofia avisa do termo de autorização, pede o nome completo de um responsável (`dados.responsavel`, `dados.responsavel_outra_pessoa`) e segue. O termo quem pede é o terapeuta, avisado por `equipe.menor_de_idade`. Quem não quer dar o nome do responsável, ou diz que os pais não podem saber, vai para a coordenadora (`outro`). O terapeuta chama o próprio menor, quando é ele que escreve; senão, quem escreve por ele.
- Quando a terapia é para outra pessoa, os dados são dela, a começar pelo nome. O resumo não repete o motivo da procura. Horário não entra aqui: tem etapa própria. A origem vem do link ou da lista (O que o código garante, no núcleo), sem a pergunta "como conheceu" de hoje.
- Quando a terapia é para outro adulto, a Sofia pergunta se o terapeuta chama o paciente direto ou fala primeiro com quem marcou (`dados.quem_chama`); no primeiro caso, pede o WhatsApp do paciente (`dados.whatsapp_paciente`). Se esse adulto não quiser começar, os dados dele são apagados, quando a coordenadora registra isso no Hamilton (a revisar na implementação). Vale também para quem foi só pelo horário, sem descoberta: é essa informação que decide a versão da mensagem do horário e quem o terapeuta chama. Quem marcou sabe melhor qual caminho funciona; um terapeuta ligar de surpresa para alguém que nem sabe da terapia pode constranger essa pessoa e expor quem marcou.

### Etapa 11 · Horário · conversa e código

Primeiro, a Sofia pergunta em que dias e períodos a pessoa costuma ter disponibilidade (`horario.dias`; na troca, `horario.disponibilidade`), aproveitando o que a descoberta já anotou; só então mostra uma lista curta (`horario.lista`), de até 3 horários livres no Hamilton, com o nome e o primeiro sobrenome de quem atende, filtrados por essa disponibilidade, pelas condições da descoberta, pela clínica e pela faixa. A lista nunca mostra duas opções no mesmo dia e horário. Para quem só pode começar mais adiante, a primeira data de cada horário não vem antes de `comeca_a_partir_de` (a revisar na implementação).

**Presencial** (decisão 40). A Sofia não sabe quem atende na sede e não procura sozinha. A pessoa pede em qualquer etapa da venda: `presencial.primeiro_pedido`, com o estudo do online, uma vez só; [Prefiro presencial], ou o estudo já dito, leva a `presencial.como_funciona`, que pergunta os dias. A venda segue para o que faltar (clínica, dados), e no lugar de `horario.dias` sai `presencial.na_fila`, com a pendência da coordenadora. No painel, ela escolhe entre os horários livres no Hamilton e toca em "Enviar" (`presencial.achamos`) ou em "Não achei" (`presencial.nao_achamos`). [Serve] reserva o horário, o terapeuta confirma e a cobrança sai, como no online; quem já pagou é marcado direto. O horário online que a pessoa tinha só é solto no [Serve]. Ocupado, ou se o terapeuta não pode, volta à coordenadora, com os dias que a pessoa disser. Escolher o online, em qualquer momento, fecha o pedido.

**Ordem da escolha.** A mesma ordem escolhe os 3 horários da lista e decide entre terapeutas com o mesmo dia e hora: restrições fortes (o que a pessoa disse que é obrigatório, `obrigatorio` da descoberta, como "não quero ser atendida por homem"), que na prática já tiram quem não cumpre; a clínica, com prioridade forte, para quem é da clínica-escola (inclusive nas faixas): primeiro quem não tem a tag Atende na Clínica Allos; a equipe da Clínica Allos, que fica para os casos da Clínica Allos, só entra quando os outros não completam a lista (decisão do Alan; a posição, logo depois das restrições fortes, e o alcance nas faixas: a revisar na implementação. É só prioridade: quem atende na Clínica Allos atende, de fato, mais pacientes na clínica-escola do que na Clínica Allos, e os textos que explicam as duas clínicas ficam como aprovados (Alan, 14/12)); restrições fracas (preferências, `preferencias`, como "queria alguém da psicanálise"); disponibilidade do terapeuta (distribuir os casos, sem lotar uns e deixar outros quase sem caso: Prioridade antes, Poucos horários por último); e a impressão que a Sofia teve na descoberta. As tags do Hamilton operam os critérios: Homem / Mulher, Abordagem, Atende presencial e Não atende X nas restrições; Atende na Clínica Allos na clínica (obrigatória para quem é da Clínica Allos; por último para quem é da clínica-escola); Prioridade e Poucos horários na disponibilidade.

**Se nada servir,** ela busca de novo, em até 3 rodadas de horário no total. Uma busca que não acha nenhum horário também conta como rodada: o modelo diz que não achou nesses dias e pede outros, sem a lista (a revisar na implementação); se ainda assim nada bater, diz que vai chamar a coordenadora (`horario.coordenadora`), que resolve (pendência no Hamilton).

**Depois da escolha,** quem ainda não pagou tem o horário reservado na Sofia (`horario.guardado`; etapa 9), e o terapeuta recebe `equipe.confirmar_horario`. [Posso atender] entrega a ele o contato (`equipe.posso_atender`), e ele já pode chamar. [Não posso atender], antes do pagamento, leva a pessoa a escolher outro (`horario.terapeuta_nao_pode`), e o link dela continua valendo; se ela pagou na mesma hora, `horario.preenchido_pago`. Quem já pagou, ou está numa troca, tem o horário marcado na hora: o sistema o reserva no Hamilton e passa o contato da pessoa ao terapeuta, que a chama para se apresentar e confirmar; se não der para começar já na primeira data, os dois combinam (`horario.reservado`, ou `horario.reservado_outro_adulto` quando o terapeuta chama outro adulto). O horário fica reservado até os dois fecharem; se mudar, o terapeuta atualiza. Se não fecharem, a pessoa volta à Sofia para outro horário ou outro terapeuta, e a devolução continua valendo.

**O terapeuta** recebe a notificação da Sofia quando o pagamento cai (`equipe.pode_chamar`, com [Já entrei em contato] [Não posso atender]; enquanto a Meta não aprova o modelo, e nos outros casos, `equipe.paciente_novo`, com [Vou chamar] [Não posso atender]). O aviso cria uma pendência no Hamilton.

- [Já entrei em contato] leva a `equipe.ja_entrei_em_contato`, e [Vou chamar], a `equipe.vou_chamar`; os dois fecham a pendência. Até o terapeuta contar outro dia, a primeira sessão é a do horário reservado; se ele conta à Sofia o dia que ficou, ela atualiza a data no Hamilton. A data certa importa porque a confirmação da sessão sai 2 horas depois do horário.
- [Não posso atender], depois do pagamento, leva a `equipe.nao_posso_atender` e vira chamado para a coordenadora. Se o terapeuta não puder atender alguém (por conhecer a pessoa, por exemplo), escreve para a Sofia, que passa para a coordenadora. O toque libera o horário reservado e cancela a confirmação da primeira sessão e as pendências desse aviso; a coordenadora escolhe outro terapeuta e marca no Hamilton como troca (com outro motivo, o fim do vínculo cancelaria a assinatura de quem já pagou), e o novo terapeuta recebe o aviso de paciente novo, com a confirmação contada do horário novo (a revisar na implementação).
- O mesmo vale para a troca de terapeuta antes da primeira sessão: o horário antigo é liberado, e a confirmação e as pendências dele caem; depois da primeira sessão, a troca não abre confirmação da sessão, porque não há novo contato depois dela (a revisar na implementação).
- Sem toque em 24 horas, a pendência vai para a coordenadora e o supervisor, juntos (`equipe.paciente_novo_sem_resposta`). Como as 24 horas são para responder à notificação, e não para chamar a pessoa, a mensagem à pessoa fica sem prazo. O [Vou ver] só mostra que alguém pegou o caso; quem resolver marca no Hamilton.
- **Atalho:** se a pessoa escrever dizendo que ninguém a chamou, a Sofia manda na hora o chamado para a coordenadora, sem esperar as 24 horas. Serve sobretudo quando a primeira data cai antes de o prazo acabar.
- **Até a primeira sessão** (a revisar na implementação), o que a pessoa escreve é lido pelo prompt de pagamento, dados e horário, que cuida também do atalho acima e de quem não conseguiu combinar com o terapeuta (volta à escolha do horário, como na troca); da primeira sessão em diante, pelo modo paciente, menos durante os contatos de acompanhamento. Numa troca, também depois da primeira sessão, quem lê o que a pessoa escreve enquanto a escolha do novo horário está aberta é o mesmo prompt; na troca da forma de pagar, enquanto a pergunta da forma está aberta.

**Quem pagou e só depois diz que vai começar mais tarde.** Se, já tendo pago e antes de escolher o horário, a pessoa disser que só pode começar a partir de uma data mais adiante (a mais de duas semanas, como na etapa 9), a Sofia registra a data, diz que o mês dela só começa a contar na primeira sessão e combina de chamá-la uma semana antes da data, que é o tempo de escolher o horário e de o terapeuta chamar (o modelo marca com `programar_retomada`; se a pessoa pede um dia para ser chamada, a chamada sai nesse dia); no dia, mostra os horários e a marcação segue dali, sem prender o horário de ninguém até lá. Depois da marcação, a data se combina com o terapeuta, como uma remarcação (a revisar na implementação). O vencimento dela muda como em Mensalidades. Para todos os outros, o vencimento continua sendo o dia do primeiro pagamento.

**Pagou e não terminou.** Quem parou nos dados ou no horário recebe um lembrete dentro das 24 h (`dados.lembrete`, `horario.lembrete_disponibilidade` ou `horario.lembrete_lista`), que repete o que ficou pendente, com os botões. Quem ainda não pagou recebe só ele. De quem já pagou, sem resposta até 24 horas depois do lembrete (ou, com a janela fechada, do `pagamento_recebido_horario`, porque aí o lembrete não pode sair), vira pendência da coordenadora (a contagem pelo `pagamento_recebido_horario`: a revisar na implementação). É o único caso em que a Sofia insiste, porque a pessoa já pagou.

### Etapas 12 e 13 · Depois da primeira sessão e aos 60 dias

Em `acompanhamento.md`.

---

## 3. Fora da sequência

- **Mensagem de preço** · texto fixo, a qualquer momento em que a pessoa perguntar (`preco.na_apresentacao`, `preco.antes_da_apresentacao`). Se ela perguntar antes da apresentação, a última frase avisa que a explicação vem depois de a Sofia entender o que ela procura. Depois, a conversa segue na etapa em que estava. Depois da decisão, a pergunta de valor é respondida pelo prompt das objeções com `preco.valores`.
- **Quem volta a escrever** · depois de um fechamento do contato dos 60 dias, de uma devolução ou do fim do vínculo, quem já fez a descoberta e não está em terapia na Allos vai direto para a apresentação, com o que contou já registrado (enquanto o registro existir, pelos prazos de guarda de `nucleo/lgpd.md`): a Sofia só confirma, numa frase, se ainda é aquilo que a traz. Quem não fez a descoberta, ou diz que o que a traz mudou, recomeça pelo aviso. A frase de confirmação é do prompt da identificação. Vale, por exemplo, para quem recebeu a oferta para voltar ou para começar no contato dos 60 dias. Antes de um fechamento, a conversa retoma da etapa em que parou, pelo estado da conversa. (A devolução e o fim do vínculo: a revisar na implementação.)

---

## 4. Paciente em atendimento · modo paciente

**Novo.** Hoje, quem já é paciente dá o nome e vai para a coordenadora (`ja_paciente`). Agora a Sofia cuida de três coisas, porque fazem parte da venda nova:

1. **Trocar de terapeuta:** vai para a escolha de horário, e a coordenadora recebe o chamado para avisar o terapeuta anterior. Quem paga faixa troca entre os terapeutas com as tags da faixa (Prioridade, ou Prioridade e Novato); sem nenhum, a coordenadora resolve.
2. **Pagamento:** segunda via, trocar cartão por Pix ou o contrário.
3. **Pedido de devolução da primeira mensalidade:** a Sofia passa na hora para a coordenadora, com o protocolo (Pagamento, abaixo; `chamar_coordenadora` com o motivo `devolucao`, em qualquer etapa depois do pagamento, pela regra do prompt da voz da terapia), avisando a pessoa de que o estorno vai ser feito e o comprovante chega por ali (`paciente.devolucao`).

Remarcar se combina direto com o terapeuta (fato 27: faltas, viagens e remarcações a pessoa combina com ele): a Sofia diz isso e só chama a coordenadora se a pessoa não conseguir falar com ele. O resto (parar, reclamar) continua indo para a coordenadora. Quando o vínculo é encerrado no Hamilton, por qualquer motivo que não seja troca de terapeuta, o código cancela a assinatura e a autorização do Pix Automático (a troca não cancela: a revisar na implementação).

Prompt em `prompts/paciente.md` (escrito, a revisar na implementação). Textos: `paciente.segunda_via`, `paciente.valor` e `paciente.devolucao`; a troca de terapeuta usa os do horário, e a troca da forma de pagar, os do pagamento. **Conferir:** como o Asaas troca a forma de pagar de uma assinatura, para o link que a Sofia manda.

---

## 5. Equipe · modo equipe

**Muda** (hoje modo terapeuta). Passa a reconhecer supervisores e a coordenadora e a receber as respostas às pendências. Na confirmação da sessão, lê o que a equipe escreve: decide se a sessão foi remarcada, se aconteceu ou se não foi resolvida, responde com as próprias palavras, pede a data quando falta e, quando não foi resolvida, registra assim, e o sistema chama a coordenadora, a não ser que tenha sido ela a responder (detalhes em `acompanhamento.md`). Pedido de férias continua igual.

Prompt em `prompts/equipe.md` (escrito, a revisar na implementação). Os motivos que a terapia põe no chamado para a coordenadora estão nos textos fixos da terapia.

---

## 6. Mensalidades

**Hoje.** A mensalidade é acertada depois da primeira sessão gratuita, numa conversa da Sofia (`cobranca.md`): cartão por link do Asaas, debitado todo mês sozinho, ou Pix na chave CNPJ, com comprovante mandado na conversa todo mês e conferido pela coordenadora.

**Agora.** O Asaas confere sozinho quem pagou. Uma semana depois do vencimento sem pagamento, terapeuta, supervisor e coordenadora são avisados juntos, com a mesma mensagem. Tudo isso depende de a equipe implementar bem a ligação com o Asaas.

**O vencimento (V)** é o dia do primeiro pagamento, todo mês.

**Exceção: quem paga e só depois diz que só pode começar mais adiante** (etapa 11). O primeiro mês dessa pessoa conta a partir do dia em que a terapia começa. Assim que a Sofia registra a data em que ela pode começar, o código passa a próxima cobrança para um mês depois dessa data; quando a primeira sessão é marcada, para um mês depois da sessão. Exemplo: pagou em 14 de dezembro e só pode começar em março; a primeira sessão fica para 4 de março; a próxima cobrança vence em 4 de abril, e não em 14 de janeiro. O Asaas gera a cobrança seguinte com antecedência (por padrão, 40 dias antes do vencimento), e mudar a data da assinatura não muda a cobrança já gerada: o código muda também a data dela, ou a apaga para a assinatura gerar de novo, nas três formas de pagar (a revisar na implementação). **Conferir:** como fazer isso em cada forma, inclusive se o Pix Automático aceita mudar a data depois de autorizado.

1. **Na venda.** O código manda o link do checkout; o cliente e a assinatura nascem no pagamento, e o código os liga à ficha (núcleo, Asaas). A pessoa paga a primeira mensalidade no Pix, podendo autorizar ali mesmo o Pix Automático, ou no cartão.
2. **Todo mês, no dia V.** O Asaas gera a cobrança. Pix Automático e cartão são debitados sozinhos. Quem paga o Pix mês a mês precisa receber o código do mês. Ponto de partida: a Sofia manda no dia do vencimento, de manhã, para a pessoa ter o dia todo para pagar, pelo modelo `pix_do_mes` (`mensalidade.pix_do_mes`). **Conferir:** quem cuida do Asaas na equipe pode trocar isso por um jeito melhor que o Asaas ofereça, desde que valham as mesmas regras: uma mensagem só por mês, nenhum aviso de atraso e nada com cara de cobrança de banco. Questão de dinheiro é questão clínica: o que não for pago vira mensalidade em aberto.
3. **V + 7 dias sem pagamento: os três ao mesmo tempo,** pelo modelo `mensalidade_em_aberto` (`mensalidade.em_aberto`). O mesmo texto vai para os três. [Já foi pago] (`mensalidade.ja_foi_pago`; para a coordenadora, `mensalidade.ja_foi_pago_coordenadora`) vira pendência da coordenadora, que confere no Asaas e no banco. [Tô ciente] leva a `mensalidade.to_ciente`. Resposta escrita no lugar do botão vai para o modelo do modo equipe.
4. **Quando o pagamento cai,** a pendência fecha sozinha e o Hamilton mostra a mensalidade como paga. Não há aviso: o terapeuta confere no Hamilton antes de falar com o paciente, como o aviso de mensalidade em aberto pede.

Continua valendo a regra de hoje: a Sofia nunca fala com o paciente sobre interromper o atendimento. Uma semana cobre esquecimento e as tentativas do cartão, que terminam dois dias depois do vencimento. O prazo fica no painel. Na Allos, nenhum aviso de atraso vai ao paciente; se algum aviso do Asaas fica ligado depende de como a equipe resolver o código do Pix mês a mês.

**Conferência manual.** Se tudo funcionar, no máximo uma vez por mês.

**Mensalidade que continua em aberto.** O que acontece (pausa das sessões, encerramento) e depois de quanto tempo, o clínico combina com a pessoa na primeira sessão, como as faltas, porque dinheiro é questão clínica.

---

## 7. Análise semanal (no lugar do revisor; prioridade menor)

**O que a análise faz.** Organiza os dados da venda e dos clínicos, pensa sobre eles e deixa tudo pronto para quem quiser consultar. Os alertas são uma parte disso, não o centro. O nome é "análise semanal", e não "supervisor", para não confundir com os supervisores da clínica.

**Os dados que ela organiza**

- **Venda:** funil por etapa, comparado com as quatro semanas anteriores (a etapa que mais piorou é o gargalo da semana); objeções mais frequentes; para cada argumento, quantas pessoas seguiram para o pagamento ou para as faixas depois dele (só com 20 usos ou mais; limiar proposto, a aprovar quando a análise entrar); escolhas entre clínicas e faixas; conversão por origem; quem recebeu o link de pagamento e não pagou; tamanho e espera das filas de R$ 200 e R$ 150, que são o sinal para trazer mais gente para atender.
- **Clínicos,** cada um comparado com a média da própria clínica: trocas pedidas depois da primeira sessão; problemas relatados sobre o clínico no contato pós-sessão; primeiras sessões que não aconteceram; saídas antes dos 60 dias, com o motivo dado pela pessoa; devoluções, com o que a coordenadora ouviu na ligação; melhora aos 60 dias; confirmações respondidas no prazo.

**O que ela produz**

- **Uma leitura da semana:** o que mudou, onde a venda travou, hipóteses para isso e o que vale olhar de perto. Para isso, o modelo lê uma amostra das conversas perdidas na etapa-gargalo e uma amostra das falas da Sofia contra as regras dos prompts (o que o revisor fazia, agora depois e por amostra). Ela lê a conversa da apresentação em diante, sem nome nem telefone, que o código mascara, como a página de detalhes promete ("sempre sem nome"); da descoberta, só números (tamanho, onde parou), pela promessa da descoberta. Os motivos de saída e o que a coordenadora ouviu nas devoluções entram do mesmo jeito, sem nome (a revisar na implementação). No custo de não fazer, a parte escrita a partir da descoberta aparece mascarada.
- **Respostas a quem consultar.** A coordenadora e os supervisores perguntam (no painel e, se fizer falta, pelo WhatsApp da equipe), e ela responde a partir dos dados organizados. Cada supervisor só vê os próprios supervisionados.
- **Alertas sobre clínicos.** Só com pelo menos 8 pacientes com aquele dado (limiar proposto, a aprovar quando a análise entrar), e só quando o intervalo de 90% do clínico fica inteiro do lado pior da média da clínica. Assim, amostra pequena não vira alerta, e um clínico só é apontado quando a diferença dificilmente é acaso.

| Média da clínica | Não gera alerta | Gera alerta |
|---|---|---|
| 15% de trocas depois da primeira sessão | 3 trocas em 10 pacientes | 4 em 10; 6 em 20 |
| 60% de melhora aos 60 dias | 4 melhoraram em 10 | 3 em 10 |

**Prioridade.** Entra por último na implementação. Os eventos do funil e os dados dos contatos são gravados desde o primeiro dia, então ela já encontra histórico quando entrar.

---

## 8. O que o código garante

As garantias do núcleo valem aqui. As da terapia:

- **Sai:** valor do desconto pelo painel (não há desconto negociado; as faixas saem das tags do Hamilton).
- **Novo:**
  - faixa, como preço, só sai por texto fixo;
  - R$ 200 e R$ 150 sempre aparecem; a vaga de cada um sai das tags do Hamilton (Prioridade para o R$ 200; Prioridade e Novato para o R$ 150); sem vaga, viram fila de espera, e a cobrança só sai quando a vaga abre;
  - o valor que a pessoa viu fica valendo para ela por 60 dias depois do primeiro preço mostrado, mesmo que o painel mude; depois, vale o painel, com a decisão mostrada de novo, e, se a pessoa contestar, a Sofia chama a coordenadora. Por isso o [Me relembra] da retomada combinada repete os mesmos valores;
  - marcação só com pagamento confirmado pelo Asaas, ou com o comprovante em conferência pela coordenadora (anexo e comprovante, no núcleo);
  - um horário só é reservado para uma pessoa de cada vez;
  - nenhum argumento do banco se repete na conversa;
  - "conversa", para o pitch e para os argumentos, é a venda aberta de uma pessoa: vale enquanto ela não fecha e recomeça depois de um fechamento do contato dos 60 dias, de uma devolução ou do fim do vínculo;
  - o pitch acontece uma vez por conversa, com no máximo três argumentos, e, até o fim dele, a pessoa já ouviu a frase do trabalho (pela resposta ao botão, antes; por escrito, no fechamento; ou numa mensagem anterior);
  - **no máximo duas vezes:** a Sofia diz à mesma pessoa que ajuda a escolher mesmo fora da Allos no máximo duas vezes, contando todas as conversas. Um campo por pessoa conta quantas vezes ela ouviu a ideia: abaixo de dois, o texto sai com a frase e soma um; com dois, sai a versão sem ela. Quem escolhe a versão é o código. Cada texto fixo com essa ideia tem uma versão sem ela: a segunda retomada, a resposta a [Opções fora da Allos], o fechamento do pitch de quem chegou escrevendo, o lembrete das objeções e os fechamentos dos 60 dias. Não contam o botão [Opções fora da Allos], a indicação dos lugares de fora e a resposta quando a pessoa pergunta se a Sofia indica lugares de fora;
  - com o paciente, a Sofia só inicia contato nos três momentos combinados (a venda, depois da primeira sessão e aos 60 dias), quando a própria pessoa pediu (retomada combinada), quando abre a vaga de quem está numa fila (R$ 200 ou R$ 150), quando o pagamento cai com a janela fechada e a conversa ainda espera por ele (`pagamento_recebido_horario`) e, para quem paga o Pix mês a mês, no dia do vencimento, sempre no horário de envio; na transição, os pacientes atuais recebem uma vez o `migracao_asaas`;
  - quem recebe `vaga_aberta` e não começa (não pode agora, não precisa mais ou não responde até o prazo) sai da fila e não é procurado de novo;
  - pedido de avaliação no máximo uma vez por pessoa, e nunca junto com o de indicação;
  - o que a descoberta registrou não vai para o Hamilton nem para o terapeuta;
  - o valor por sessão vem do painel ("uns R$ 60", "uns R$ 120", "uns R$ 35"), nunca calculado: o código de hoje divide a mensalidade por 4 e daria R$ 62.

---

## 9. Prompts e textos

- **Novo · Prompts da terapia:** aviso e escolha, para o que a pessoa escreve nessa etapa (escrito, a revisar na implementação, `prompts/aviso.md`); descoberta (pronto, com mudanças pontuais a revisar na implementação, `prompts/descoberta.md`); objeções (pronto, com mudanças pontuais a revisar na implementação, `prompts/objecoes.md`); faixas (escrito, a revisar na implementação, `prompts/faixas.md`); pagamento, dados e horário, para o que a pessoa escreve nessas etapas e até a primeira sessão (escrito, a revisar na implementação, `prompts/pagamento-dados-horario.md`); acompanhamento (pronto, com mudanças pontuais a revisar na implementação, `prompts/acompanhamento.md`); modo paciente e modo equipe (escritos, a revisar na implementação, `prompts/paciente.md` e `prompts/equipe.md`). O bloco de referência das abordagens (escrito, a revisar na implementação, `prompts/abordagens.md`) vai junto com os prompts da descoberta e das objeções, depois da voz da terapia. O que cada um que falta precisa ter está no próprio arquivo.
- **Novo · Voz da terapia** (`prompts/voz-da-terapia.md`): o bloco que a terapia acrescenta ao prompt de voz do núcleo, em todas as etapas dela. Tem as regras da voz que são só da terapia (a frase do trabalho, horário, começar mais tarde, deficiência, pedidos de avaliação e de indicação, o que a Sofia faz com o que a pessoa conta, as regras de uso da base de hoje).
- **Novo · Textos fixos da terapia** (`textos-fixos.md`) e **banco de argumentos** como dado (`argumentos.md`): cada argumento com identificador, objeção a que responde e texto, na ordem de preferência dentro de cada grupo. O estado registra os que já foram usados, e nenhum se repete na mesma conversa; o modelo só recebe os que ainda valem para a pessoa.
- **Muda · Textos fixos de hoje.** Os do encaminhamento perdem a proposta de duas opções, o aceite do terapeuta e o "nada é cobrado antes da primeira sessão" (`TEXTO_MENSALIDADE_DEPOIS` sai).
- **Sai:** `pesquisa-conducao.txt`; `pesquisa-entrada.md`; `pesquisa-primeira-sessao.md`; `pesquisa-reencaminhamento.md`; `pesquisa-encerramento.md`; `pesquisa-extracao.txt`; `cobranca.md` (depois da transição: `implementacao/troca.md`).
- **Fatos.** A terapia usa os Fatos do núcleo; o que depende de cada fato está no fim de `nucleo/fatos-da-allos.md`.

---

## 10. Estado da conversa e eventos

**Campos que a terapia acrescenta ao estado:** para quem é a terapia (`para_quem`) e, quando é para outra pessoa, quem é o paciente, a idade e se ele sabe e topa; o que a descoberta registrou (`motivo`, `terapia_anterior`, `obrigatorio`, `preferencias`, `sinais`); notas e formulação; `aviso_60_dias`; clínica e faixa; objeções e argumentos já usados; se o pitch já aconteceu; quantas vezes a pessoa ouviu a frase do trabalho; os valores que ela viu e quando; quando a pessoa disse que só pode começar mais adiante, a partir de quando (`comeca_a_partir_de`, registrado pela descoberta ou por `registrar_condicao`); a condição e o lugar que ela disse (presencial, cidade); as indicações de fora que ela recebeu, com o nome curto (para a pergunta dos 60 dias); a fila em que está; quem o terapeuta chama. Os campos de cada contato de acompanhamento estão em `acompanhamento.md`.

**Eventos:** clínica, faixa, objeção e argumento, além dos do núcleo.

---

## 11. Hamilton

**O que a Sofia passa a ler**

- **Novo · Agenda:** horários livres de cada terapeuta para paciente novo, em dia. É dela que sai a lista da etapa 11, e horário livre vale como reserva, com a proteção descrita em "Marcação".
- **Novo · Perfil de cada terapeuta:** em que clínica atende (clínica-escola, ou clínica-escola e Clínica Allos, como a tag: toda a equipe da Clínica Allos também atende na clínica-escola), gênero, faixa de idade, abordagem, temas com experiência, que idades atende, número de casos combinados e tags.
- **Novo · Tags dos terapeutas** (a equipe confere se falta alguma importante): Homem / Mulher; Abordagem; Atende presencial; Atende na Clínica Allos; Não atende X (por exemplo, criança); Poucos horários (casos atuais acima de 75% dos casos combinados); Prioridade (casos atuais abaixo de 50% dos casos combinados); Novato (manual). Poucos horários e Prioridade saem da conta do próprio Hamilton, mas podem ser trocadas à mão: por exemplo, quem combinou 9 casos e atende 4 pede para não receber mais no mês seguinte, porque vai se casar e mudar, e passa de Prioridade para Poucos horários. Tag colocada à mão que não bate com a definição padrão ganha um sinal. Ao passar o mouse sobre uma tag, aparece a explicação dela, porque com o tempo as pessoas esquecem o que cada uma quer dizer e o nome nem sempre é óbvio; o mesmo recurso vale para outros pontos do Hamilton. Os textos das explicações estão em `hamilton-tags.md`. A troca manual não tem prazo: o sinal já lembra que ela é temporária, e um fim automático confundiria. As tags servem à escolha do terapeuta (etapa 11) e às faixas: o R$ 200 depende de terapeuta com Prioridade; o R$ 150, de terapeuta com Prioridade e Novato.
- **Novo · Primeira sessão:** data e hora, remarcação e registro de que aconteceu. Para quem pagou e só pode começar mais adiante, é a data marcada que acerta o vencimento no Asaas (Mensalidades).
- **Novo · Vínculo:** ativo ou encerrado, com motivo, e a situação de cada paciente no 60º dia.

**O que a Sofia passa a escrever**

- **Muda · Cadastro.** Passa a ser feito depois do pagamento, com clínica, faixa, valor, forma de pagamento, dia de vencimento e o identificador do cliente no Asaas. Deixa de levar motivo, observações e preferência de terapeuta (hoje `motivo_busca`, `observacoes` e `preferencia_terapeuta`): pela promessa, o que a pessoa contou fica na Sofia.
- **Novo · Marcação** da primeira sessão na agenda do terapeuta, e o vínculo.
- **Novo · Troca:** encerra o vínculo com motivo "troca" e marca com o novo terapeuta. A assinatura continua a mesma, ligada ao vínculo novo (a revisar na implementação). Antes da primeira sessão, a troca libera o horário antigo, e a confirmação e as pendências dele caem.
- **Novo · Situação do pagamento de cada mês,** vinda do Asaas, para a clínica ver quem está em dia.
- **Sai · Contrato na venda nova.** O Hamilton deixa de gerar o documento e o link para quem chega; os contratos de quem já é paciente seguem como estão.

**O que muda no uso**

- A coordenadora deixa de escolher terapeuta e horário para cada paciente novo; sai o pedido de encaminhamento.
- **Muda · Marcação.** Hoje: pedido de encaminhamento no Hamilton, a coordenadora escolhe terapeuta e horários, proposta com duas opções, aceite do paciente, aceite do terapeuta. Agora: lista de horários livres e escolha direta. Horário livre no Hamilton vale como reserva, e o terapeuta, que recebe o contato da pessoa, a chama e confirma com ela. Reaproveita a reserva de horário e o tratamento de horário ocupado que já existem (`encaminhamento.py`).
- O terapeuta deixa de aceitar cada encaminhamento: recebe o contato da pessoa com o horário reservado e a chama para se apresentar e confirmar (prazos na etapa 11). Agenda e perfil em dia viram obrigação: sem isso, a Sofia oferece horário que não existe. Mesmo com a agenda em dia, um compromisso de última hora pode não entrar a tempo, e é para isso que serve a proteção.
- A "Avaliação" que o Hamilton cria na primeira consulta passa a ser um dos dois sinais do contato pós-sessão (o outro é a resposta do terapeuta à confirmação). A criada no fim do vínculo deixa de ser usada.
- A Clínica Allos muda de definição: de "só psicólogos formados" para professores, supervisores e os estagiários e alunos da pós mais bem avaliados.

**Conferir**

- Se a primeira sessão só é registrada depois de acontecer; se a remarcação atualiza a agenda; se o fim do vínculo é registrado em dia; se dá para separar "não começou" de "saiu".
- Se o cadastro do paciente menor tem o campo do responsável (nome e WhatsApp).
- Se existe o dado de quem atende criança. Se existir, menor de 11 deixa de ir para a coordenadora e entra no filtro da etapa 11.
- Se a resposta do terapeuta à confirmação registra a sessão no Hamilton ou fica só na Sofia.
- Os itens do Hamilton do acompanhamento (`acompanhamento.md`, Hamilton).

---

## 12. Modelos da Meta

A regra de quando há modelo, e os do núcleo (crise e chamado para a coordenadora), estão no núcleo. Os da terapia:

- **Novo · Para pacientes:** `pos_primeira_sessao`, `sessenta_dias` (um só para os três grupos, já com a primeira pergunta da medida, sem botões) e `sessenta_dias_lembrete` (3 dias depois, para quem não respondeu: diz que é a última vez e por que a Allos pergunta); `vaga_aberta`, para chamar quem está numa das filas (R$ 200 ou R$ 150), com a vaga reservada até as 21h do dia seguinte; `pix_do_mes`, para quem paga o Pix mês a mês, com o código do mês, no dia do vencimento; `pagamento_recebido_horario` (utilidade), só quando o pagamento cai com a janela fechada e a conversa ainda espera por ele: diz que o pagamento chegou e leva aos dados e ao horário; `migracao_asaas`, para os pacientes atuais passarem à assinatura do Asaas. **Conferir:** se o checkout do Asaas pode voltar ao WhatsApp com texto pronto, o que reabre a janela e dispensa o `pagamento_recebido_horario` na maior parte dos casos.
- **Novo · Para a equipe:**
  1. **Confirmação da primeira sessão** (terapeuta, supervisor e coordenadora, um de cada vez): sem ela, a Sofia não fala com o paciente depois da sessão, e a pergunta sai 2 h depois do horário, quando quase nunca há janela aberta. Um modelo para os três níveis (`confirmacao_primeira_sessao`).
  2. **Mensalidade em aberto** (os três juntos): o terapeuta precisa conversar com o paciente, 7 dias depois do vencimento. Um texto só para os três.
  3. **Paciente novo** (terapeuta): ele precisa saber para chamar o paciente. Botões [Vou chamar] [Não posso atender].
  4. **Paciente novo sem resposta** (coordenadora e supervisor, juntos): o terapeuta não interagiu com o aviso de paciente novo em 24 horas.

  O chamado para a coordenadora (do núcleo) recebe, da terapia, estes motivos: devolução (na hora, com o protocolo), paciente em risco contado pela equipe (a qualquer hora), problema contado num contato de acompanhamento (só avisa), pagou e não terminou, troca de terapeuta, terapeuta que não pode atender, horário que não bate e primeira sessão que não aconteceu e não foi resolvida.

---

## 13. Pagamento

A ligação com o Asaas é do núcleo. Na terapia:

- **Muda · Pix.** Sai a chave CNPJ fixa, com comprovante conferido pela coordenadora. Entra o Pix de cada cobrança, que se confirma sozinho. A Sofia oferece primeiro o Pix Automático: a pessoa autoriza no pagamento da primeira cobrança, e os meses seguintes são debitados sozinhos. Quem não autorizar paga o Pix mês a mês. O cartão fica disponível, sem destaque.
- **Novo · Fim do vínculo.** Quando o vínculo é encerrado no Hamilton, por qualquer motivo que não seja troca de terapeuta, o código cancela a assinatura e a autorização do Pix Automático: o fato 29 promete que, avisou, a cobrança para. **Conferir:** ao remover uma assinatura, o Asaas apaga também as cobranças vencidas, inclusive uma mensalidade em aberto.
- **Novo · Mensalidade em aberto:** em Mensalidades.
- **Muda · Devolução da primeira mensalidade.** Sempre acontece, assim que a pessoa pede. O protocolo:
  1. A Sofia diz à pessoa que o estorno vai ser feito e que o comprovante chega por ali, e manda na hora para a coordenadora a mensagem com o protocolo.
  2. A coordenadora faz o estorno no Asaas e cancela a assinatura.
  3. Ela manda o comprovante para a pessoa, com um convite para uma ligação, para entender a insatisfação em detalhe.
  4. Registra o que ouvir, com uma categoria; isso entra na análise semanal. Ela avisa o terapeuta, e o vínculo é encerrado.
- **Novo · Preços no Asaas:** um por clínica e faixa.
- **Sai:** desconto negociado (`oferecer_desconto` e o piso do painel) e `registrar_forma_pagamento` (a escolha vira botão).

---

## 14. Painel

- **Novo · Configuração da terapia:** preços das clínicas e das faixas, com o valor por sessão ao lado de cada mensalidade; as faixas, que seguem as tags do Hamilton (sem interruptor: a troca manual das tags resolve); prazos da cobrança; prazo da ligação da devolução; links (o do Google para deixar avaliação, o da página do Google com as notas, playlist, tabela de honorários, consulta do CRP); ordem do banco de argumentos; interruptores da frase do Google, da frase dos vídeos e da frase da fila ("mas ela costuma andar bem rápido"); marcadores dos valores (`mensalidade_clinica_allos`, `sessao_clinica_allos`, `mensalidade_clinica_escola`, `sessao_clinica_escola`, no lugar de `{{PRECO_CLINICA_ALLOS}}`, `{{PRECO_TERAPIA}}` e `{{PRECO_TERAPIA_SESSAO}}`); limiares e destinatários da análise semanal.
- **Muda · `{{PRECO_CLINICA_ALLOS}}`:** deixa de dizer "só psicólogos formados".
- **Sai:** piso de desconto; `{{PARCELAS_MAX}}`, que nenhum prompt usa.
- **Novo · Tela:** a análise semanal.

---

## 15. Rotina da equipe

- **Terapeutas.** Mantêm agenda e perfil em dia no Hamilton; respondem ao aviso de paciente novo em 24 h e chamam a pessoa para se apresentar e combinar a primeira sessão, como hoje, contando a data à Sofia ou marcando no Hamilton; respondem à confirmação da primeira sessão em 24 h; conversam com o paciente quando a mensalidade fica em aberto.
- **Supervisores.** Segundo nível da confirmação da sessão (três dias). São avisados junto com a coordenadora quando um supervisionado não responde ao aviso de paciente novo em 24 h, e junto com o terapeuta quando a mensalidade de um supervisionado fica em aberto. Recebem os alertas da análise semanal sobre os próprios supervisionados e podem consultá-la.
- **Coordenadora da clínica** (hoje, a Thainá). Deixa de fazer o encaixe de cada paciente novo e de conferir comprovante de Pix. Passa a fazer o estorno das devoluções assim que pedidas, mandando o comprovante com o convite para uma ligação. Na terapia, avisa o terapeuta na devolução e na troca. Recebe também o horário que não bate depois de três rodadas; junto com o supervisor, o paciente novo sem resposta do terapeuta. O que ela faz no núcleo e na neuro está nas especificações deles.
- **Até a análise semanal existir,** alguém da equipe confere toda semana a espera das filas do R$ 200 e do R$ 150, porque a frase "costuma andar bem rápido" depende disso (se a espera crescer, desliga o interruptor dela no painel), e, uma vez por mês, as avaliações do Google. Recebe a análise semanal.
- **Quem decide a Clínica Allos:** o critério de "mais bem avaliados" e de quanto em quanto tempo a lista é revista. A análise semanal pode dar parte dos dados.
- **Quem mantém as tags e o número de casos combinados** de cada terapeuta no Hamilton: é deles que saem a escolha do terapeuta e a vaga nas faixas (Prioridade para o R$ 200; Prioridade e Novato para o R$ 150).
- **Quem mantém a lista de encaminhamento externo** (dois serviços nacionais e uma clínica-escola por capital, na planilha "Clínicas-escola por capital (Sofia)") e a confere de tempos em tempos, também pelo que as pessoas contam no contato dos 60 dias. E quem cuida do banco de pessoas de confiança, na aba de mesmo nome: quem convida, quem colhe a autorização de cada pessoa e quem confere o CRP.

---

## 16. Fora do sistema

- **Não há contrato terapêutico nem página de termos.** Antes de cobrar, a Sofia já diz o preço, que é mensal e que a primeira mensalidade é devolvida se a pessoa não gostar; faltas, como parar e o jeito de trabalhar ficam com o clínico, na primeira sessão.
- **Link do Google** para avaliação.
- **Playlist do YouTube** com atendimentos simulados de quem atende na Clínica Allos.
- **Lista de encaminhamento externo:** planilha "Clínicas-escola por capital (Sofia)" (https://claude.ai/artifact/8iwN1XGtiq28ft5tgdzzjE), com as abas Nacionais e Capitais (faixa de até R$ 100; a de Capitais serve também para presencial) e Pessoas de confiança (só presencial). Antes de entrar no ar, a equipe confere por telefone cada lugar da lista. Cada pessoa só entra no banco depois de autorizar a indicação e o envio do contato.
- **Link da consulta do CRP** que mostra a inscrição ativa da Allos como pessoa jurídica, para a objeção sobre CRP.
- **Link da tabela de honorários** do CFP e da Fenapsi, para o argumento `tabela_honorarios`.
- **Consulta ao CRP-MG:** garantia de devolução, pedido de avaliação e vídeos.

---

## 17. Sai do código de hoje

- **Modos pesquisa e cobrança.** A pesquisa de entrada some; a da primeira sessão vira o contato pós-sessão; a da troca de terapeuta vira o fluxo de troca do acompanhamento; a de encerramento some, e o motivo da saída vai para o contato dos 60 dias. A conversa de cobrança depois da primeira sessão some, porque a primeira mensalidade é paga na venda.
- **Pesquisa de encerramento.** Quando o vínculo terminava no Hamilton, a Sofia fazia uma pesquisa de nove perguntas, com quatro notas que eram o "depois" da pesquisa de entrada. Sai junto com ela. O que tinha de útil foi para o contato dos 60 dias: quem saiu responde, depois das notas, o que a fez parar, com um botão [Prefiro não dizer]. A oferta de outro terapeuta já estava no fechamento dos 60 dias.

---

## 18. Laboratório

Personas da terapia, além das do núcleo: por objeção, inclusive quem vai decidir com alguém e quem já fez terapia e não deu certo; por caminho (para outra pessoa, menor de idade, "Só pelo horário", preço logo de cara, fala ambígua sobre risco). A grade avalia a descoberta e as objeções em todas elas, com piso de qualidade em qualquer persona. E confere se a ponte da descoberta avisou que a Sofia volta de vez em quando, porque é desse aviso que depende o contato dos 60 dias.
