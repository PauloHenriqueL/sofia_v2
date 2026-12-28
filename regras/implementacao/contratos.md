# Contratos das ferramentas e dos motivos

O que o modelo pode chamar, onde, com o quê, e o que o sistema faz em seguida. As ferramentas só devolvem resultado ao modelo; o que a Sofia diz depois está no prompt da etapa. Os nomes são provisórios, mas iguais em todo o código. Se esta tabela e uma especificação discordarem, vale a especificação, e a divergência vai para `duvidas.md`.

---

## 1. Ferramentas gerais do núcleo

Vão em toda chamada ao modelo (`nucleo/especificacao.md`, Como cada chamada ao modelo é montada). Nas etapas da venda de cada fluxo, também `programar_retomada` e `mudar_caminho` com `outro_servico`.

| Ferramenta | Argumentos | O que o sistema faz | Fonte |
|---|---|---|---|
| `acionar_crise` | o trecho: as palavras da pessoa que mostram o risco. Vazio e sem outra ferramenta junto, a primeira chamada só pede a confirmação ao modelo; a segunda, ou a falha dele, aciona (decisão 43) | Para a etapa; manda `crise.pessoa`; chama a coordenadora com o motivo `crise`, que sai a qualquer hora, com o trecho numa linha só; a conversa passa para ela, até ela devolver. Uma mensagem que bate na lista `SINAIS_CRISE` tem o mesmo efeito | núcleo, Crise; `nucleo/textos-fixos.md`, Crise |
| `chamar_coordenadora` | `motivo` (os da etapa, seção 3) e `resumo`, de uma linha, com a primeira letra minúscula | Manda `coordenadora.chamado` com a frase do motivo (modelo fora da janela, com {{quem}} e {{motivo}} numa variável só; das 9h às 21h, menos `risco`), abre a pendência e aplica a regra de quem fica com a conversa (seção 3). No motivo `devolucao`, manda também `paciente.devolucao` à pessoa | núcleo, Passagem para a coordenadora |
| `mandar_duvida` (só na venda) | `duvida`, de uma linha, com a primeira letra minúscula e tudo o que a pessoa perguntou na mensagem | Manda `duvida.encaminhada` (na primeira resposta, `identificacao.apresentacao` antes) e abre o chamado com o motivo `duvida`, que só avisa. [Continuar o cadastro] segue de onde a conversa parou; [Esperar a resposta] manda `duvida.esperar` e, quando a coordenadora responde no painel (`duvida.resposta`), a Sofia retoma. Sem resposta, `duvida_sem_resposta` em 3 horas e `duvida.ainda_espera` em 23 | decisões 46 e 48; `nucleo/textos-fixos.md` |
| `registrar_pedido_dados` | o tipo (ver, corrigir, apagar) e o que a pessoa pediu | Abre a pendência no Hamilton para o encarregado de dados, com prazo de 15 dias. Se o pedido é apagar o que a pessoa contou na conversa, o código para na hora de mandar isso ao modelo | núcleo, Pendências; `nucleo/lgpd.md` |
| `programar_retomada` | o dia (o que ela escreveu, ou amanhã, semana que vem, mês que vem) | Agenda a retomada (regras em `relogios.md`) e manda `retomada.combinado`. No dia, `retomada.chamada` (modelo `retomada_combinada`); [Vamos retomar] volta à pergunta pendente, salvo o que o fluxo define. | núcleo, Retomada combinada |
| `mudar_caminho` | `outro_servico` | `outro_servico`: passa a conversa ao fluxo de destino pela entrada da ficha dele, levando o estado. | núcleo, De um fluxo para outro; `prompts/descoberta.md` |

---

## 2. Ferramentas de cada etapa

Os botões de `como_botao` são os listados em cada prompt; o sistema faz exatamente o que o toque faria.

### Identificação (núcleo, `nucleo/prompts/identificacao.md`)

| Ferramenta | Argumentos | O que o sistema faz |
|---|---|---|
| `registrar_identificacao` | `servico`; se a pessoa disse, `para_quem`, `nome` (o de quem escreve), `idade` e, quando o atendimento é para outra pessoa, `paciente` (como chamá-lo até saber o nome: "a sua filha") e `nome_paciente`; para quem volta depois de um fechamento, se o que a traz mudou | Leva a conversa ao fluxo, pela entrada da ficha, depois da fala do modelo. Na terapia, quem volta segue para a apresentação ou, se mudou, para o aviso |
| `como_botao` | o nome ou Outro assunto | A resposta escrita a `reconhecimento.qual_atendimento` |
| `enviar_opcoes` | nenhum | Manda `identificacao.opcoes` |
| `enviar_mensagem_preco` | nenhum | Manda `preco.antes_da_apresentacao` (ou `preco.na_apresentacao`, durante a apresentação); a conversa segue na etapa |

