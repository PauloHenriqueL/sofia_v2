# Revisão dos itens "a revisar na implementação" da Sofia-2

Montado em 15/12/2026 a partir de `implementacao/revisao-do-alan.md` (a lista por fase) e de
`o-que-falta.md`, seção 2 (o contexto de cada item). Onde uma decisão nossa (A1–A36, no
`demandas.md` do Hamilton) muda o item, ela aparece em **Muda com**.

Os itens 43 e 92 de `o-que-falta.md` só resumem as mudanças em material que o Alan já tinha aprovado, o 88 junta correções de arquivos que carregavam a regra antiga, e o 90 é um ajuste no teste da proteção do pacote; cada assunto está no item da fase. O que a revisão final mudou no caminho principal está nos próprios itens e no parágrafo "Revisão final" da seção 2.

## Fase 1 · Núcleo: dados, montagem e garantias

- [ ] **18. Ferramentas novas, com nomes provisórios**
  `conferir_pagamento` (o "já paguei" escrito), `registrar_dados`, `registrar_disponibilidade`, `enviar_segunda_via`, `trocar_forma_pagamento`, `registrar_primeira_sessao`, `confirmar_sessao` e `resolver_pendencia`; e o motivo `devolucao` na chamada da coordenadora.

- [ ] **21. Ferramentas gerais em toda chamada**
  O prompt de voz manda chamar a coordenadora quando a pessoa pede uma pessoa e registrar os pedidos sobre dados, em qualquer etapa, mas a descoberta não tinha essas ferramentas. Toda chamada ao modelo passa a levar `acionar_crise`, `chamar_coordenadora` e `registrar_pedido_dados` (núcleo, "Como cada chamada ao modelo é montada").

- [ ] **57. Valor barrado**
  Não estava dito o que acontece quando a checagem barra um valor escrito pelo modelo: ele refaz a resposta, sem o valor, uma vez; se a nova resposta ainda trouxer valor, a frase com o valor é cortada.


## Fase 2 · Mecanismos do núcleo

- [ ] **1. Prompt de voz**
  (`nucleo/prompts/voz.md`). Refeito a partir de princípios, a pedido do Alan ("nada de colchão de retalhos"): seis princípios, cada um com o motivo, e as práticas como consequência. Decisões de Claude dentro dele: no máximo uma exclamação por mensagem, e só em cumprimento, agradecimento, despedida ou boa notícia (a partir do "cuidado com o uso desnecessário de !"); saíram a regra das três bolhas para explicação longa e a do valor sozinho na linha, porque preço agora só sai por texto pronto.

- [ ] **8. Crise**
  (`nucleo/textos-fixos.md`, Crise): a mensagem à pessoa, com o CVV, o SAMU e o 190, e a frase do chamado de crise para a coordenadora.

- [ ] **9. Chamado para a coordenadora**
  (`nucleo/textos-fixos.md`, Chamado para a coordenadora; as frases da terapia em `fluxos/terapia/textos-fixos.md`, Paciente novo): um modelo só, "Oi, {{nome}}! Aqui é a Sofia, da Allos. {{quem}} {{motivo}}. A conversa está no painel.", com uma frase pronta por motivo. Na devolução, a frase leva o protocolo.
  **Muda com:** A33: o chamado vai pelo `alerta_thaina` (paciente + motivo), já aprovado.

- [ ] **11. Lembrete das primeiras etapas**
  (`nucleo/textos-fixos.md`): o de hoje, sem o "Você ainda tem interesse?" e sem os botões, seguido da pergunta em que a pessoa parou.

- [ ] **13. Textos de hoje reescritos**
  (`nucleo/textos-fixos.md`, Textos da Sofia de hoje que ficam): áudio que não abriu, arquivo, mensagem sem texto (reação a uma mensagem não tem resposta), falha do modelo, mensagem enquanto a conversa espera a coordenadora, volta da Sofia ("Aqui é a Sofia de novo, a assistente virtual da Allos."), botão do lembrete de agenda e reconhecimento pelo telefone.

