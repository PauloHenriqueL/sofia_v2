# Estado da conversa, eventos e pendências

O que o sistema guarda, de onde vem cada dado e o que ele decide. As fontes são `nucleo/especificacao.md` (Estado da conversa; Eventos do funil; Pendências), `fluxos/terapia/especificacao.md` (Estado da conversa e eventos) e `fluxos/terapia/acompanhamento.md` (Registro). Os nomes de campo são provisórios. Um campo marcado "(derivado)" não tem nome no pacote, mas é necessário para uma regra que ele tem; a regra está indicada.

O modelo recebe, a cada chamada, um resumo curto do estado. Nada do que a descoberta registrou vai para o Hamilton nem para o terapeuta.

## 1. Núcleo

| Campo | O que é | Quem escreve | Para que serve |
|---|---|---|---|
| nome, idade, para quem é | o que a pessoa disse na identificação ou depois | `registrar_identificacao`, `registrar_dados` | o resumo; os textos |
| fluxo e etapa | onde a conversa está | a máquina de etapas | o roteamento e a montagem da chamada |
| modo | venda, paciente ou equipe | a chegada, pelo reconhecimento | qual prompt lê |
| notas | o que a etapa anotou | as ferramentas de cada etapa | o resumo |
| pendências abertas | as da pessoa ou, no modo equipe, as de quem escreve | o mecanismo de pendências | o resumo; o modo equipe |
| última mensagem da pessoa (derivado) | data e hora | a chegada | a janela de 24 horas; os lembretes e as retomadas |
| lembrete da etapa (derivado) | se já saiu | o agendador | um lembrete só por etapa |
| retomada combinada | o dia e o horário | `programar_retomada` | o modelo `retomada_combinada` |
| conversa com a coordenadora (derivado) | se está com ela, desde quando, se `conversa.na_coordenadora` já saiu | os chamados que passam a conversa (inclusive a crise); a devolução no painel ou o fechamento do chamado no Hamilton | a Sofia parar de responder e não mandar texto de etapa; os lembretes e as retomadas da venda não saem; `conversa.sofia_de_volta` |
| pessoa disse que não vai seguir (derivado) | se disse, e quando | o prompt da etapa | o lembrete da etapa não sai |
| pedido de apagar (derivado) | o que a pessoa pediu para apagar | `registrar_pedido_dados` | parar na hora de mandar isso ao modelo |
| fichas ligadas ao número | as fichas do Hamilton com este telefone, e de quem é o número em cada uma | o reconhecimento | o cumprimento pelo nome; a pergunta de quando há mais de uma |

## 2. Terapia

