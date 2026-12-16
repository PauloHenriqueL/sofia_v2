# Revisão minuciosa do passo 0 · 14 de dezembro de 2026

Pedida pelo Alan depois dos erros da neuro e da cobrança. Cada correção aplicada, com o antes e o depois, está em `revisao-aplicada.md`. Os achados originais do revisor estão em `revisao-independente.md`.

## Como foi feita

1. Um revisor que não fez o trabalho leu os 13 arquivos inteiros, linha por linha, e comparou com os prompts da Sofia de hoje (6 de dezembro). Achou 61 pontos.
2. Conferi cada achado contra os arquivos (dois deles também na fonte externa: a documentação do Asaas e o resumo da meta-análise do argumento do online) e acrescentei 13 meus.
3. Conferi as 84 marcas de decisão ("(Alan, ...)", "aprovado em", "decidido em") contra as decisões das conversas.
4. Rodei as varreduras: nomes de ferramentas, modelos, botões e marcadores entre arquivos; valores e contas; referências; e as citações aprovadas, antes e depois de cada mudança.
5. O resultado da LGPD chegou durante a revisão e entrou junto.

## O que estava errado no meu trabalho

1. **Descartar sem decisão** (o mesmo erro da neuro). Além da neuro, sumiriam, pela regra "nada é herdado sem estar escrito": o modelo que a coordenadora usa para voltar a falar com o paciente depois de 24 h; os limites gerais da Sofia ("O que você NÃO faz"); as regras de escrita ("Como você fala"); duas regras de uso da base (supervisão uma vez por conversa, não indicar abordagem) e as descrições das abordagens; os caminhos da prefeitura sem vínculo; partes do pedido de férias; a resposta a "por que é mensal?"; e a cobrança de quem foi cadastrado antes da troca.
2. **Ler errado uma decisão:** a cobrança aplicada a todo mundo; duas marcas "(Alan, ...)" presas a detalhes meus.
3. **Contradição entre arquivos:** anexo; semana de folga (que ficou de fora) ainda citada; projeto custeado contra "marcação só com pagamento"; perfil "só Clínica Allos" contra a decisão aprovada; "quem volta a escrever" contra "retoma pelo estado"; valor da neuro contra "preço só por texto fixo"; regra dos nomes contra o nome do terapeuta nas mensagens; lista contra botões nos horários; DDD contra o lugar dito; Hamilton "basta" e "não basta" na mesma página; a frase "mesmo fora da Allos" indo para a voz sem o limite das duas vezes.
4. **Lacunas que travariam a Sofia:** pagamento que cai com a janela de 24 h fechada; CPF exigido pelo Asaas antes de criar o cliente; assinatura que ninguém cancela quando a pessoa para; transição sem caminho de cobrança e sem mensagem de migração.
5. **Erros de fato:** datas dos exemplos com o dia da semana errado (17/12/2026 é quinta); fato 4 com "ninguém tira lucro", a ideia que você achou estranha no argumento 24; a Casa Emanuel no fato que vai ao modelo antes da autorização.

## O que foi corrigido

Os textos aprovados para paciente não foram tocados, menos as datas dos exemplos do horário e a bolha 1 do pagamento, trocada pela versão aprovada na LGPD.

**Voltou o que funcionava (escrito por extenso, com a origem):**
1. Neuro, com o fluxo de hoje inteiro (seção 2.2).
2. `inicio_contato_allos`, para a coordenadora retomar com o paciente fora da janela.
3. Limites gerais, regras de escrita e regras de uso de hoje, na voz; descrições das abordagens como bloco de referência.
4. Caminhos da prefeitura: vínculo não confirmado leva ao atendimento normal; projeto não identificado vai para a coordenadora; vínculo registrado no cadastro.
5. Pedido de férias completo no modo equipe.
6. Por que a mensalidade é mensal (fato 24) e os links do site e do Instagram (painel).
7. Quem foi cadastrado antes da troca segue com a cobrança de hoje até esse grupo acabar.
8. Lembrete para quem some nas primeiras etapas, a partir do lembrete geral de hoje.

**Contradições desfeitas:** todas as da lista acima, cada uma alinhada à decisão que já existia.

