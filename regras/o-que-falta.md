# Sofia nova · o que falta

O que ainda precisa ser feito antes de implementar. Cada texto que falta já tem lugar no pacote, marcado "a escrever", com o que ele precisa ter: escreve-se ali mesmo.

## 1. Textos e prompts a escrever

Na ordem em que se perdem pacientes. Todos seguem a regra de texto fixo e modelo do núcleo ("Como cada chamada ao modelo é montada").

1. Parceiros: o texto do vínculo, o de quem não tem o vínculo, o texto base do benefício, o do valor da parte da pessoa (`parceiros.valor`), o aviso que vem no lugar da escolha, o aviso de paciente novo ao terapeuta e a pergunta de recomendação (NPS) depois da primeira sessão (`fluxos/parceiros/textos-fixos.md`); a página de detalhes de parceiros (`fluxos/parceiros/pagina-de-detalhes.md`); o prompt de parceiros e a voz de parceiros (`fluxos/parceiros/prompts/`).

## 2. A revisar na implementação

Tudo o que Claude escreveu ou decidiu em 14/12 sem a revisão do Alan (Alan: "Você tá tomando muitas decisões de uma vez sem me dar contexto"). Nada disso está aprovado: na implementação, cada item é revisto com o Alan antes de ir para o código. Nos arquivos, esses textos e prompts levam a marca "a revisar na implementação".

**Prompts escritos ou refeitos**

1. **Prompt de voz** (`nucleo/prompts/voz.md`). Refeito a partir de princípios, a pedido do Alan ("nada de colchão de retalhos"): seis princípios, cada um com o motivo, e as práticas como consequência. Decisões de Claude dentro dele: no máximo uma exclamação por mensagem, e só em cumprimento, agradecimento, despedida ou boa notícia (a partir do "cuidado com o uso desnecessário de !"); saíram a regra das três bolhas para explicação longa e a do valor sozinho na linha, porque preço agora só sai por texto pronto.
2. **Voz da terapia** (`fluxos/terapia/prompts/voz-da-terapia.md`). Reorganizada pelos mesmos princípios, com a frase do trabalho numa seção própria. Tem a regra do pedido de devolução: a Sofia chama a coordenadora, sem perguntar o motivo (decisão do Alan; a frase é de Claude).
3. **Faixas** (`fluxos/terapia/prompts/faixas.md`). Como a Sofia lê o valor que a pessoa escreve: vale a faixa mais alta que ela diz que cabe no mês; um valor entre duas faixas vai para a de baixo; quem fala em valor por sessão é comparado com o valor por sessão; "nada" vira até R$ 100. Se o valor que ela diz cobre o normal, a Sofia oferece a clínica-escola. Quem, na vaga aberta, só pode começar mais adiante sai da fila, como quem toca em [Agora não dá], e a Sofia confere a vaga perto da data. Se nenhum lugar de fora serve, a coordenadora é chamada.
4. **Pagamento, dados e horário** (`fluxos/terapia/prompts/pagamento-dados-horario.md`). Para o que a pessoa escreve nessas etapas: o que responde ao passo pendente vale como o toque; outra coisa se responde, e a Sofia volta ao passo. Antes do pagamento, ela não insiste. A pergunta dos dias e períodos parte do que a descoberta anotou, com no máximo uma pergunta a mais. Decisão de Claude: o prompt vale até a primeira sessão, e não só até a marcação; nesse intervalo, quem diz que ninguém a chamou faz a Sofia chamar a coordenadora na hora, e quem não conseguiu combinar com o terapeuta volta à escolha do horário, como numa troca.
5. **Abordagens** (`fluxos/terapia/prompts/abordagens.md`). Feito a partir da base de hoje. Saíram "quatro grandes linhas" (os fatos já marcavam como desatualizado), "primeira sessão gratuita" (não existe mais), "mais profundo" e "de aprofundamento" (dão a entender que uma abordagem vale mais que outra), "todas têm resultado comprovado" e o vínculo como "o que mais pesa" (afirmações maiores do que a evidência). A resposta sobre a melhor abordagem usa a frase do argumento do vínculo, já aprovada.
6. **Modo paciente** (`fluxos/terapia/prompts/paciente.md`). A Sofia resolve o prático: troca de terapeuta, link da mensalidade, troca da forma de pagar, valor e vencimento. Passa para a coordenadora: parar a terapia (sem perguntar o motivo), reclamação, nota fiscal, pedido de pagar menos ou de mudar de clínica e devolução. Remarcação e dificuldade para pagar ficam com o terapeuta, porque dinheiro é questão clínica. Por conta própria, ela nunca fala em pausar ou encerrar o atendimento.
7. **Modo equipe** (`fluxos/terapia/prompts/equipe.md`). O pedido de férias segue o de hoje, regra por regra. A Sofia registra as respostas escritas às pendências (confirmação da sessão, data da primeira sessão, mensalidade em aberto) e passa o resto para a coordenadora. Decisões de Claude: se alguém da equipe conta que um paciente está em risco, a coordenadora é chamada na hora (o protocolo de crise é para quando quem escreve está em risco); quando é a própria coordenadora que escreve, a Sofia não a chama, e o que não for pendência se resolve no painel ou no Hamilton.

**Textos escritos**

