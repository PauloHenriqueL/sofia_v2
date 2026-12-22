# Ficha · fluxo de terapia

1. **Para quê:** ajudar a pessoa a começar terapia, na Allos ou fora dela; vender a terapia da Allos; marcar a primeira sessão; acompanhar o paciente; cuidar das mensalidades.
2. **Entra:** quando a pessoa procura terapia, para si ou para outra pessoa; quando quem estava na neuro pede terapia. Quem já é paciente entra no modo paciente, e quem é da equipe, no modo equipe.
3. **Etapas da venda:**

   | Etapa | Tipo | O que faz avançar |
   |---|---|---|
   | 2 · Identificação (núcleo, mais a idade quando é para outra pessoa) | prompt | o que a pessoa procura |
   | 3 · Aviso e escolha | texto fixo; prompt curto para o que a pessoa escreve | [Pode perguntar], [Só pelo horário] |
   | 4 · Descoberta | prompt | a ponte |
   | 5 · Apresentação | texto fixo | envio |
   | 6 · Decisão, com duas retomadas | texto fixo | botão, ou mensagem escrita (vai para as objeções) |
   | 7 · Objeções | prompt e banco de argumentos | uma escolha |
   | 8 · Opções fora da Allos e faixas | texto fixo e prompt | faixa, fila ou indicações |
   | 10 · Dados que faltam (antes do horário, decisão 39) | texto fixo | [Tudo certo] |
   | 11 · Horário | conversa e código | horário escolhido e reservado |
   | 9 · Pagamento | texto fixo e código | pagamento confirmado pelo Asaas, ou comprovante em conferência |
   | 12 · Depois da primeira sessão | texto fixo e prompt | confirmação da equipe de que a sessão aconteceu |
   | 13 · Aos 60 dias | texto fixo e prompt | o dia do contato |

   Fora da sequência: mensagem de preço, modo paciente, modo equipe, mensalidades e análise semanal.
4. **Prompts e textos fixos:** em `prompts/`, `voz-da-terapia.md`, `aviso.md`, `descoberta.md`, `objecoes.md`, `faixas.md`, `pagamento-dados-horario.md`, `acompanhamento.md`, `paciente.md`, `equipe.md` e `abordagens.md`, que vai junto com a descoberta e as objeções; `textos-fixos.md`; `argumentos.md`.
5. **Ferramentas:** no aviso e escolha, `como_botao`, `oferecer_escolha`, `enviar_mensagem_preco`; na descoberta, `registrar_descoberta`, `registrar_nota`, `confirmar_formulacao`, `registrar_formulacao`, `enviar_mensagem_preco`, `enviar_ponte`, `mudar_caminho`; no pagamento, nos dados e no horário, `como_botao`, `oferecer_escolha`, `enviar_valores`, `conferir_pagamento`, `registrar_dados`, `presencial` (também nas etapas anteriores da venda), `registrar_disponibilidade`, `registrar_condicao`, `programar_retomada`, `iniciar_troca`, `chamar_coordenadora`; nas faixas, `como_botao`, `oferecer_escolha`, `enviar_valores`, `registrar_condicao`, `programar_retomada`, `chamar_coordenadora`; nas objeções, `registrar_objecao`, `usar_argumento`, `pitch_do_valor`, `fechar_pitch`, `oferecer_escolha`, `como_botao`, `enviar_valores`, `registrar_condicao`, `indicar_fora`, `programar_retomada`, `chamar_coordenadora`; no modo equipe, `como_botao`, `registrar_primeira_sessao`, `confirmar_sessao`, `resolver_pendencia`, `registrar_pedido_ferias`, `chamar_coordenadora`; no modo paciente, `iniciar_troca`, `enviar_segunda_via`, `trocar_forma_pagamento`, `conferir_pagamento`, `enviar_valores`, `chamar_coordenadora`; no acompanhamento, `como_botao`, `programar_retomada`, `registrar_nota`, `registrar_problema`, `registrar_motivo_saida`, `iniciar_troca`, `enviar_formulacao_antiga`, `confirmar_formulacao`, `registrar_formulacao`, `chamar_coordenadora`, `outro_assunto`; em todas, as gerais do núcleo: `acionar_crise`, `chamar_coordenadora` (com `pedido_humano`, no mínimo) e `registrar_pedido_dados`, e, nas etapas da venda, `programar_retomada` e `mudar_caminho` (outro serviço). **Motivos de chamada da coordenadora** que o fluxo acrescenta: `devolucao`, `risco` e `problema` (este só avisa).
6. **Estado:** os campos da especificação ("Estado da conversa e eventos") e os de cada contato de acompanhamento (`acompanhamento.md`).
7. **Painel:** preços das clínicas e das faixas, com o valor por sessão; prazos da cobrança e da ligação da devolução; links (o do Google para deixar avaliação, o da página do Google com as notas, playlist, tabela de honorários, consulta do CRP); ordem do banco de argumentos; interruptores da frase do Google, da frase dos vídeos e da frase da fila; limiares e destinatários da análise semanal.
8. **Contatos ativos:** a venda; depois da primeira sessão (`pos_primeira_sessao`); aos 60 dias (`sessenta_dias` e `sessenta_dias_lembrete`); a retomada combinada, quando a pessoa pede; a vaga aberta de quem está numa fila (`vaga_aberta`); o pagamento que cai com a janela fechada, se a conversa ainda espera por ele (`pagamento_recebido_horario`); o Pix do mês (`pix_do_mes`); na transição, uma vez, `migracao_asaas`. Para a equipe: `confirmacao_primeira_sessao`, `mensalidade_em_aberto`, `confirmar_horario`, `horario_liberado`, `pode_chamar` (e `pode_chamar_em_conferencia`), `paciente_menor_de_idade`, `paciente_novo` (e `paciente_novo_sem_pagamento`) e `paciente_novo_sem_resposta`.
9. **Eventos:** mudança de etapa, com clínica, faixa, objeção e argumento.
10. **Pendências** que o fluxo abre: confirmação da primeira sessão (terapeuta, 24 h; supervisor, três dias; coordenadora); paciente novo (terapeuta, 24 h para tocar no aviso; depois, coordenadora e supervisor); mensalidade em aberto (terapeuta, supervisor e coordenadora, 7 dias depois do vencimento; [Já foi pago] vira pendência da coordenadora); pagou e não terminou (coordenadora, 24 horas depois do lembrete ou, com a janela fechada, do `pagamento_recebido_horario`); horário que não bate depois de 3 rodadas (coordenadora); devolução e troca de terapeuta (coordenadora, na hora); problema contado num contato de acompanhamento (coordenadora, só aviso); horário reservado que venceu sem pagamento e pedido de presencial (coordenação, só no painel); paciente em risco contado pela equipe (coordenadora, a qualquer hora).
11. **Sai:** para a neuro, se a pessoa pedir avaliação; para a coordenadora, nos motivos do núcleo, em `devolucao`; para fora da Allos, pelas indicações.