### Aviso e escolha (terapia, `prompts/aviso.md`)

`como_botao` (Pode perguntar, Só pelo horário; a escolha escrita fica registrada como o toque, com o que a pessoa escreveu), `oferecer_escolha` (a pergunta do modelo com os botões da escolha), `enviar_mensagem_preco`.

### Descoberta (terapia, `prompts/descoberta.md`)

| Ferramenta | Argumentos | O que o sistema faz |
|---|---|---|
| `registrar_descoberta` | `motivo`, `terapia_anterior`, `obrigatorio`, `comeca_a_partir_de`, `preferencias`, `paciente`, `sinais` | Atualiza o registro da descoberta (que não vai para o Hamilton nem para o terapeuta) |
| `registrar_nota` | a nota (1 a 10) e qual (`geral` ou `problema`) | Registra; o toque na lista registra sozinho |
| `confirmar_formulacao` | o texto | Manda o texto com [É isso] [Não é bem isso]; "É isso" registra |
| `registrar_formulacao` | o texto e o status | Registra; para quem procura para si, manda `descoberta.nota_problema`; para outra pessoa, devolve a vez ao modelo para a ponte |
| `enviar_mensagem_preco` | nenhum | Como na identificação |
| `enviar_ponte` | o texto da ponte | Manda a ponte e, em seguida, `apresentacao`; marca `aviso_60_dias` quando a terapia é para quem escreve |
| `mudar_caminho` | `outro_servico` | Seção 1 |

### Objeções (terapia, `prompts/objecoes.md`)

| Ferramenta | Argumentos | O que o sistema faz |
|---|---|---|
| `registrar_objecao` | o tipo; em `outra`, um resumo curto, sem nada da vida da pessoa; em `preco`, o `trecho` (como o que a trouxe aparece na vida dela) e `outra_coisa` | Evento do funil. Em `preco`, manda os textos prontos do valor, um passo por mensagem da pessoa: `sem_fidelidade` e `valor.escolha`; a sequência (`custo_de_nao_fazer` com o trecho, `tabela_honorarios`, se ainda não saiu, e o fechamento); a pergunta das faixas. O turno acaba, a não ser com `outra_coisa` (decisão 47) |
| `usar_argumento` | o identificador; no `vinculo`, se é isso que ela traz (já fez terapia e não deu certo) | Manda o texto do banco, com a regra do "E" do começo e a versão pelo campo de para quem é a terapia; marca como usado; evento. O modelo só recebe os argumentos que ainda valem (filtros em terapia, O que o sistema faz nesta etapa) |
| `oferecer_escolha` | o texto | Antes do fechamento do pitch, com os botões da decisão; depois, com os do fechamento |
| `como_botao` | o botão | Clínica Allos, Clínica-escola, Opções fora da Allos, Quero outras opções, Me chama depois, Me relembra |
| `programar_retomada` | o dia | Seção 1 |
| `enviar_valores` | nenhum | Manda `preco.valores`, com os valores que a pessoa viu |
| `registrar_condicao` | a condição (período do dia, cidade; obrigatória ou preferência) ou a data a partir da qual ela pode começar | Registra. Com a data a mais de duas semanas, a escolha da clínica não cobra: passa a vez a este prompt, uma vez só por venda (terapia, Etapa 9) |
| `indicar_fora` | `presencial`, com a cidade da tabela, a cidade dita e uma fala curta; ou `plano` | No presencial, a fala e as clínicas-escola da cidade (`faixas.ate_100_faculdades`); no plano, `fora.plano_de_saude`. Para quem recebeu o aviso dos 60 dias, `faixas.ate_100_bolha_3` (decisão 45) |
| `chamar_coordenadora` | `pedido_humano` ou `outro` | Seção 1 |

### Faixas (terapia, `prompts/faixas.md`)