- [ ] **14. Número com mais de um cadastro**
  A especificação mandava perguntar quem está escrevendo; a pergunta passou a ser "É sobre o atendimento de quem?", porque o número pode ser de uma mãe com dois filhos em terapia, e ela não é nenhum dos dois (`nucleo/especificacao.md`, Reconhecimento).

- [ ] **20. Nome no reconhecimento**
  Quando o número da ficha é do responsável (paciente de 11 a 17 anos, por exemplo), a Sofia cumprimentaria a mãe com o nome do filho. O nome passa a ser o de quem tem aquele número na ficha; sem ele, "Oi!". E a pergunta de quando há mais de uma ficha perdeu "cadastro", palavra que o prompt de voz tira das conversas com pacientes: "Vi que este número está ligado a mais de uma pessoa. É sobre o atendimento de quem?"

- [ ] **28. Crise de quem vai ser atendido**
  A definição só cobria o risco de quem escreve: a mãe que conta que a filha de 15 anos disse que vai se matar não acionava a crise. Agora vale também para quem vai ser atendido.

- [ ] **29. Paciente em risco contado pela equipe**
  O chamado comum para a coordenadora, à noite, esperaria até as 9h. Ganhou o motivo `risco`, que sai a qualquer hora.

- [ ] **30. Depois da crise**
  Nada dizia quando a crise acaba. Ela passa a conversa para a coordenadora, como os outros chamados que passam a conversa, até ela devolver (na revisão final saiu o modo de crise, em que a Sofia ficava com a pessoa até alguém assumir).

- [ ] **31. Quem fica com a conversa depois de um chamado**
  Não estava definido. Os chamados que a Sofia abre falando com a pessoa passam a conversa para a coordenadora; os outros (pagamento que não aparece, troca, terapeuta que não pode atender, pagou e não terminou, sessão não resolvida) só avisam, e a Sofia segue. No modo equipe, nenhum passa.

- [ ] **36. Chamados de áudio, arquivo e falha**
  Não tinham a frase do motivo: "mandou um áudio que não deu para abrir", "mandou um arquivo", "ficou sem resposta, porque a Sofia teve um problema".

- [ ] **39. Apagar o que contou**
  Quem pedia para apagar o que contou na descoberta continuava tendo isso usado no pitch, porque o encarregado tem até 15 dias. O código para na hora de mandar isso ao modelo.

- [ ] **42. Definição de crise na descoberta, nas objeções e no acompanhamento**
  ganhou "Vale também quando ela conta isso de quem vai ser atendido."

- [ ] **44. Crise de outra pessoa**
  A definição cobria quem escreve e quem vai ser atendido. Quem contasse que a irmã está trancada no quarto dizendo que vai se matar, ou a mãe de um paciente adulto que saiu de casa dizendo isso, não acionava a crise. Agora vale para qualquer outra pessoa de quem quem escreve fala: quem vai ser atendido, quem já é atendido, alguém próximo. Mudou também a linha que entrou no item 42.

- [ ] **45. Crise de quem é da equipe**
  O modo equipe dizia que o protocolo não é para a equipe: uma estagiária que escrevesse às 23h que vai se matar geraria um chamado comum, que espera as 9h. Agora, risco de quem escreve é crise, em qualquer modo.

- [ ] **46. Lista de palavras de crise**
  Não estava dito o que a lista de hoje (`SINAIS_CRISE`) dispara. Ela fica e tem o mesmo efeito da ferramenta: uma crise só, com a mesma mensagem e o mesmo chamado.

- [ ] **47. Ameaça de outra pessoa**
  A definição de crise inclui quem está em perigo agora, mas a mensagem só trazia CVV e SAMU: quem escrevesse "meu ex está na porta dizendo que vai me matar" não receberia o 190. A mensagem ganhou "Se alguém está te ameaçando, liga pra polícia, no 190."

- [ ] **48. Quando o lembrete não sai**
  Só o lembrete das objeções tinha exceções. Saíam lembretes com a conversa na coordenadora (inclusive a lista de horários que não serviu), junto com uma retomada já marcada, depois de "desisti" e para quem só pediu informação de estágio e recebeu o link. A regra foi para o núcleo, simples: o lembrete não sai com a conversa na coordenadora, com retomada marcada, depois de "não vou seguir" ou sem pergunta pendente.