8. **Crise** (`nucleo/textos-fixos.md`, Crise): a mensagem à pessoa, com o CVV, o SAMU e o 190, e a frase do chamado de crise para a coordenadora.
9. **Chamado para a coordenadora** (`nucleo/textos-fixos.md`, Chamado para a coordenadora; as frases da terapia em `fluxos/terapia/textos-fixos.md`, Paciente novo): um modelo só, "Oi, {{nome}}! Aqui é a Sofia, da Allos. {{quem}} {{motivo}}. A conversa está no painel.", com uma frase pronta por motivo. Na devolução, a frase leva o protocolo.
10. **Pagamento e dados** (`fluxos/terapia/textos-fixos.md`, Pagamento e Dados que faltam): o aviso de pagamento recebido quando a conversa já esfriou (modelo da Meta, com a frase aprovada dos dados e o botão [Vamos lá]); o pedido de dados (para si, só a idade; para outra pessoa, nome completo e idade); o resumo para conferir, com [Tudo certo] [Corrigir].
11. **Lembrete das primeiras etapas** (`nucleo/textos-fixos.md`): o de hoje, sem o "Você ainda tem interesse?" e sem os botões, seguido da pergunta em que a pessoa parou.
12. **Respostas à equipe e ao paciente** (`fluxos/terapia/textos-fixos.md`, Mensalidades e Modo paciente): a resposta ao [Tô ciente] da mensalidade em aberto; a mensagem do pedido de devolução ("Vou chamar a coordenadora da clínica, que faz a devolução e te manda o comprovante por aqui mesmo."); o link da mensalidade em aberto; o valor e o dia do vencimento.
13. **Textos de hoje reescritos** (`nucleo/textos-fixos.md`, Textos da Sofia de hoje que ficam): áudio que não abriu, arquivo, mensagem sem texto (reação a uma mensagem não tem resposta), falha do modelo, mensagem enquanto a conversa espera a coordenadora, volta da Sofia ("Aqui é a Sofia de novo, a assistente virtual da Allos."), botão do lembrete de agenda e reconhecimento pelo telefone.

**Decisões de desenho**

14. **Número com mais de um cadastro.** A especificação mandava perguntar quem está escrevendo; a pergunta passou a ser "É sobre o atendimento de quem?", porque o número pode ser de uma mãe com dois filhos em terapia, e ela não é nenhum dos dois (`nucleo/especificacao.md`, Reconhecimento).
15. **Trocas.** A troca de terapeuta usa os textos do horário, e o aviso ao novo terapeuta sai sem "e já pagou a primeira mensalidade". A troca da forma de pagar usa a pergunta da forma e os links do pagamento; falta conferir como o Asaas faz essa troca numa assinatura.
16. **Lembrete dos dados.** Volta o passo em que a pessoa parou (o pedido ou o resumo), e não sempre o resumo, porque quem parou antes de dar os dados não tem resumo.
17. **Aviso ao terapeuta quando quem marcou é outro adulto.** Ficou "{{nome}}, que fez a marcação", sem o artigo "a", que errava para um homem.
18. **Ferramentas novas, com nomes provisórios:** `conferir_pagamento` (o "já paguei" escrito), `registrar_dados`, `registrar_disponibilidade`, `enviar_segunda_via`, `trocar_forma_pagamento`, `registrar_primeira_sessao`, `confirmar_sessao` e `resolver_pendencia`; e o motivo `devolucao` na chamada da coordenadora.

**Ajustes da conferência de 14/12, antes do guia de implementação**

19. **Valor para quem paga faixa** (`preco.valores_faixa`). No pagamento, quem perguntasse "quanto é?" recebia os valores das duas clínicas, e não o da faixa dela. A versão nova é a frase aprovada do "Tem vaga, sim!", com o valor por sessão: "Na clínica-escola, fica R$ {{faixa}} por mês pra você, uns R$ {{sessão da faixa}} por sessão."
20. **Nome no reconhecimento.** Quando o número da ficha é do responsável (paciente de 11 a 17 anos, por exemplo), a Sofia cumprimentaria a mãe com o nome do filho. O nome passa a ser o de quem tem aquele número na ficha; sem ele, "Oi!". E a pergunta de quando há mais de uma ficha perdeu "cadastro", palavra que o prompt de voz tira das conversas com pacientes: "Vi que este número está ligado a mais de uma pessoa. É sobre o atendimento de quem?"
21. **Ferramentas gerais em toda chamada.** O prompt de voz manda chamar a coordenadora quando a pessoa pede uma pessoa e registrar os pedidos sobre dados, em qualquer etapa, mas a descoberta não tinha essas ferramentas. Toda chamada ao modelo passa a levar `acionar_crise`, `chamar_coordenadora` e `registrar_pedido_dados` (núcleo, "Como cada chamada ao modelo é montada").
22. **Sessão que não aconteceu.** O modo equipe chamava a coordenadora pelo motivo genérico, e a tabela dos motivos tinha uma frase própria para esse caso; ela podia receber dois chamados. Agora o registro da sessão como não resolvida já faz o sistema chamar a coordenadora, com a frase pronta.
23. **Quem saiu da fila e volta.** A mensagem promete "eu vejo se ainda tem vaga", mas o prompt das faixas não dizia como conferir, e a Sofia podia mandar a pessoa direto para o pagamento sem vaga. Agora ela usa o botão da faixa, que confere a vaga de novo.
24. **Pagamento recebido com a conversa parada.** Quem mandou comprovante e já seguiu para os dados podia receber, quando o pagamento aparecesse, "Agora só faltam uns dados", já tendo terminado. O aviso só sai quando a conversa ainda espera o pagamento.