`como_botao` (R$ 200 por mês, R$ 150 por mês, Até R$ 100 por mês, Clínica-escola, Fico na fila, R$ 250, sem fila, Opções fora da Allos, Quero começar, Agora não dá, Não preciso mais, Me chama depois); `oferecer_escolha` (com os botões da mensagem em que ela parou); `enviar_valores` (`preco.valores_faixa`, só com vaga no R$ 200 ou no R$ 150); `registrar_condicao` (a data mais adiante); `indicar_faculdades` (a cidade da tabela e a que a pessoa disse; manda `faixas.ate_100_faculdades` com os contatos); `programar_retomada`; `chamar_coordenadora` (`pedido_humano` ou `outro`). O botão de uma faixa, para quem saiu da fila e volta, confere a vaga de novo; com a reserva vencida, o sistema faz o mesmo antes de qualquer link.

### Pagamento, dados e horário (terapia, `prompts/pagamento-dados-horario.md`)

| Ferramenta | Argumentos | O que o sistema faz |
|---|---|---|
| `como_botao` | o botão | Pix Automático, Pix todo mês, Cartão, Clínica Allos, Clínica-escola, Chamar {{paciente}}, Falar comigo, Me chama depois e os horários da lista |
| `oferecer_escolha` | o texto | Com os botões do passo pendente |
| `enviar_valores` | nenhum | `preco.valores`; numa faixa, `preco.valores_faixa` |
| `conferir_pagamento` | nenhum | Confere no Asaas. Caiu: confirma e segue. Não caiu: `comprovante.em_conferencia`, a venda segue para os dados, e o código confere de novo em 15 minutos; se ainda não caiu, abre `pagamento_nao_aparece` |
| `registrar_dados` | nome do paciente, idade, gênero (quando o nome ou o vínculo deixa claro), WhatsApp do paciente, `responsavel_nome` (menor de 18), `para_quem` (se ela só disse agora) e o que mais a lista da equipe pedir | Registra; para menor sem responsável, `dados.responsavel` ou `dados.responsavel_outra_pessoa`; com tudo, segue para `horario.disponibilidade` (ou a fila do presencial). Dito antes do pagamento, ou corrigido depois, só registra |
| `presencial` (em todas as etapas da venda da terapia, até a marcação) | os dias em que pode ir à sede, depois da pergunta do sistema | O pedido: `presencial.primeiro_pedido` ou, se o estudo do online já saiu, `presencial.como_funciona`. Os dias: registra, e a venda segue para o que falta; com a clínica, o nome e a idade, `presencial.na_fila` e a pendência `presencial`. No painel, "Enviar" manda `presencial.achamos`, e "Não achei", `presencial.nao_achamos` |
| `registrar_disponibilidade` | os dias e períodos | Cada chamada é uma busca: manda `horario.lista` com até 3 horários pela ordem da escolha, sem data antes de `comeca_a_partir_de`. Busca sem nenhum horário não manda a lista e pede um texto ao modelo; conta como rodada. Depois da terceira busca sem nada que sirva, `horario.coordenadora` e o chamado |
| `registrar_condicao` | o que filtra a escolha (obrigatório ou preferência) ou a data a partir da qual ela pode começar | Registra; a lista de horários começa na data. Com a data a mais de duas semanas: antes de pagar, a escolha não cobra (uma vez só por venda); depois de pagar e antes da marcação, a data acerta o vencimento, e o modelo marca a chamada com `programar_retomada`, uma semana antes da data ou no dia que a pessoa pedir; depois da marcação, a data acerta o vencimento |
| `programar_retomada` | o dia | Seção 1 |
| `iniciar_troca` | o que ela quer diferente, se disse | Volta à escolha do horário (`horario.disponibilidade`), avisa a coordenadora (troca de terapeuta) e, no Hamilton, encerra o vínculo com motivo "troca" e marca com o novo, sem mexer na assinatura. O novo terapeuta recebe `equipe.paciente_novo` sem o trecho do pagamento. Quem paga faixa troca entre os terapeutas com as tags da faixa. Antes da primeira sessão, libera o horário antigo e cancela a confirmação e as pendências dele; depois da primeira sessão, não abre confirmação |
| `chamar_coordenadora` | `pedido_humano`, `devolucao` ou `outro` | Seção 1 |

### Contatos de acompanhamento (terapia, `prompts/acompanhamento.md`)