- [ ] **49. Criança com menos de 11 anos**
  O registro da idade levava ao aviso de IA ao mesmo tempo que a coordenadora era chamada: a mãe lia que a coordenadora ia falar com ela e, logo depois, os botões do aviso. A conversa fica com a coordenadora, e, enquanto está com ela, nenhum texto de etapa sai.

- [ ] **50. A volta da conversa**
  A conversa só voltava para a Sofia quando a coordenadora a devolvia no painel. Se ela só fechasse o chamado, a pessoa seguia sem resposta, e as respostas aos contatos seguintes só chegavam ao painel. Fechar o chamado no Hamilton também devolve a conversa.

- [ ] **74. Variáveis dos modelos da Meta**
  A Meta recusa variável com quebra de linha, variável vazia, modelo que começa ou termina com variável e duas variáveis lado a lado. O código põe toda variável numa linha só; {{nome}} é o de quem conversa com a Sofia; no chamado para a coordenadora, {{quem}} e {{motivo}} vão numa variável só.
  **Muda com:** A33: o chamado vai pelo `alerta_thaina`, com outras variáveis.

- [ ] **75. Mensagem com a conversa na coordenadora**
  "A coordenadora já está sabendo" seria falso à noite, quando o chamado espera as 9h. Ficou: "A sua mensagem chegou pra coordenadora da clínica. Ela fala com você por aqui mesmo."

- [ ] **76. Chamado do comprovante**
  A frase dizia "mandou um comprovante", e o chamado também nasce de um "já paguei" sem arquivo: ficou "disse que pagou, e o pagamento não aparece no Asaas". Para quem já é paciente, o prazo dessa pendência é antes do aviso de mensalidade em aberto, porque não há primeira sessão.

- [ ] **78. Áudio que não abriu**
  A guarda manda apagar o áudio assim que transcrito, e o que não abriu é justamente o que a coordenadora precisa ouvir. Fica até ela fechar o chamado.

- [ ] **81. Leitura na identificação**
  A resposta escrita à pergunta sobre o atendimento ("é sobre o Pedro") e a confirmação de quem volta depois de um fechamento não tinham quem lesse. Ficaram com o prompt da identificação.

- [ ] **87. Criança com menos de 11 anos: um chamado só**
  O chamado é do modelo, como o prompt diz; o código só abre um se ainda não houver.

- [ ] **89. Página de detalhes**
  Duas frases ficaram desatualizadas com as correções: a dos áudios ganhou "o que não dá pra transformar em texto, assim que a coordenadora da clínica escuta"; e a do menor ficou "Se ninguém seguir, a conversa é apagada", porque, se o responsável segue, ela não é.


## Fase 3 · Integrações

- [ ] **15. Trocas**
  A troca de terapeuta usa os textos do horário, e o aviso ao novo terapeuta sai sem "e já pagou a primeira mensalidade". A troca da forma de pagar usa a pergunta da forma e os links do pagamento; falta conferir como o Asaas faz essa troca numa assinatura.
  **Muda com:** A2, A19: troca entre Pix Automático e cartão; o Claude testa no sandbox como o Asaas faz.

- [ ] **25. Troca de terapeuta e assinatura**
  Encerrar o vínculo no Hamilton, por qualquer motivo, cancelava a assinatura, e a troca encerra o vínculo antigo: quem trocasse deixaria de ser cobrado. A troca não cancela, e a assinatura passa para o vínculo novo.
  **Muda com:** A15, A23: a troca não cancela; no fim do vínculo, a coordenação cancela à mão, com pendência que fecha pelo webhook.

- [ ] **53. Começar mais tarde depois de pagar: a cobrança já gerada**
  O Asaas gera a cobrança seguinte 40 dias antes do vencimento, e mudar a data da assinatura não a muda: quem pagou em 14/12 e só começa em março seria cobrado em 14/1, mesmo tendo ouvido que o mês só conta na primeira sessão. O código muda também essa cobrança; a equipe confere como.
  **Muda com:** O Claude testa no sandbox se dá para mudar a data da cobrança já gerada.