**Achados da revisão independente de 14/12, conferidos e corrigidos**

25. **Troca de terapeuta e assinatura.** Encerrar o vínculo no Hamilton, por qualquer motivo, cancelava a assinatura, e a troca encerra o vínculo antigo: quem trocasse deixaria de ser cobrado. A troca não cancela, e a assinatura passa para o vínculo novo.
26. **Quem só pode começar mais tarde e ainda não escolheu a clínica.** No dia da retomada, a pessoa escolhia e, como a data continuava registrada, voltava às objeções, sem nunca chegar ao pagamento. Na revisão final, o desvio passou a acontecer uma vez só por venda (item 62).
27. **Resposta escrita no aviso de IA e na escolha** (`fluxos/terapia/prompts/aviso.md`, novo). Ninguém lia o que a pessoa escrevia nessa etapa ("pode perguntar", "vocês guardam o que eu falar?"), e a conversa travava. Um prompt curto: a escolha escrita vale como o toque e fica registrada do mesmo jeito; a dúvida se responde, e a escolha volta.
28. **Crise de quem vai ser atendido.** A definição só cobria o risco de quem escreve: a mãe que conta que a filha de 15 anos disse que vai se matar não acionava a crise. Agora vale também para quem vai ser atendido.
29. **Paciente em risco contado pela equipe.** O chamado comum para a coordenadora, à noite, esperaria até as 9h. Ganhou o motivo `risco`, que sai a qualquer hora.
30. **Depois da crise.** Nada dizia quando a crise acaba. Ela passa a conversa para a coordenadora, como os outros chamados que passam a conversa, até ela devolver (na revisão final saiu o modo de crise, em que a Sofia ficava com a pessoa até alguém assumir).
31. **Quem fica com a conversa depois de um chamado.** Não estava definido. Os chamados que a Sofia abre falando com a pessoa passam a conversa para a coordenadora; os outros (pagamento que não aparece, troca, terapeuta que não pode atender, pagou e não terminou, sessão não resolvida) só avisam, e a Sofia segue. No modo equipe, nenhum passa.
32. **Troca depois da primeira sessão.** A resposta sobre dias e horários ia para o modo paciente, que não tem as ferramentas do horário, e a troca parava. Durante a troca, quem lê é o prompt do horário; o mesmo vale para a pergunta da forma de pagar. Na revisão final: depois da primeira sessão, a troca não abre confirmação da sessão, porque não há novo contato depois dela.
33. **Começar mais tarde depois da marcação.** A regra de chamar uma semana antes deixava o horário do terapeuta reservado sem ele saber. Depois da marcação, a data se combina com o terapeuta, como uma remarcação.
34. **Nome completo nos dados.** Sem checkout (pagamento em conferência) ou com outra pessoa pagando, não havia de onde tirar o nome completo de quem faz a terapia. Nesses casos, o pedido inclui o nome: "Me passa o seu nome completo e a sua idade?"
35. **Preferência de abordagem nas objeções.** Ia para a mesma ferramenta das condições obrigatórias e podia virar filtro. Fica registrada como preferência.
36. **Chamados de áudio, arquivo e falha.** Não tinham a frase do motivo: "mandou um áudio que não deu para abrir", "mandou um arquivo", "ficou sem resposta, porque a Sofia teve um problema".
37. **Sem data registrada até o horário reservado.** A pendência do aviso de paciente novo só fechava quando o terapeuta contava a data. Como, no caso mais comum, a primeira sessão é no próprio horário reservado, ele não registra nada, e a pendência subiria para a coordenadora e o supervisor de quase todo paciente novo. Na revisão final, o toque em [Vou chamar] fecha a pendência, e a primeira sessão é a do horário reservado até o terapeuta contar outro dia; se não aconteceu, a confirmação da sessão, duas horas depois do horário, já mostra.
38. **Ferramentas que faltavam.** Combinar o dia de chamar e passar de terapia para avaliação neuropsicológica (ou o contrário) em todas as etapas da venda; "Me chama depois" nas faixas e no pagamento.
39. **Apagar o que contou.** Quem pedia para apagar o que contou na descoberta continuava tendo isso usado no pitch, porque o encarregado tem até 15 dias. O código para na hora de mandar isso ao modelo.

**Mudanças mínimas no que o Alan aprovou, para ele conferir**

40. **Horário reservado** (texto do Alan): "pelo número dela" e "os dois" estavam fixos; com terapeuta homem, saía "ele vai te chamar... pelo número dela", e com duas mulheres, "os dois". Viraram marcadores (`{{dela}}`, `{{os dois}}`); com terapeuta mulher e paciente homem, o texto sai igual (de onde vem o gênero do paciente: item 73).
41. **Prompt do acompanhamento:** não tinha ferramenta para registrar resposta escrita no lugar de botão nem para adiar o contato, e mandava seguir quando a pessoa recusa por escrito, que a especificação aprovada encerra. Ganhou `como_botao`, `programar_retomada` e um parágrafo ("Adiar e recusar").
42. **Definição de crise na descoberta, nas objeções e no acompanhamento:** ganhou "Vale também quando ela conta isso de quem vai ser atendido."
43. **Especificação, em decisões aprovadas:** os itens 25, 26, 33 e 37 acima, e a nota do "Não entendi", que agora cita o prompt do aviso.