| Campo | O que é | Quem escreve | Para que serve |
|---|---|---|---|
| `para_quem` | para quem escreve ou para outra pessoa | identificação | versões de textos e de argumentos; a medida só para quem escreve |
| paciente | quem é (como a Sofia se refere a ele até saber o nome: "a sua filha"), a idade, o gênero (quando o nome ou o vínculo deixa claro), se sabe e topa | identificação, descoberta (`paciente`), dados | o responsável pelo menor; quem o terapeuta chama; {{paciente}} e {{os dois}} nos textos |
| escolha do aviso | o toque em [Pode perguntar] ou [Só pelo horário], ou a escolha escrita: número, data e hora, botão, versão do texto | o aviso | registro da LGPD; o caminho |
| `motivo`, `terapia_anterior`, `obrigatorio`, `preferencias`, `sinais` | o que a descoberta registrou | `registrar_descoberta` | a escolha da clínica, dos argumentos e de quem atende |
| notas e formulação | nota geral, formulação (com o status), nota do problema, data da descoberta | descoberta | a comparação dos 60 dias |
| `aviso_60_dias` | se a ponte avisou do contato dos 60 dias | `enviar_ponte` | quem recebe os 60 dias e `faixas.ate_100_bolha_3` |
| clínica e faixa | a escolha | os botões | o valor, a escolha de quem atende, os eventos |
| objeções e argumentos usados | por conversa | `registrar_objecao`, `usar_argumento` | nenhum argumento se repete; o filtro do banco |
| pitch já aconteceu | por conversa | `pitch_do_valor` | o pitch uma vez por conversa |
| frase do trabalho ouvida | quantas vezes, por pessoa, contando todas as conversas | o código, a cada texto com a frase | a versão com ou sem a frase |
| valores vistos | os valores e quando foram mostrados pela primeira vez | o código | o valor vale 60 dias; o [Me relembra] |
| `comeca_a_partir_de` | a data a partir da qual a pessoa pode começar | descoberta, `registrar_condicao` | a lista de horários; com a data a mais de duas semanas, adiar a cobrança e o vencimento |
| desvio da data já feito (derivado) | se a data já adiou a cobrança nesta venda | o código | o desvio acontece uma vez só (terapia, Etapa 9) |
| pedido de presencial (`presencial`) | onde a pessoa estava, os dias da sede, a pendência aberta e o horário que a coordenadora achou | `presencial`; a resposta no painel | a fila do presencial; voltar ao online de onde estava |
| condição e lugar | período do dia, cidade; obrigatória ou preferência | `registrar_condicao` | os horários e as indicações |
| indicações de fora recebidas | os lugares e as pessoas indicados, com o nome curto | o código, ao mandar as indicações | a pergunta das indicações aos 60 dias |
| fila | em qual fila de faixa está, desde quando | os botões das faixas | o aviso de vaga aberta; os 60 dias |
| reserva da faixa (derivado) | até quando vale | o "Tem vaga, sim!" ou a vaga aberta | o link; o desconto nos casos livres; vencida, a conferência da vaga antes de qualquer link |
| pagamento (derivado) | aguardando, confirmado, em conferência ou estornado | o Asaas, `conferir_pagamento` | os textos que dizem "recebi"; o `pagamento_recebido_horario`; o estorno encerra a venda |
| forma de pagar | Pix Automático, Pix mês a mês ou cartão | o botão | o Pix do mês |
| dados registrados | nome completo, idade, WhatsApp do paciente, nome do responsável pelo menor e o que a lista da equipe pedir; e se a pessoa já conferiu (`dados_conferidos`) | `registrar_dados`; [Tudo certo] | o resumo e o cadastro; com os dados conferidos, trocar de clínica não os pede de novo |
| quem o terapeuta chama | o paciente ou quem marcou | `dados.quem_chama` | a versão da mensagem do horário e do aviso ao terapeuta |
| disponibilidade e buscas | os dias e períodos; quantas buscas de horário já houve | `registrar_disponibilidade` | a lista; as três rodadas |
| horário reservado até o pagamento (`guardado`; vencido, `guardado_vencido`) | terapeuta, dia, hora, primeira data e prazo, também na tabela `terapia_horarios_guardados`, que o esconde das outras conversas | a escolha antes do pagamento | os textos do pagamento; a marcação quando ele cai; a pendência quando vence |
| horário marcado (`horario`) | terapeuta, dia, hora, primeira data | a escolha | a mensagem do horário, o aviso ao terapeuta, a confirmação da sessão |
| troca em andamento (derivado) | troca de terapeuta ou da forma de pagar aberta | `iniciar_troca`, `trocar_forma_pagamento` | quem lê o que a pessoa escreve (o prompt de pagamento, dados e horário) |
| contato aberto (derivado) | qual contato de acompanhamento está aberto | o sistema | quem lê o que a pessoa escreve; o contato fecha quando ela fala de outro assunto ou, sem ter respondido nada ao contato, escreve outra coisa |
| contato depois da primeira sessão | `sessao_confirmada`, `confirmada_por`, `motivo_nao_aconteceu`, `nova_data`, `problema_processo`, `problema_descricao`, `problema_atrapalha_agora`, `decisao_terapeuta`, `o_que_quer_diferente`, `pedido_google_enviado`, `data_contato_pos_sessao` | o contato | a análise semanal; os pedidos |
| contato dos 60 dias | `nota_geral_depois`, `nota_problema_depois`, `situacao_hamilton`, `terapia_fora`, `mais_importante`, `nova_formulacao`, `nova_nota_agora`, `nova_nota_antes`, `melhorou`, `motivo_saida`, `motivo_saida_categoria`, `indicacao_usada`, `pedido_final`, `resposta_contato`, `data_contato_60_dias` | o contato | a análise semanal; o fechamento |

## 3. Eventos do funil

