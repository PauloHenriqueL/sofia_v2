# Ficha · fluxo da neuro

1. **Para quê:** levar quem procura avaliação neuropsicológica até o encontro de apresentação com a diretora de neuropsicologia.
2. **Entra:** quando a pessoa pede avaliação, laudo ou investigação, para si ou para outra pessoa, em qualquer momento da conversa.
3. **Etapas:** uma conversa só, pelo prompt: explicar e responder (laudo; de 6 a 10 sessões); convidar para o encontro, uma vez; dar o valor, se a pessoa perguntar (texto fixo); coletar o nome e a idade de quem vai fazer a avaliação (23/12); passar para a coordenadora da neuro.
4. **Prompts e textos fixos:** `prompts/neuro.md` e `textos-fixos.md` (`neuro.valor`); o prompt foi escrito em 23/12 (decisão 41). Usa a voz do núcleo e não acrescenta voz própria.
5. **Ferramentas:** `chamar_coordenadora`, `programar_retomada`, `acionar_crise`, e as gerais do núcleo (inclusive `mudar_caminho`, para quem passa a procurar terapia). Também, porque o modelo não escreve valor e o estado precisa saber do convite: `enviar_valores`, que manda `neuro.valor`, e `registrar_convite` (feito, aceitou, adiou, recusou ou voltou a perguntar), que grava o estado e os eventos e, em aceitou e voltou, com o nome, a idade e a fala da Sofia, faz o chamado (23/12). **Motivo de chamada da coordenadora** que o fluxo acrescenta: `neuro_reuniao`, com a frase "aceitou o encontro de apresentação com a diretora de neuropsicologia" (a revisar na implementação).
6. **Estado:** se o convite já foi feito; se a pessoa aceitou, adiou, recusou ou voltou a perguntar; para quem é a avaliação, com o nome e a idade.
7. **Painel:** contato da coordenadora da neuro (`contato_coordenadora_neuro`), que recebe o chamado; interruptor `neuro_no_ar` (23/12), desligado até a equipe pôr o fluxo no ar.
8. **Contatos ativos:** só a retomada combinada, quando a pessoa pede. Sem contatos de acompanhamento.
9. **Eventos:** entrada no fluxo; convite feito; aceitou, adiou ou recusou; passou para a coordenadora.
10. **Pendências** que o fluxo abre: o chamado da coordenadora para marcar o encontro de apresentação (`neuro_reuniao` ou `neuro_voltou`).
11. **Sai:** para a coordenadora da neuro, quando a pessoa aceita o encontro (`neuro_reuniao`) ou volta a perguntar o próximo passo (`neuro_voltou`); para a terapia, se a pessoa pedir.
