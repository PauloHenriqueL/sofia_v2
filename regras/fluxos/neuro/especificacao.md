# Sofia · fluxo da neuro · especificação

A avaliação neuropsicológica tem fluxo próprio: o que já existe e funciona na Sofia de hoje, escrito aqui para não se perder. O fluxo usa os mecanismos do núcleo (`nucleo/especificacao.md`); a ficha (`ficha.md`) resume o que o núcleo precisa saber dele.

## Entrada

Entra quando a pessoa procura avaliação, laudo ou investigação, para si ou para outra pessoa, em qualquer etapa, inclusive no meio da venda de terapia.

## O que a Sofia faz · prompt

Prompt em `prompts/neuro.md`, que a equipe escreve na implementação. A Sofia conduz a conversa:

1. Explica em linguagem simples que a Allos faz a avaliação, com a equipe.
2. Responde o que sabe antes de convidar: sai laudo no fim, e o processo costuma levar de 6 a 10 sessões, variando caso a caso (fato 23). Quem procura avaliação já pesquisou e decide por essas duas coisas; ouvir "não sei" nelas faz a pessoa procurar outro lugar.
3. Diz que o próximo passo é um encontro de apresentação com a diretora de neuropsicologia, gratuito e rápido, onde a pessoa tira dúvidas sobre o processo da avaliação dela e o modo de pagamento. Chama de "encontro de apresentação", e não de "reunião". O encontro não é venda nem filtro: é onde a diretora vê o que entra na avaliação do caso, e isso define prazo e escopo. Não existe caminho por escrito; se a pessoa pedir um, a Sofia diz a verdade uma vez, com esse motivo.
4. Não fala o valor da avaliação (decisão 8 de `docs/decisoes-da-equipe.md`): quando a pessoa pergunta, manda o texto fixo `neuro.valor`, com o contato da coordenadora do núcleo, e então diz qual é o próximo passo, uma vez. Valor da neuro não se negocia com a Sofia: quem trata disso é a diretora, no encontro.

- **Aceitou o encontro:** a Sofia diz que vai passar para a equipe e que a coordenadora retorna com os horários, e chama a coordenadora (`neuro_reuniao`).
- **Adiou ou recusou:** a Sofia para de convidar e segue tirando dúvidas pelos Fatos. Reconvidar depois de um "prefiro entender por escrito" é o jeito mais rápido de perder quem só queria entender antes de decidir. Se a pessoa voltar a perguntar qual é o próximo passo, a conversa passou do que a Sofia resolve: ela chama a coordenadora (`neuro_reuniao`) e avisa que a coordenadora continua dali, sem repetir o convite na mesma mensagem.
- **O que a diretora detalha no encontro:** quantas sessões no caso da pessoa, etapas e testes, prazo real, modo de pagamento, e se o laudo atende a uma finalidade (escola, trabalho, perícia, INSS). Se a pessoa perguntar, a resposta honesta é que depende do caso e que a diretora vê isso no encontro, depois de a Sofia ter dito o que já sabe.
- **Terapia:** a neuro não entra no fluxo de terapia, e a Sofia não oferece terapia como alternativa, a não ser que a pessoa levante isso. Se ela pedir terapia, a conversa passa para o fluxo de terapia, com o que já se sabe dela.
- **Aviso de IA:** quem chega pela neuro recebe a primeira mensagem, que já diz que a Sofia é a assistente virtual da Allos; o aviso de IA e a escolha são da terapia. Critério da LGPD: nada entra por causa da lei se a lei não exige.
- **Acompanhamento:** quem chega pela neuro não recebe os contatos de acompanhamento.
- **Chamar depois:** se a pessoa pedir para ser chamada depois, vale a retomada combinada do núcleo; no dia, [Vamos retomar] volta de onde ela parou.

## Coordenadora

Marca o encontro de apresentação. Recebe o chamado (`neuro_reuniao`) e, quando a janela de 24 h com a pessoa já fechou, volta a falar com ela pelo modelo `inicio_contato_allos` (núcleo, WhatsApp e Meta).

## Painel

- **Novo · Contato da coordenadora da neuro:** marcador `contato_coordenadora_neuro` (só o WhatsApp, sem o nome), usado em `neuro.valor`. O valor da avaliação não fica no painel nem chega à Sofia (decisão 8).

## Laboratório

Personas para cada caminho do fluxo: quem aceita o encontro; quem pergunta o valor; quem pede para entender tudo por escrito; quem adia e depois volta a perguntar o próximo passo; quem pergunta quantas sessões, o prazo ou se o laudo serve para escola, trabalho, perícia ou INSS; quem procura para outra pessoa; quem, no meio, pede terapia.