**Lacunas fechadas por consequência direta** (confira; se alguma não for o que você quer, eu volto):
1. `pagamento_recebido`: modelo da Meta só para quando o pagamento cai com a janela fechada.
2. Checkout do Asaas com nome e CPF preenchidos por quem paga, sem CPF na conversa (como a LGPD decidiu); cada pagador é um cliente, ligado à ficha.
3. Quando o vínculo é encerrado no Hamilton, o código cancela a assinatura e a autorização do Pix Automático.
4. `migracao_asaas` para os pacientes atuais, com a coordenadora respondendo as dúvidas.
5. Depois do [Vou chamar]: sem data da primeira sessão registrada até a data do horário reservado, a pendência vai para a coordenadora e o supervisor.
6. Menor que só aparece nos dados: a Sofia pede que o responsável entre em contato e segue com ele; se ninguém seguir, a conversa é apagada e a primeira mensalidade é devolvida.
7. [Vamos retomar] retoma a pergunta da etapa em que a pessoa pediu para ser chamada.
8. [Foi remarcada] sem data segue a regra do [Não aconteceu]; "pagou e não terminou" vira pendência 24 h depois do lembrete.
9. Listas de fora filtradas pela idade; sem lugar para a idade, a coordenadora.
10. Antes de cobrar, o código confere a idade registrada (criança com menos de 11 anos vai para a coordenadora).
11. Até a análise semanal existir, alguém confere a espera das filas toda semana.

**LGPD aplicada:** aviso de IA sem a frase da OpenAI; bolha 1 do pagamento nova; contrato fora (a etapa 10 virou "Dados que faltam"); duas regras novas na voz; seção 3.10 com o resumo e o arquivo do resultado (`sofia-lgpd-resultado.md`) como fonte da página de detalhes; laboratório sem conversas reais; recusa do contato dos 60 dias; dados do adulto que não quer começar apagados; desistir só da descoberta; caminho para uma pessoa. A neuro não ganhou o aviso de IA, pelo critério do resultado (nada entra por causa da lei se a lei não exige).

## Para você decidir

### Importantes

1. **Quando a fila do R$ 200 e do R$ 150 abre.** Hoje, a vaga sai das tags, e a Prioridade é calculada sozinha pelo Hamilton (menos de 50% dos casos combinados). Quando "volta a ter vaga", o `vaga_aberta` vai para todos da fila, e quem responde no prazo "tem a vaga garantida". Problemas: basta um terapeuta cair abaixo de 50% para abrir vaga, o que contradiz "as vagas abrem em grupo, quando a Allos traz mais gente"; com 20 pessoas na fila e 3 vagas, as 20 ouvem que têm vaga reservada; e quem chega agora pode ouvir "Tem vaga, sim!" com gente esperando. **Proposta:** o `vaga_aberta` só sai quando os casos livres dos terapeutas com as tags cobrem a fila inteira; enquanto houver fila, quem chega entra nela; cada reserva aberta desconta dos casos livres até vencer.
2. **Contato dos 60 dias de quem ainda espera para começar.** Hoje, ele sai 60 dias depois da descoberta, e quem não começou recebe "Você chegou a começar terapia em algum lugar?" e a oferta para começar. Caem nesse grupo quem pagou e começa em março, quem combinou ser chamado perto de uma data distante e quem está na fila: para quem pagou, a pergunta é absurda; para quem está na fila, contradiz o "quando a vaga abrir, eu te chamo"; e a medida compara o antes com um depois sem terapia. **Proposta:** para essas pessoas, o contato espera e sai 60 dias depois da primeira sessão, se começarem na Allos, ou 60 dias depois de saírem da fila sem começar.
3. **Quem pagou e só começa daqui a meses.** Pela sua decisão de hoje, a Sofia registra a data, diz que o mês só conta da primeira sessão, e a marcação segue. Mas a lista curta mostra horários desta semana, e o horário escolhido fica preso na agenda do terapeuta por meses. **A)** Marcação agora, com a lista a partir da data; o horário fica preso até lá. **B)** Marcação perto da data: a Sofia combina de chamar a pessoa uns dias antes e só então mostra os horários. Recomendo B.
4. **Três frases aprovadas que ficaram erradas.**
   - a) A bolha 1 nova do pagamento (LGPD) termina em "E, se não gostar, a gente devolve.", e a bolha 2 aprovada abre com "Lembrando que, se você não gostar, a gente devolve esse valor." **Proposta:** a bolha 2 começa em "Como prefere pagar?".
   - b) A primeira frase dos dados fala do contrato, que saiu: "Recebi o seu pagamento. Agora só preciso de uns dados pro contrato, e aí a gente acha o seu horário." **Proposta:** "Recebi o seu pagamento. Agora só faltam uns dados, e aí a gente acha o seu horário."
   - c) O lembrete ao terapeuta sem resposta abre com "Ontem avisei". Se o envio passar para a manhã seguinte (janela das 9h às 21h), "ontem" vira mentira. **Proposta:** "{{Ontem}} avisei", com o código escrevendo "Ontem" ou o dia da semana.