## Fase 4 · Terapia: a venda

- [ ] **2. Voz da terapia**
  (`fluxos/terapia/prompts/voz-da-terapia.md`). Reorganizada pelos mesmos princípios, com a frase do trabalho numa seção própria. Tem a regra do pedido de devolução: a Sofia chama a coordenadora, sem perguntar o motivo (decisão do Alan; a frase é de Claude).

- [ ] **3. Faixas**
  (`fluxos/terapia/prompts/faixas.md`). Como a Sofia lê o valor que a pessoa escreve: vale a faixa mais alta que ela diz que cabe no mês; um valor entre duas faixas vai para a de baixo; quem fala em valor por sessão é comparado com o valor por sessão; "nada" vira até R$ 100. Se o valor que ela diz cobre o normal, a Sofia oferece a clínica-escola. Quem, na vaga aberta, só pode começar mais adiante sai da fila, como quem toca em [Agora não dá], e a Sofia confere a vaga perto da data. Se nenhum lugar de fora serve, a coordenadora é chamada.

- [ ] **4. Pagamento, dados e horário**
  (`fluxos/terapia/prompts/pagamento-dados-horario.md`). Para o que a pessoa escreve nessas etapas: o que responde ao passo pendente vale como o toque; outra coisa se responde, e a Sofia volta ao passo. Antes do pagamento, ela não insiste. A pergunta dos dias e períodos parte do que a descoberta anotou, com no máximo uma pergunta a mais. Decisão de Claude: o prompt vale até a primeira sessão, e não só até a marcação; nesse intervalo, quem diz que ninguém a chamou faz a Sofia chamar a coordenadora na hora, e quem não conseguiu combinar com o terapeuta volta à escolha do horário, como numa troca.
  **Muda com:** A7, A17: nome, CPF e CEP de quem paga vêm antes do link, não depois do pagamento.

- [ ] **5. Abordagens**
  (`fluxos/terapia/prompts/abordagens.md`). Feito a partir da base de hoje. Saíram "quatro grandes linhas" (os fatos já marcavam como desatualizado), "primeira sessão gratuita" (não existe mais), "mais profundo" e "de aprofundamento" (dão a entender que uma abordagem vale mais que outra), "todas têm resultado comprovado" e o vínculo como "o que mais pesa" (afirmações maiores do que a evidência). A resposta sobre a melhor abordagem usa a frase do argumento do vínculo, já aprovada.

- [ ] **10. Pagamento e dados**
  (`fluxos/terapia/textos-fixos.md`, Pagamento e Dados que faltam): o aviso de pagamento recebido quando a conversa já esfriou (modelo da Meta, com a frase aprovada dos dados e o botão [Vamos lá]); o pedido de dados (para si, só a idade; para outra pessoa, nome completo e idade); o resumo para conferir, com [Tudo certo] [Corrigir].
  **Muda com:** A7, A17, A24: o pedido de dados muda de lugar (antes do link); depois de pagar, só faltam os dados de quem faz a terapia, se não for quem paga.

- [ ] **16. Lembrete dos dados**
  Volta o passo em que a pessoa parou (o pedido ou o resumo), e não sempre o resumo, porque quem parou antes de dar os dados não tem resumo.
  **Muda com:** A17: o passo dos dados de quem paga entra antes do link.

- [ ] **17. Aviso ao terapeuta quando quem marcou é outro adulto**
  Ficou "{{nome}}, que fez a marcação", sem o artigo "a", que errava para um homem.

- [ ] **19. Valor para quem paga faixa**
  (`preco.valores_faixa`). No pagamento, quem perguntasse "quanto é?" recebia os valores das duas clínicas, e não o da faixa dela. A versão nova é a frase aprovada do "Tem vaga, sim!", com o valor por sessão: "Na clínica-escola, fica R$ {{faixa}} por mês pra você, uns R$ {{sessão da faixa}} por sessão."

- [ ] **23. Quem saiu da fila e volta**
  A mensagem promete "eu vejo se ainda tem vaga", mas o prompt das faixas não dizia como conferir, e a Sofia podia mandar a pessoa direto para o pagamento sem vaga. Agora ela usa o botão da faixa, que confere a vaga de novo.