**Segunda revisão de 14/12 (quatro revisores, cada um por um ângulo), achados conferidos e corrigidos**

*Crise*

44. **Crise de outra pessoa.** A definição cobria quem escreve e quem vai ser atendido. Quem contasse que a irmã está trancada no quarto dizendo que vai se matar, ou a mãe de um paciente adulto que saiu de casa dizendo isso, não acionava a crise. Agora vale para qualquer outra pessoa de quem quem escreve fala: quem vai ser atendido, quem já é atendido, alguém próximo. Mudou também a linha que entrou no item 42.
45. **Crise de quem é da equipe.** O modo equipe dizia que o protocolo não é para a equipe: uma estagiária que escrevesse às 23h que vai se matar geraria um chamado comum, que espera as 9h. Agora, risco de quem escreve é crise, em qualquer modo.
46. **Lista de palavras de crise.** Não estava dito o que a lista de hoje (`SINAIS_CRISE`) dispara. Ela fica e tem o mesmo efeito da ferramenta: uma crise só, com a mesma mensagem e o mesmo chamado.
47. **Ameaça de outra pessoa.** A definição de crise inclui quem está em perigo agora, mas a mensagem só trazia CVV e SAMU: quem escrevesse "meu ex está na porta dizendo que vai me matar" não receberia o 190. A mensagem ganhou "Se alguém está te ameaçando, liga pra polícia, no 190."

*Mensagens que saíam quando não deviam*

48. **Quando o lembrete não sai.** Só o lembrete das objeções tinha exceções. Saíam lembretes com a conversa na coordenadora (inclusive a lista de horários que não serviu), junto com uma retomada já marcada, depois de "desisti" e para quem só pediu informação de estágio e recebeu o link. A regra foi para o núcleo, simples: o lembrete não sai com a conversa na coordenadora, com retomada marcada, depois de "não vou seguir" ou sem pergunta pendente.
49. **Criança com menos de 11 anos.** O registro da idade levava ao aviso de IA ao mesmo tempo que a coordenadora era chamada: a mãe lia que a coordenadora ia falar com ela e, logo depois, os botões do aviso. A conversa fica com a coordenadora, e, enquanto está com ela, nenhum texto de etapa sai.
50. **A volta da conversa.** A conversa só voltava para a Sofia quando a coordenadora a devolvia no painel. Se ela só fechasse o chamado, a pessoa seguia sem resposta, e as respostas aos contatos seguintes só chegavam ao painel. Fechar o chamado no Hamilton também devolve a conversa.
51. **Problema contado depois da primeira sessão.** Pela regra do item 31, o chamado tirava a Sofia do contato no meio: a pessoa que tocasse em [Quero trocar] ficava sem resposta. Esse chamado ganhou motivo próprio (`problema`, "contou um problema no atendimento: {{resumo}}"), que só avisa, e a sequência segue.

*Dinheiro*

52. **Quem pagou com a janela fechada.** A pendência de quem pagou e não terminou contava do lembrete, que só sai com a janela aberta: quem pagasse dias depois de receber o link e não respondesse ao aviso de pagamento recebido ficaria sem ninguém, e o mês seguinte seria cobrado. Com a janela fechada, as 24 horas contam do aviso de pagamento recebido.
53. **Começar mais tarde depois de pagar: a cobrança já gerada.** O Asaas gera a cobrança seguinte 40 dias antes do vencimento, e mudar a data da assinatura não a muda: quem pagou em 14/12 e só começa em março seria cobrado em 14/1, mesmo tendo ouvido que o mês só conta na primeira sessão. O código muda também essa cobrança; a equipe confere como.
54. **Devolução e fim do vínculo.** A conversa retomava da etapa em que estava: quem recebesse a devolução e escrevesse "recebi, obrigada" ouviria o pedido da idade, como se ainda tivesse pago. A devolução e o fim do vínculo encerram a venda, como o fechamento dos 60 dias: quem volta recomeça pela apresentação, se fez a descoberta, ou pelo aviso.
55. **Reserva da faixa vencida.** Quem tocasse na forma de pagar depois do fim da reserva receberia o link da faixa sem conferir a vaga, furando a fila. Com a reserva vencida, qualquer toque ou mensagem passa antes pela conferência da vaga.
56. **Valor nas faixas.** Depois do "Tem vaga, sim!" ou da vaga aberta, quem perguntasse quanto fica por sessão ficava sem resposta: o modelo não escreve valor, e o prompt das faixas não tinha como mandar o texto pronto. Ganhou `enviar_valores`, só com vaga no R$ 200 ou no R$ 150.
57. **Valor barrado.** Não estava dito o que acontece quando a checagem barra um valor escrito pelo modelo: ele refaz a resposta, sem o valor.
58. **Mensalidade paga.** A especificação dizia que a Sofia avisa quando a mensalidade em aberto é paga, mas não havia texto, e o modelo para isso tinha saído por decisão. Saiu a frase: o Hamilton mostra, e o aviso de mensalidade em aberto pede para conferir lá.

*Marcação*