Um registro a cada mudança de etapa, com data, origem e fluxo; na terapia, também clínica, faixa, objeção e argumento (e o que veio depois do argumento). Começam no primeiro dia, porque a análise semanal, que entra depois, precisa do histórico. Eventos não têm nome de pessoa e não têm prazo de guarda. Fontes: `nucleo/especificacao.md`, Eventos do funil; terapia, Estado da conversa e eventos.

## 4. Pendências da equipe

Toda mensagem que pede uma ação à equipe cria uma pendência no Hamilton. Ela fecha sozinha quando a própria resposta resolve; quando a ação acontece fora da conversa, quem resolveu marca no Hamilton ou conta à Sofia, que atualiza o Hamilton.

| Pendência | Quem responde | Prazo | Depois do prazo | Fecha quando | Por onde chega |
|---|---|---|---|---|---|
| Horário reservado que venceu sem pagamento (`horario_sem_pagamento`) | coordenação | — | — | a pessoa paga, reserva de novo ou escolhe outro, ou a equipe resolve | só o painel |
| Presencial (`presencial`) | coordenação | — | — | "Enviar", "Não achei", ou a pessoa seguir no online; volta a abrir com dias novos, se o horário foi ocupado ou se o terapeuta não pode | só o painel, com notificação |
| Paciente novo | terapeuta | 24 h para tocar no aviso | coordenadora e supervisor, juntos | o toque em [Já entrei em contato] ou [Vou chamar] (ou a resposta escrita que vale como ele); cai se o horário é liberado | `pode_chamar` ou `paciente_novo`; depois, `paciente_novo_sem_resposta` |
| Confirmação da primeira sessão | terapeuta; supervisor; coordenadora | 24 h; 3 dias | o nível seguinte | qualquer resposta de qualquer um dos três (menos "ainda não sei"), ou o registro no Hamilton; cai se o horário é liberado ([Não posso atender] ou troca) | `confirmacao_primeira_sessao` |
| Mensalidade em aberto | terapeuta, supervisor e coordenadora, juntos | — | — | o pagamento cai | `mensalidade_em_aberto` |
| [Já foi pago] na mensalidade em aberto | coordenadora | — | — | ela confere no Asaas e no banco | Hamilton |
| Comprovante que não aparece no Asaas | coordenadora | antes da primeira sessão (paciente: antes do V + 7) | — | ela acha o pagamento ou fala com a pessoa | `chamado_coordenadora` |
| Pagou e não terminou | coordenadora | aberta 24 h depois do lembrete (janela fechada: do `pagamento_recebido_horario`) | — | ela resolve | `chamado_coordenadora` |
| Problema contado no acompanhamento (`problema`) | coordenadora | — | — | ela resolve | `chamado_coordenadora` (só avisa) |
| Horário que não bate em três buscas | coordenadora | — | — | ela encontra um horário | `chamado_coordenadora` |
| Devolução e troca de terapeuta | coordenadora | na hora | — | ela faz o protocolo ou avisa o terapeuta | `chamado_coordenadora` |
| Primeira sessão não resolvida | coordenadora | — | — | ela resolve | `chamado_coordenadora` |
| Crise | coordenadora | na hora, a qualquer hora | — | ela devolve a conversa ou fecha o chamado | `chamado_coordenadora` |
| Paciente em risco contado pela equipe | coordenadora | na hora, a qualquer hora | — | ela resolve | `chamado_coordenadora` |
| Outros chamados (`pedido_humano`, `nao_e_paciente`, `outro`, áudio, arquivo, falha) | coordenadora | — | — | ela devolve a conversa ou fecha o chamado (os dois devolvem a conversa à Sofia) | `chamado_coordenadora` |
| Pedido sobre os próprios dados | encarregado de dados | até 15 dias | — | a equipe responde | Hamilton |
| Pedido de férias | coordenação | — | — | o parecer, que vem pela Sofia | como hoje |

Fontes: `fluxos/terapia/ficha.md`, Pendências; terapia, Etapa 11 e Mensalidades; `nucleo/especificacao.md`, Pendências, Crise, Anexo e comprovante.

## 5. Prazos de guarda

Em `relogios.md`, Prazos de guarda (fonte: `nucleo/lgpd.md`). A exclusão é automática, e a anonimização acontece no fim do contato dos 60 dias.