- [ ] **24. Pagamento recebido com a conversa parada**
  Quem mandou comprovante e já seguiu para os dados podia receber, quando o pagamento aparecesse, "Agora só faltam uns dados", já tendo terminado. O aviso só sai quando a conversa ainda espera o pagamento.
  **Muda com:** A24: com a janela aberta, a Sofia confirma na conversa; fechada, usa `pagamento_recebido`.

- [ ] **26. Quem só pode começar mais tarde e ainda não escolheu a clínica**
  No dia da retomada, a pessoa escolhia e, como a data continuava registrada, voltava às objeções, sem nunca chegar ao pagamento. Na revisão final, o desvio passou a acontecer uma vez só por venda (item 62).

- [ ] **27. Resposta escrita no aviso de IA e na escolha**
  (`fluxos/terapia/prompts/aviso.md`, novo). Ninguém lia o que a pessoa escrevia nessa etapa ("pode perguntar", "vocês guardam o que eu falar?"), e a conversa travava. Um prompt curto: a escolha escrita vale como o toque e fica registrada do mesmo jeito; a dúvida se responde, e a escolha volta.

- [ ] **33. Começar mais tarde depois da marcação**
  A regra de chamar uma semana antes deixava o horário do terapeuta reservado sem ele saber. Depois da marcação, a data se combina com o terapeuta, como uma remarcação.

- [ ] **34. Nome completo nos dados**
  Sem checkout (pagamento em conferência) ou com outra pessoa pagando, não havia de onde tirar o nome completo de quem faz a terapia. Nesses casos, o pedido inclui o nome: "Me passa o seu nome completo e a sua idade?"
  **Muda com:** A17: o nome completo de quem paga já vem antes do link.

- [ ] **35. Preferência de abordagem nas objeções**
  Ia para a mesma ferramenta das condições obrigatórias e podia virar filtro. Fica registrada como preferência.

- [ ] **37. Sem data registrada até o horário reservado**
  A pendência do aviso de paciente novo só fechava quando o terapeuta contava a data. Como, no caso mais comum, a primeira sessão é no próprio horário reservado, ele não registra nada, e a pendência subiria para a coordenadora e o supervisor de quase todo paciente novo. Na revisão final, o toque em [Vou chamar] fecha a pendência, e a primeira sessão é a do horário reservado até o terapeuta contar outro dia; se não aconteceu, a confirmação da sessão, duas horas depois do horário, já mostra.

- [ ] **38. Ferramentas que faltavam**
  Combinar o dia de chamar e passar de terapia para avaliação neuropsicológica (ou o contrário) em todas as etapas da venda; "Me chama depois" nas faixas e no pagamento.

- [ ] **40. Horário reservado**
  (texto do Alan): "pelo número dela" e "os dois" estavam fixos; com terapeuta homem, saía "ele vai te chamar... pelo número dela", e com duas mulheres, "os dois". Viraram marcadores (`{{dela}}`, `{{os dois}}`); com terapeuta mulher e paciente homem, o texto sai igual (de onde vem o gênero do paciente: item 73).

- [ ] **52. Quem pagou com a janela fechada**
  A pendência de quem pagou e não terminou contava do lembrete, que só sai com a janela aberta: quem pagasse dias depois de receber o link e não respondesse ao aviso de pagamento recebido ficaria sem ninguém, e o mês seguinte seria cobrado. Com a janela fechada, as 24 horas contam do aviso de pagamento recebido.
  **Muda com:** A24.

- [ ] **54. Devolução e fim do vínculo**
  A conversa retomava da etapa em que estava: quem recebesse a devolução e escrevesse "recebi, obrigada" ouviria o pedido da idade, como se ainda tivesse pago. A devolução e o fim do vínculo encerram a venda, como o fechamento dos 60 dias: quem volta recomeça pela apresentação, se fez a descoberta, ou pelo aviso.
  **Muda com:** A15, A23: o fim do vínculo avisa a coordenação, que cancela a assinatura à mão.