59. **Terapeuta que não pode atender, e troca antes de começar.** O toque em [Não posso atender] não liberava o horário: no dia, a confirmação da sessão ia para quem recusou. O toque libera o horário e cancela a confirmação e as pendências desse aviso; a coordenadora escolhe outro terapeuta e marca como troca (com outro motivo, o fim do vínculo cancelaria a assinatura de quem já pagou), e o novo terapeuta recebe o aviso de paciente novo. O mesmo vale para a troca antes da primeira sessão.
60. **Busca de horário sem resultado.** Paciente da Clínica Allos, da faixa de R$ 150 ou que só pode sábado de manhã podia receber "Achei estes horários pra você:" sem horário nenhum. A busca vazia não manda a lista: o modelo diz que não achou nesses dias e pede outros, e ela conta como rodada.
61. **Lista e data de começo.** Quem pagou e só pode começar em 2/3 é chamado uma semana antes e via horários "a partir de 25/02". A primeira data de cada horário não vem antes da data de começo.
62. **Quem só pode começar mais tarde: quando a data adia a cobrança.** Qualquer data registrada adiava a cobrança, inclusive um "só consigo a partir de segunda", e a regra de qual retomada desligava o desvio (itens 26 e 85) era complicada. Na revisão final, mais adiante quer dizer a mais de duas semanas: com a data mais perto, a pessoa paga como todo mundo, e a lista de horários começa nela. E o desvio acontece uma vez só por venda: a escolha seguinte, no dia combinado ou antes, se ela preferir pagar já, vai direto ao pagamento ou à conferência da vaga. Depois de pagar, também só a data a mais de duas semanas muda o vencimento.
63. **Retomada depois do fechamento do pitch.** Quem pedia para ser chamada depois do fechamento ouvia de novo "já se decidiu entre as duas clínicas?", com a Clínica Allos de volta, o que o caminho do valor não faz. Volta ao fechamento.
64. **Menor de idade que procura para si.** Na identificação não havia como registrar isso, e o aviso de IA saía; nos dados, nada parava a venda: uma menina de 16 anos que pagasse seguiria até o terapeuta. A identificação registra o menor, e a venda não segue; nos dados, a Sofia pede o responsável e chama a coordenadora, que acerta com ele.

*Acompanhamento*

65. **Contato que captura tudo.** Quem nunca respondeu ao contato depois da primeira sessão e, um mês depois, pedisse o link do Pix cairia no prompt do acompanhamento, que não manda link. Assunto que o contato não resolve fecha o contato e vai para o modo paciente, ou, para quem não está em terapia na Allos, segue como quem volta a escrever. Na revisão final: quem ainda não tinha respondido nada ao contato e escreve outra coisa também fecha o contato. Não responder a esse contato é comum, e, sem isso, um "oi" semanas depois voltaria à pergunta sobre a primeira sessão.
66. **"Vou ver" na confirmação da sessão.** O supervisor que respondesse "não sei, vou perguntar pra ela" faria a coordenadora receber "não aconteceu", e, quando ele voltasse com "aconteceu", nada estaria aberto: o paciente não receberia o contato. "Ainda não sei" não conta como resposta.
67. **Oferta de volta a quem está em terapia fora.** Quando o modelo fechava os 60 dias, oferecia ajuda para voltar até a quem continuou a terapia em outro lugar, o que o registro jurídico diz que não se faz. A oferta é só para quem não continuou.
68. **Indicações dos 60 dias.** A pergunta "foi por uma das indicações?" teria quatro opções, com nomes de mais de 20 caracteres, e a Meta recusaria a mensagem. Vai como lista, com o nome curto de cada lugar (coluna nova na planilha). Na revisão final, as indicações que a pessoa recebeu passaram a ficar no estado da conversa, para a pergunta ter de onde tirar as opções.

*Textos*

69. **Frase da fila.** O registro jurídico diz que "mas ela costuma andar bem rápido" sai se a espera crescer, mas não havia como tirá-la. Ganhou um interruptor no painel.
70. **Horário e dados para outra pessoa.** A esposa que marca para o marido respondia "em que dias fica melhor pra você?" com a agenda dela. Os dois textos do horário e o lembrete dos dados ganharam versão para outra pessoa.
71. **Quem o terapeuta chama, quando o paciente é menor.** O terapeuta lia "Chama Maria" sem saber que Maria é a mãe. Fica "Maria, responsável por Pedro".
72. **Nome do paciente antes dos dados.** "Vamos escolher onde {{paciente}} vai começar a terapia?" sairia "onde filha vai começar". Antes do nome, vale como a identificação registrou, com o possessivo: "a sua filha".
73. **"Os dois" e "as duas".** Faltava dizer de onde vem o gênero do paciente. O do terapeuta vem da tag; o do paciente, dos dados, quando o nome ou o vínculo deixa claro; sem ele, "os dois".
74. **Variáveis dos modelos da Meta.** A Meta recusa variável com quebra de linha, variável vazia, modelo que começa ou termina com variável e duas variáveis lado a lado. O código põe toda variável numa linha só; {{nome}} é o de quem conversa com a Sofia; no chamado para a coordenadora, {{quem}} e {{motivo}} vão numa variável só.
75. **Mensagem com a conversa na coordenadora.** "A coordenadora já está sabendo" seria falso à noite, quando o chamado espera as 9h. Ficou: "A sua mensagem chegou pra coordenadora da clínica. Ela fala com você por aqui mesmo."
76. **Chamado do comprovante.** A frase dizia "mandou um comprovante", e o chamado também nasce de um "já paguei" sem arquivo: ficou "disse que pagou, e o pagamento não aparece no Asaas". Para quem já é paciente, o prazo dessa pendência é antes do aviso de mensalidade em aberto, porque não há primeira sessão.