| Ferramenta | Argumentos | O que o sistema faz |
|---|---|---|
| `como_botao` | o botão | Os botões dos contatos, mais Me chama depois e Prefiro não ("Prefiro não" encerra o contato) |
| `programar_retomada` | o dia | Seção 1; [Vamos retomar] segue as perguntas de onde pararam |
| `registrar_nota` | a nota e qual | Registra |
| `registrar_problema` | a descrição e se ainda atrapalha | Registra; o sistema segue com `pos_sessao.continuar` |
| `registrar_motivo_saida` | as palavras, a categoria (terapeuta, valor, horário, já estava melhor, outro) e se o modelo já fechou | Registra; se o modelo já fechou, o fechamento fixo não sai |
| `iniciar_troca` | o que ela quer diferente | Como no pagamento, dados e horário |
| `enviar_formulacao_antiga` | o texto no passado | Manda o texto e, junto, `sessenta.nota_problema` |
| `confirmar_formulacao`, `registrar_formulacao` | como na descoberta | Depois, `sessenta.nota_nova` e `sessenta.nota_antes` |
| `chamar_coordenadora` | `problema` ou `devolucao` | Seção 1; `problema` só avisa, e o contato segue |
| `outro_assunto` | nenhum | Fecha o contato e passa a mensagem ao modo paciente (para quem não está em terapia na Allos, segue como quem volta a escrever). Vale também para quem ainda não tinha respondido nada ao contato e escreve outra coisa |

### Modo paciente (terapia, `prompts/paciente.md`)

| Ferramenta | O que o sistema faz |
|---|---|
| `iniciar_troca` | Como no pagamento, dados e horário; enquanto a escolha do novo horário está aberta, quem lê é o prompt de pagamento, dados e horário |
| `enviar_segunda_via` | Manda `paciente.segunda_via` com o link da cobrança em aberto |
| `trocar_forma_pagamento` | Manda `pagamento.forma`, sozinha, e depois o link da forma escolhida; enquanto a pergunta está aberta, quem lê é o prompt de pagamento, dados e horário (**Conferir:** como o Asaas troca a forma de uma assinatura) |
| `conferir_pagamento` | Como no pagamento; para quem já é paciente, `comprovante.em_conferencia` sai sem a última frase |
| `enviar_valores` | Manda `paciente.valor` (valor e dia do vencimento dela) |
| `chamar_coordenadora` | `pedido_humano`, `devolucao` ou `outro` |

### Modo equipe (terapia, `prompts/equipe.md`)

| Ferramenta | Argumentos | O que o sistema faz |
|---|---|---|
| `como_botao` | o botão e a pendência | O que o toque faria naquela pendência |
| `registrar_primeira_sessao` | data e hora | Atualiza no Hamilton a data da primeira sessão (até aí, vale a do horário reservado) |
| `confirmar_sessao` | aconteceu; remarcada, com a data; ou não resolvida, com um resumo | Aconteceu: `pos_sessao.aconteceu` e, ao paciente, `pos_sessao.paciente` (não sai quando a terapia é para outro adulto). Remarcada: `pos_sessao.remarcada_data`, e a confirmação recomeça 2 horas depois do novo horário, pelo terapeuta. Não resolvida: chamado com a frase própria, a não ser que quem respondeu seja a coordenadora |
| `resolver_pendencia` | uma linha do que ficou e se fecha | Registra; na mensalidade em aberto, o pagamento fecha sozinho |
| `registrar_pedido_ferias` | início, fim, se conversou com o supervisor, se avisou os pacientes, `observacao` | Registra o pedido como hoje; pode devolver erro, e o modelo pede só o que faltou |
| `chamar_coordenadora` | `outro` ou `risco` | Seção 1; nenhum chamado do modo equipe passa a conversa |

### Neuro e parceiros

Neuro: `programar_retomada`, `acionar_crise`, as gerais, `enviar_valores` (manda `neuro.valor`) e `registrar_convite` (feito, aceitou, adiou, recusou ou voltou a perguntar o próximo passo), com o nome e a idade de quem vai fazer a avaliação, o nome de quem escreve (`nome_de_quem_escreve`, quando é para outra pessoa) e a fala da Sofia: em aceitou e voltou, manda a fala e faz o chamado `neuro_reuniao`; faltando o nome ou a idade, devolve o que falta (`fluxos/neuro/`; decisão 41). Parceiros: `registrar_vinculo` (com o parceiro), `seguir_sem_beneficio`, `mudar_caminho` (com `outro_servico`) e as das etapas da terapia que o fluxo usa, sem as de pagamento e de preço, com `enviar_valores` mandando `parceiros.valor_paga_tudo` ou `parceiros.valor_desconto_em_folha`, pelo modelo de pagamento da ficha (`fluxos/parceiros/ficha.md`; decisão 38).