5. **Mensalidade em aberto sem contrato.** O contrato diria o que acontece (pausa, encerramento) e depois de quanto tempo, e saiu com a LGPD. **A)** O clínico combina isso na primeira sessão, como as faltas, o que segue o "dinheiro é questão clínica". **B)** Uma regra da Allos, igual para todos, que a equipe aplica. Recomendo A.

### Menores (cada uma com a minha recomendação)

6. **Remarcar, no modo paciente.** Hoje vai para a coordenadora, mas o fato 27 diz que remarcação se combina direto com o terapeuta. Recomendo: a Sofia diz isso e só chama a coordenadora se a pessoa não conseguir falar com ele.
7. **Validade do valor que a pessoa viu.** Hoje vale para sempre, mesmo que o painel mude. Recomendo 60 dias depois do primeiro preço mostrado (cobre o "mês que vem" e a volta depois dos 60 dias); depois, vale o painel, com a decisão mostrada de novo.
8. **Urgência.** "Quem disse que é urgente vê primeiro os horários mais próximos" não está na ordem que você aprovou para escolher os 3 horários, e nenhum campo registra urgência. Como os horários são semanais, todos caem nos próximos 7 dias. Recomendo tirar a frase.
9. **Fato 31** ("não há reembolso por convênio"). Plano com livre escolha pode reembolsar atendimento particular, dependendo do plano e de quem atende. É verdade que ninguém consegue reembolso, ou a frase vira "o reembolso depende do plano de cada pessoa"?
10. **Seleção na apresentação.** A seção 9 diz que a apresentação vai dizer que todos passam pela mesma seleção; nenhum fato diz isso, e professores e supervisores talvez não tenham passado. Confirma, ou fica "quem atende na clínica-escola passou pela seleção"?
11. **Pós-sessão de adulto marcado por outro adulto**, quando o terapeuta chama o próprio paciente. Hoje o contato vai para quem marcou. Recomendo que vá para o paciente, que é quem decide se continua.
12. **Troca de terapeuta de quem paga faixa.** Recomendo que siga as mesmas tags da faixa (Prioridade; Prioridade e Novato); sem terapeuta com a tag, a coordenadora.
13. **O que é "uma conversa"** para o pitch e os argumentos não se repetirem. Hoje não está dito se quem volta um mês depois ouve tudo de novo. Recomendo: por pessoa, enquanto a venda está aberta, recomeçando depois de um fechamento dos 60 dias.
14. **Critério da Clínica Allos** aparece de três jeitos ("mais bem avaliados pelos pacientes", "os supervisores e os pacientes avaliam", "acumularam boas avaliações"). Recomendo alinhar ao fato 11 (supervisores e pacientes avaliam).

## Conferido e certo

1. As 84 marcas de decisão batem com as decisões, menos as duas corrigidas.
2. As garantias do código de hoje estão todas na seção 3.2 (ficam, mudam ou saem, cada uma com o motivo).
3. Valores e contas: mensalidades, valores por sessão e faixas batem entre arquivos.
4. Nomes de ferramentas, modelos, marcadores e botões batem entre arquivos; nenhum botão passa de 20 caracteres.
5. O argumento do online ("47 estudos... quase não encontrou diferença") é verdadeiro pela leitura normal: a meta-análise comparou vídeo e presencial e achou diferença desprezível.
6. O prompt do acompanhamento e as tags do Hamilton não tinham problema.