*LGPD*

77. **Análise semanal sem nome.** A página promete "sempre sem nome", e a análise lê amostras das conversas e os motivos de saída. Entram sem nome e sem telefone.
78. **Áudio que não abriu.** A guarda manda apagar o áudio assim que transcrito, e o que não abriu é justamente o que a coordenadora precisa ouvir. Fica até ela fechar o chamado.

*Contratos da implementação*

79. **Itens 22 e 24 completos.** A especificação ainda dizia que o modo equipe chama a coordenadora quando a sessão não foi resolvida (o prompt diz que é o sistema: dois chamados, ou nenhum) e que o pagamento recebido sai sempre que cai com a janela fechada. As duas regras ficaram iguais em todos os arquivos.
80. **Preferência de abordagem nas objeções** (item 35): a ferramenta das objeções não tinha o campo "obrigatório ou só preferência". Ganhou.
81. **Leitura na identificação.** A resposta escrita à pergunta sobre o atendimento ("é sobre o Pedro") e a confirmação de quem volta depois de um fechamento não tinham quem lesse. Ficaram com o prompt da identificação.
82. **Tabela de honorários repetida.** A `tabela_honorarios` pode sair como argumento solto e também faz parte da sequência do valor: quem perguntasse "por que custa isso?" e depois dissesse "não cabe" ouviria o mesmo argumento de novo. Se ela já saiu, a sequência segue sem ela.
83. **Adulto que não quis começar.** Os dados dele são apagados, mas ninguém dizia quando: é quando a coordenadora registra isso no Hamilton.
84. **Neuro e parceiros.** O valor da neuro e o da parte de quem vem por parceiro só podiam sair escritos pelo modelo, que a checagem barra, e a neuro não gravava o convite. A neuro ganhou `enviar_valores`, `registrar_convite` e a frase do chamado; parceiros ganhou o texto do valor (a escrever) e uma frase própria no chamado de quem tem tudo pago e parou na marcação. A equipe confere junto com o resto desses fluxos.

*Verificação das correções (uma revisão independente das próprias correções desta rodada)*

85. **Qual retomada desliga o desvio da cobrança.** Nada distinguia a retomada pela data de começo das outras. Na revisão final, a distinção saiu: o desvio acontece uma vez só por venda (item 62).
86. **Quem marca a chamada de quem pagou e começa mais tarde.** Três arquivos diziam coisas diferentes. É o modelo, com `programar_retomada`, uma semana antes da data, ou no dia que a pessoa pedir.
87. **Criança com menos de 11 anos: um chamado só.** O chamado é do modelo, como o prompt diz; o código só abre um se ainda não houver.
88. **Restos da regra antiga.** Num ponto, a especificação ainda dizia que o modo equipe chama a coordenadora na sessão não resolvida; o teste da sequência do valor exigia sempre quatro bolhas; e faltavam, em alguns arquivos, a condição do aviso de pagamento recebido, o interruptor da frase da fila, o gênero nos dados e a frase do chamado de parceiros.
89. **Página de detalhes.** Duas frases ficaram desatualizadas com as correções: a dos áudios ganhou "o que não dá pra transformar em texto, assim que a coordenadora da clínica escuta"; e a do menor ficou "Se ninguém seguir, a conversa é apagada", porque, se o responsável segue, ela não é.
90. **Proteção do pacote.** O teste do hook em `implementacao/para-a-equipe.md` usava um arquivo que as regras de permissão também protegem, e passaria com o hook quebrado. Agora usa um arquivo que só o hook protege.
91. **Análise semanal e a LGPD** (para a Fase 10, com o advogado). Tirar nome e telefone não torna a conversa anônima: o texto pode identificar a pessoa e trazer saúde. A decisão da LGPD e a página dizem que a melhoria usa só dados anonimizados, e a análise lê amostras de conversa. Na Fase 10: ou a análise lê só números, ou a página e a base legal passam a dizer que trechos de conversa, sem nome, são lidos.

**Mudanças mínimas no que o Alan aprovou, na segunda revisão, para ele conferir**

92. Itens 44 (a linha de crise dos prompts da descoberta, das objeções e do acompanhamento; na revisão final, a descrição da mensagem nesses prompts perdeu o terapeuta livre e ganhou o 190), 65 e 67 (prompt e especificação do acompanhamento), 66 (especificação do acompanhamento), 68 (formato da pergunta das indicações), 69 (interruptor da frase da fila, sem mudar o texto aprovado), 70 e 71 (versões e marcador em textos aprovados), 77, 78 e 89 (decisões da LGPD e página de detalhes), 80 (ferramenta das objeções) e a retirada do botão [Não tenho interesse], que não existe, da decisão da LGPD sobre os 60 dias. O prompt da identificação ganhou as linhas dos itens 64 e 81.

**Revisão final** (Alan, 14/12: "não crie soluções complexas para problemas improváveis"; "eu preciso do pipeline principal rodando liso"; "não se preocupe com pacientes antigos")

Saiu o que as revisões anteriores tinham posto para casos raros e que complicava o caminho principal. A crise ficou no essencial: a mensagem com o CVV, o SAMU e o 190, e o chamado da coordenadora, que passa a conversa para ela. A regra dos lembretes ficou em quatro condições. O resto está nos itens acima, já do jeito simples.