---

## 3. Motivos da chamada da coordenadora

A frase de cada motivo entra em `coordenadora.chamado` depois do nome da pessoa ({{quem}}). "Passa a conversa": a Sofia para de responder (`conversa.na_coordenadora`, uma vez) e não manda texto de etapa até a coordenadora devolver a conversa no painel ou fechar o chamado no Hamilton. "Só avisa": a Sofia segue com a pessoa. No modo equipe, nenhum chamado passa a conversa.

| Motivo | Quem abre | Frase | Conversa |
|---|---|---|---|
| `crise` | modelo (`acionar_crise`) ou a lista `SINAIS_CRISE` | escreveu algo que indica risco imediato e já recebeu o CVV, o SAMU e o 190: "{{trecho}}" | passa; sai a qualquer hora |
| `pedido_humano` | modelo | pediu para falar com uma pessoa | passa |
| `nao_e_paciente` | modelo | não procura atendimento: {{resumo}} | passa |
| `duvida` | modelo (`mandar_duvida`) | tem uma dúvida: {{resumo}} | só avisa; a resposta é dada na pendência, pelo painel |
| `duvida_sem_resposta` | sistema, 3 horas depois da dúvida ainda aberta | ainda espera a sua resposta: {{resumo}} | só avisa, sem pendência nova |
| `outro` | modelo | precisa de você: {{resumo}} | passa (no modo equipe, só avisa) |
| `pagamento_nao_aparece` | sistema, 15 minutos depois da conferência | disse que pagou, e o pagamento não aparece no Asaas | só avisa |
| Áudio que não abriu | sistema (`audio.sem_transcricao`) | mandou um áudio que não deu para abrir | passa |
| Arquivo | sistema (`anexo.recebido`) | mandou um arquivo | passa |
| Falha da Sofia | sistema (`falha.ia`) | ficou sem resposta, porque a Sofia teve um problema | passa (equipe: só avisa) |
| `devolucao` (terapia) | modelo | pediu a devolução da primeira mensalidade. O protocolo: estorno no Asaas, assinatura cancelada e o comprovante para a pessoa, com o convite para a ligação | passa |
| `risco` (terapia, modo equipe) | modelo | avisou que um paciente está em risco: {{resumo}} | só avisa; sai a qualquer hora |
| `problema` (terapia) | modelo, nos contatos de acompanhamento | contou um problema no atendimento: {{resumo}} | só avisa |
| Parou na marcação com tudo pago pelo parceiro (parceiros) | sistema, como o de quem pagou e não terminou, com o vínculo confirmado no lugar do pagamento | veio pela parceria com {{parceiro}} e parou antes de terminar a marcação | só avisa |
| Pagou e não terminou (terapia) | sistema: 24 horas depois do lembrete ou, com a janela fechada, do `pagamento_recebido` | pagou e parou antes de terminar a marcação | só avisa |
| Terapeuta que não pode atender (terapia) | sistema (`equipe.nao_posso_atender`, que já liberou o horário) | precisa de outro terapeuta, porque o escolhido não pode atender | só avisa |
| Troca de terapeuta (terapia) | sistema (`iniciar_troca`) | vai trocar de terapeuta, e quem atendia precisa saber | só avisa |
| Horário que não bate em três buscas (terapia) | sistema (`horario.coordenadora`) | não achou horário em três buscas | passa |
| Primeira sessão não resolvida (terapia) | sistema (`confirmar_sessao`, não resolvida) | tinha a primeira sessão marcada para {{data e hora}}, e ela não aconteceu nem tem data nova | só avisa |
| `neuro_reuniao` (neuro) | modelo | aceitou o encontro de apresentação com a diretora de neuropsicologia | passa |
| `neuro_voltou` (neuro; escrito pelo Claude em 23/12, a revisar) | modelo | voltou a perguntar o próximo passo da avaliação neuropsicológica, depois de adiar ou recusar o encontro de apresentação | passa |

Fontes: `nucleo/especificacao.md`, Passagem para a coordenadora; `nucleo/textos-fixos.md`, Chamado para a coordenadora; `fluxos/terapia/textos-fixos.md`, Motivos da terapia no chamado.