- [ ] **55. Reserva da faixa vencida**
  Quem tocasse na forma de pagar depois do fim da reserva receberia o link da faixa sem conferir a vaga, furando a fila. Com a reserva vencida, qualquer toque ou mensagem passa antes pela conferência da vaga.

- [ ] **56. Valor nas faixas**
  Depois do "Tem vaga, sim!" ou da vaga aberta, quem perguntasse quanto fica por sessão ficava sem resposta: o modelo não escreve valor, e o prompt das faixas não tinha como mandar o texto pronto. Ganhou `enviar_valores`, só com vaga no R$ 200 ou no R$ 150.

- [ ] **59. Terapeuta que não pode atender, e troca antes de começar**
  O toque em [Não posso atender] não liberava o horário: no dia, a confirmação da sessão ia para quem recusou. O toque libera o horário e cancela a confirmação e as pendências desse aviso; a coordenadora escolhe outro terapeuta e marca como troca (com outro motivo, o fim do vínculo cancelaria a assinatura de quem já pagou), e o novo terapeuta recebe o aviso de paciente novo. O mesmo vale para a troca antes da primeira sessão.

- [ ] **60. Busca de horário sem resultado**
  Paciente da Clínica Allos, da faixa de R$ 150 ou que só pode sábado de manhã podia receber "Achei estes horários pra você:" sem horário nenhum. A busca vazia não manda a lista: o modelo diz que não achou nesses dias e pede outros, e ela conta como rodada.

- [ ] **61. Lista e data de começo**
  Quem pagou e só pode começar em 2/3 é chamado uma semana antes e via horários "a partir de 25/02". A primeira data de cada horário não vem antes da data de começo.

- [ ] **62. Quem só pode começar mais tarde: quando a data adia a cobrança**
  Qualquer data registrada adiava a cobrança, inclusive um "só consigo a partir de segunda", e a regra de qual retomada desligava o desvio (itens 26 e 85) era complicada. Na revisão final, mais adiante quer dizer a mais de duas semanas: com a data mais perto, a pessoa paga como todo mundo, e a lista de horários começa nela. E o desvio acontece uma vez só por venda: a escolha seguinte, no dia combinado ou antes, se ela preferir pagar já, vai direto ao pagamento ou à conferência da vaga. Depois de pagar, também só a data a mais de duas semanas muda o vencimento.
  **Muda com:** A9: o vencimento é o dia do 1º pagamento.

- [ ] **63. Retomada depois do fechamento do pitch**
  Quem pedia para ser chamada depois do fechamento ouvia de novo "já se decidiu entre as duas clínicas?", com a Clínica Allos de volta, o que o caminho do valor não faz. Volta ao fechamento.
  **Muda com:** A33: a chamada combinada vai pelo `inicio_contato_allos`.

- [ ] **64. Menor de idade que procura para si**
  Na identificação não havia como registrar isso, e o aviso de IA saía; nos dados, nada parava a venda: uma menina de 16 anos que pagasse seguiria até o terapeuta. A identificação registra o menor, e a venda não segue; nos dados, a Sofia pede o responsável e chama a coordenadora, que acerta com ele.

- [ ] **69. Frase da fila**
  O registro jurídico diz que "mas ela costuma andar bem rápido" sai se a espera crescer, mas não havia como tirá-la. Ganhou um interruptor no painel.

- [ ] **70. Horário e dados para outra pessoa**
  A esposa que marca para o marido respondia "em que dias fica melhor pra você?" com a agenda dela. Os dois textos do horário e o lembrete dos dados ganharam versão para outra pessoa.

- [ ] **71. Quem o terapeuta chama, quando o paciente é menor**
  O terapeuta lia "Chama Maria" sem saber que Maria é a mãe. Fica "Maria, responsável por Pedro".

- [ ] **72. Nome do paciente antes dos dados**
  "Vamos escolher onde {{paciente}} vai começar a terapia?" sairia "onde filha vai começar". Antes do nome, vale como a identificação registrou, com o possessivo: "a sua filha".

- [ ] **73. "Os dois" e "as duas"**
  Faltava dizer de onde vem o gênero do paciente. O do terapeuta vem da tag; o do paciente, dos dados, quando o nome ou o vínculo deixa claro; sem ele, "os dois".