No caminho principal, a revisão final mudou os itens 26, 32, 37, 62, 65, 68 e 85 e corrigiu, sem decisão nova, três pontos em que os arquivos não batiam: o contato depois da primeira sessão sai depois de "Aconteceu" ou do registro da sessão no Hamilton (antes, o registro no Hamilton dispensava a pergunta ao terapeuta, e o contato nunca saía); o código manda o link do checkout, e o cliente e a assinatura do Asaas nascem no pagamento (a especificação da terapia dizia que o código os criava antes, o que pediria o CPF na conversa); e ter vaga numa faixa quer dizer não ter fila nela e sobrar caso livre depois das reservas abertas, como a parte da fila já dizia. A impressão da descoberta, último critério da ordem dos horários, não tem campo que a registre: a equipe decide como registrar.

**Casos raros deixados para a equipe**

Sabidos, mas sem solução no pacote; a equipe decide na implementação se e como tratar:

- crise: avisar também um terapeuta livre, um segundo alerta se a coordenadora não responder, um plantão; a crise que chega com a conversa já na coordenadora;
- pedido para parar na véspera do vencimento: a cobrança do dia pode sair antes de a coordenadora encerrar o vínculo;
- Pix Automático cancelado pela pessoa no app do banco: o aviso de mensalidade em aberto e a segunda via resolvem;
- um número com um paciente e uma venda nova ao mesmo tempo; o paciente que pede outro atendimento vai para a coordenadora;
- menor que procura para si e só aparece no meio da venda (fora da identificação, da descoberta e dos dados), e o prazo para apagar a conversa dele;
- quem paga pelo link e escreve "paguei" antes de o Asaas registrar o pagamento: recebe o texto do pagamento em conferência e segue para os dados sem ouvir que o pagamento caiu;
- contato dos 60 dias de quem esperava para começar e não começou por outro motivo que não a fila;
- lista de até R$ 100 com um lugar só, pelo filtro de idade;
- [Não posso atender] seguido de devolução ou fim do vínculo antes da primeira sessão;
- os pacientes antigos e a transição para o Asaas.

## 3. A equipe levanta antes de implementar

A lista de trabalho, por fase e com espaço para as respostas, está em `implementacao/conferir.md`.

- **Neuro:** a equipe escreve o prompt e o texto do valor na implementação (Alan, 14 de dezembro), a partir do que está em `fluxos/neuro/` (os requisitos estão no próprio arquivo do prompt) e com os princípios do prompt de voz.
- **Hamilton:** tudo o que está marcado "Conferir" no núcleo (Hamilton), na terapia (Hamilton) e no acompanhamento (Hamilton).
- **Asaas:** tudo o que está marcado "Conferir" no núcleo (Asaas) e na terapia (Mensalidades e modo paciente), inclusive se o Pix Automático aceita mudar a data da próxima cobrança, para quem paga e só pode começar mais adiante; como o código do Pix mês a mês chega ao paciente; se o checkout do Asaas pode voltar ao WhatsApp com texto pronto, o que dispensaria o `pagamento_recebido` na maior parte dos casos.
- **Fluxo de parceiros, para a equipe revisar** (`fluxos/parceiros/`): o Alan achou o desenho razoável, mas não o avaliou no detalhe, e passou a revisão para a equipe. Além dos itens de parceiros abaixo, as decisões que Claude tomou na conferência das etapas que o fluxo usa da terapia (especificação de parceiros, seção 3):
  1. a conversa inicial sempre acontece (decisão do Alan), mas responder continua sendo escolha da pessoa: quem não quer falar segue no atendimento e fica fora só da média do antes e depois;
  2. quando o parceiro paga tudo, o vínculo confirmado faz o papel do pagamento: na marcação, no lembrete de quem parou nos dados ou no horário e na pendência da coordenadora que vem depois desse lembrete;
  3. um aviso próprio ao terapeuta, que diz que a pessoa vem pelo parceiro e quem paga, porque isso muda a conversa sobre pagamento da primeira sessão (um modelo da Meta a mais);
  4. o contato depois da primeira sessão sem "com o pagamento" para quem não pagou nada (outro modelo da Meta a mais);
  5. o NPS só para quem vem por parceiro, nesse contato, com a lista de 1 a 10, porque a lista do WhatsApp tem no máximo 10 opções;
  6. uma página de detalhes própria, porque a da terapia promete ajuda para achar terapia fora da Allos e o botão "Só pelo horário", e não diz o que o parceiro fica sabendo;
  7. quem só pode começar mais tarde combina o dia com o prompt de parceiros, e não com o das objeções, que o fluxo não usa;
  8. presencial só na sede, como para todo mundo, e sem indicação de lugar fora para quem não pode fazer online;
  9. quem não pagou nada e pede a devolução ouve que não houve cobrança, e o pedido segue como troca de terapeuta ou como pedido para parar.
- **Link de WhatsApp por parceiro:** se funciona na prática.
- **Fichas dos parceiros:** uma por parceiro ativo, a partir do modelo (`fluxos/parceiros/fichas/`): cada prefeitura conveniada (hoje, as marcadas [PARCERIA/CONVÊNIO] na lista de captações do Hamilton); e a Profectum (conferir os valores). A Rede Cidadã, que ainda aparece na Sofia de hoje com preço fechado de R$ 200, não ganha ficha: pelo Alan, ela não existe mais (confirmar).
- **Relatório dos parceiros:** revisar a estrutura mínima (`fluxos/parceiros/relatorio.md`), inclusive o mínimo de 5 pessoas por item.
- **Desligamento do benefício:** como a coordenadora desliga quem não regulariza a parte dela, e como isso entra na cobrança do parceiro; e como entra nela a devolução da primeira mensalidade (a parte da pessoa volta; a do parceiro, a equipe decide).
- **Dados de quem vem por parceiro quando o parceiro paga tudo:** sem o checkout do Asaas, nome e CPF não vêm de lá. O nome a Sofia já perguntou no começo; o que mais o Hamilton precisa dessas pessoas.
- **Alertas à coordenadora:** por onde chegam hoje (painel, WhatsApp, e-mail).

- **Modelo de IA** em produção no Render; se o modelo recebe imagem (comprovante).
- **Lista final dos dados que faltam** (etapa 10): o que o Hamilton precisa e ainda não tem (`nucleo/lgpd.md`, lista da equipe, item 5).
- **Nota fiscal:** conferir antes de ir ao ar que ela sai para quem pedir (fato 30); e se sai fácil, porque, se sair, o argumento `imposto_de_renda` entra no banco. Com o contador: se a nota da Allos entra como despesa de saúde, inclusive com estagiário atendendo, e se a Allos já entrega a DMED.
- **Meta:** a categoria de cada modelo (utilidade ou marketing), inclusive a do `inicio_contato_allos`.
- **Clínica Allos:** quem decide o critério de "mais bem avaliados" e de quanto em quanto tempo a lista é revista.

## 4. Fora do sistema

- **Aprovação dos modelos na Meta.** Do núcleo: `retomada_combinada` e `chamado_coordenadora`. Da terapia, para pacientes: `pos_primeira_sessao`, `sessenta_dias`, `sessenta_dias_lembrete`, `vaga_aberta`, `pix_do_mes` e `pagamento_recebido` (e `migracao_asaas`, se a equipe usar esse caminho com os pacientes antigos); para a equipe: `confirmacao_primeira_sessao`, `mensalidade_em_aberto`, `paciente_novo`, `paciente_novo_sem_pagamento` e `paciente_novo_sem_resposta`. De parceiros: `pos_primeira_sessao_parceiro`, para pacientes, e `paciente_novo_parceiro`, para a equipe.
- **LGPD:** o que o resultado pede à equipe, ao advogado e a terceiros (`nucleo/lgpd.md`, seção 3), e a página de detalhes publicada no site, junto com a de parceiros. Com o advogado, também a página de parceiros e a regra dos grupos pequenos do relatório dos parceiros, que é o que o mantém anônimo.
- **CRP-MG:** garantia de devolução, pedido de avaliação, vídeos, dados de saúde pelo WhatsApp e, se fizer sentido, o enquadramento como serviço-escola. A identificação de quem atende nos vídeos da playlist (estagiários) também é pergunta para o CRP.
- **Lista de encaminhamento externo** (planilha "Clínicas-escola por capital (Sofia)", https://claude.ai/artifact/8iwN1XGtiq28ft5tgdzzjE): conferir por telefone cada lugar antes de entrar no ar, inclusive se o APOIAR segue aberto, para quem, e se recebe gente indicada pela Allos, a fila e o número de sessões da ABPBE, e, em cada clínica-escola regional, se é gratuita e como anda a inscrição. Situação das capitais em 13/12: 11 achadas, 4 com dado antigo (RJ, Rio Branco, Fortaleza, Boa Vista), 5 faltando contato (Campo Grande, Porto Velho, Salvador, Aracaju, João Pessoa), 6 sem opção (Palmas, Cuiabá, Maceió, Teresina, Manaus, Macapá) e São Luís só com plantão. Autorização de cada pessoa de confiança.
- **Playlist** do YouTube com atendimentos simulados (até ela existir e o CRP-MG responder sobre os vídeos, o interruptor dos vídeos fica desligado) e os **dois links do Google**: o de deixar avaliação e o da página com as notas.
- **Casa Emanuel:** o nome só vai ao ar com a autorização dela (fato 4 e argumento `quem_pode_financia`).
- **Depois desta versão:** rever o tratamento de alta antes dos 60 dias.

## 5. Sofia no ar hoje: correção que a equipe pode aplicar já

- `prompt/roteiro.txt`, "Quando desconfiam do estagiário", segunda bolha: trocar "Menos de 5% passam na primeira tentativa." por "Na seleção de outubro de 2026, de 634 inscritos, 1 foi aprovado direto e 6 foram para o banco de talentos."
- `prompt/sofia-base-conhecimento.md`, "Como funciona essa seleção de terapeutas?": trocar a resposta inteira pela aprovada: "A seleção tem três etapas: uma prova escrita de construção de caso, um atendimento ao vivo avaliado por uma banca da equipe e uma entrevista. É muito concorrida: na de outubro de 2026, 634 pessoas se inscreveram, 1 foi aprovada direto e 6 foram para o nosso banco de talentos, onde fazem a formação gratuita da Allos."
- `prompt/sofia-base-conhecimento.md`, "Valores": "menos de R$ 50 por sessão" é falso com a mensalidade de R$ 250 (dá de R$ 50 a R$ 62,50). Trocar por "uns R$ 60 por sessão".