- [ ] **79. Itens 22 e 24 completos**
  A especificação ainda dizia que o modo equipe chama a coordenadora quando a sessão não foi resolvida (o prompt diz que é o sistema: dois chamados, ou nenhum) e que o pagamento recebido sai sempre que cai com a janela fechada. As duas regras ficaram iguais em todos os arquivos.

- [ ] **80. Preferência de abordagem nas objeções**
  (item 35): a ferramenta das objeções não tinha o campo "obrigatório ou só preferência". Ganhou.

- [ ] **82. Tabela de honorários repetida**
  A `tabela_honorarios` pode sair como argumento solto e também faz parte da sequência do valor: quem perguntasse "por que custa isso?" e depois dissesse "não cabe" ouviria o mesmo argumento de novo. Se ela já saiu, a sequência segue sem ela.

- [ ] **83. Adulto que não quis começar**
  Os dados dele são apagados, mas ninguém dizia quando: é quando a coordenadora registra isso no Hamilton.

- [ ] **85. Qual retomada desliga o desvio da cobrança**
  Nada distinguia a retomada pela data de começo das outras. Na revisão final, a distinção saiu: o desvio acontece uma vez só por venda (item 62).

- [ ] **86. Quem marca a chamada de quem pagou e começa mais tarde**
  Três arquivos diziam coisas diferentes. É o modelo, com `programar_retomada`, uma semana antes da data, ou no dia que a pessoa pedir.
  **Muda com:** A9, A33: a chamada vai pelo `inicio_contato_allos`.


## Fase 5 · Terapia: depois da venda

- [ ] **6. Modo paciente**
  (`fluxos/terapia/prompts/paciente.md`). A Sofia resolve o prático: troca de terapeuta, link da mensalidade, troca da forma de pagar, valor e vencimento. Passa para a coordenadora: parar a terapia (sem perguntar o motivo), reclamação, nota fiscal, pedido de pagar menos ou de mudar de clínica e devolução. Remarcação e dificuldade para pagar ficam com o terapeuta, porque dinheiro é questão clínica. Por conta própria, ela nunca fala em pausar ou encerrar o atendimento.

- [ ] **7. Modo equipe**
  (`fluxos/terapia/prompts/equipe.md`). O pedido de férias segue o de hoje, regra por regra. A Sofia registra as respostas escritas às pendências (confirmação da sessão, data da primeira sessão, mensalidade em aberto) e passa o resto para a coordenadora. Decisões de Claude: se alguém da equipe conta que um paciente está em risco, a coordenadora é chamada na hora (o protocolo de crise é para quando quem escreve está em risco); quando é a própria coordenadora que escreve, a Sofia não a chama, e o que não for pendência se resolve no painel ou no Hamilton.

- [ ] **12. Respostas à equipe e ao paciente**
  (`fluxos/terapia/textos-fixos.md`, Mensalidades e Modo paciente): a resposta ao [Tô ciente] da mensalidade em aberto; a mensagem do pedido de devolução ("Vou chamar a coordenadora da clínica, que faz a devolução e te manda o comprovante por aqui mesmo."); o link da mensalidade em aberto; o valor e o dia do vencimento.

- [ ] **22. Sessão que não aconteceu**
  O modo equipe chamava a coordenadora pelo motivo genérico, e a tabela dos motivos tinha uma frase própria para esse caso; ela podia receber dois chamados. Agora o registro da sessão como não resolvida já faz o sistema chamar a coordenadora, com a frase pronta.

- [ ] **32. Troca depois da primeira sessão**
  A resposta sobre dias e horários ia para o modo paciente, que não tem as ferramentas do horário, e a troca parava. Durante a troca, quem lê é o prompt do horário; o mesmo vale para a pergunta da forma de pagar. Na revisão final: depois da primeira sessão, a troca não abre confirmação da sessão, porque não há novo contato depois dela.

- [ ] **41. Prompt do acompanhamento**
  não tinha ferramenta para registrar resposta escrita no lugar de botão nem para adiar o contato, e mandava seguir quando a pessoa recusa por escrito, que a especificação aprovada encerra. Ganhou `como_botao`, `programar_retomada` e um parágrafo ("Adiar e recusar").

- [ ] **51. Problema contado depois da primeira sessão**
  Pela regra do item 31, o chamado tirava a Sofia do contato no meio: a pessoa que tocasse em [Quero trocar] ficava sem resposta. Esse chamado ganhou motivo próprio (`problema`, "contou um problema no atendimento: {{resumo}}"), que só avisa, e a sequência segue.

- [ ] **58. Mensalidade paga**
  A especificação dizia que a Sofia avisa quando a mensalidade em aberto é paga, mas não havia texto, e o modelo para isso tinha saído por decisão. Saiu a frase: o Hamilton mostra, e o aviso de mensalidade em aberto pede para conferir lá.
  **Muda com:** A13: os lembretes de mensalidade são da Sofia; nenhum aviso pago do Asaas.

- [ ] **65. Contato que captura tudo**
  Quem nunca respondeu ao contato depois da primeira sessão e, um mês depois, pedisse o link do Pix cairia no prompt do acompanhamento, que não manda link. Assunto que o contato não resolve fecha o contato e vai para o modo paciente, ou, para quem não está em terapia na Allos, segue como quem volta a escrever. Na revisão final: quem ainda não tinha respondido nada ao contato e escreve outra coisa também fecha o contato. Não responder a esse contato é comum, e, sem isso, um "oi" semanas depois voltaria à pergunta sobre a primeira sessão.

- [ ] **66. "Vou ver" na confirmação da sessão**
  O supervisor que respondesse "não sei, vou perguntar pra ela" faria a coordenadora receber "não aconteceu", e, quando ele voltasse com "aconteceu", nada estaria aberto: o paciente não receberia o contato. "Ainda não sei" não conta como resposta.

- [ ] **67. Oferta de volta a quem está em terapia fora**
  Quando o modelo fechava os 60 dias, oferecia ajuda para voltar até a quem continuou a terapia em outro lugar, o que o registro jurídico diz que não se faz. A oferta é só para quem não continuou.

- [ ] **68. Indicações dos 60 dias**
  A pergunta "foi por uma das indicações?" teria quatro opções, com nomes de mais de 20 caracteres, e a Meta recusaria a mensagem. Vai como lista, com o nome curto de cada lugar (coluna nova na planilha). Na revisão final, as indicações que a pessoa recebeu passaram a ficar no estado da conversa, para a pergunta ter de onde tirar as opções.
  **Muda com:** A36: o contato dos 60 dias virou `sessenta_dias_acompanhamento`; A34: sai o lembrete.


## Fase 6 · Neuro e parceiros

- [ ] **84. Neuro e parceiros**
  O valor da neuro e o da parte de quem vem por parceiro só podiam sair escritos pelo modelo, que a checagem barra, e a neuro não gravava o convite. A neuro ganhou `enviar_valores`, `registrar_convite` e a frase do chamado; parceiros ganhou o texto do valor (a escrever) e uma frase própria no chamado de quem tem tudo pago e parou na marcação. A equipe confere junto com o resto desses fluxos.
  **Muda com:** A16, A22, A27, A29: a coordenadora do núcleo gera a cobrança no Hamilton, em até 5x, sem a Sofia falar de preço; a Allos paga a taxa.


## Fase 10 · Análise semanal

- [ ] **77. Análise semanal sem nome**
  A página promete "sempre sem nome", e a análise lê amostras das conversas e os motivos de saída. Entram sem nome e sem telefone.

- [ ] **91. Análise semanal e a LGPD**
  (para a Fase 10, com o advogado). Tirar nome e telefone não torna a conversa anônima: o texto pode identificar a pessoa e trazer saúde. A decisão da LGPD e a página dizem que a melhoria usa só dados anonimizados, e a análise lê amostras de conversa. Na Fase 10: ou a análise lê só números, ou a página e a base legal passam a dizer que trechos de conversa, sem nome, são lidos.

- [ ] Os limiares da análise semanal (8 pacientes para um alerta; 20 usos para um argumento), "a aprovar quando a análise entrar" (`fluxos/terapia/especificacao.md`, Análise semanal)
