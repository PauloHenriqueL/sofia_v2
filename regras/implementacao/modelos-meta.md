# Modelos de mensagem da Meta

Pela API oficial do WhatsApp, a Sofia só puxa conversa, ou volta a escrever depois de 24 horas sem resposta da pessoa, com um modelo aprovado antes pela Meta. Cada modelo tem texto fixo com variáveis: um modelo não serve para outro texto. Dentro da janela de 24 horas, o mesmo texto vai direto, sem modelo. Fonte: `nucleo/especificacao.md`, WhatsApp e Meta.

Todos os nomes são provisórios. O texto de cada modelo é o do texto fixo indicado, palavra por palavra. A categoria (utilidade ou marketing) a Meta decide, e a equipe confere (`conferir.md`).

Regras das variáveis (`nucleo/especificacao.md`, Variáveis dos modelos): nenhum modelo começa ou termina com variável, e duas variáveis nunca ficam lado a lado; o código troca quebra de linha e tabulação por espaço, junta espaços e corta no tamanho máximo, em toda variável, porque a Meta recusa a mensagem de outro jeito. Nos modelos para paciente, {{nome}} é o primeiro nome de quem conversa com a Sofia, e nunca vai vazio, porque a Meta não aceita.

## Núcleo

| Modelo | Texto | Para quem | Variáveis | Botões | Quando sai |
|---|---|---|---|---|---|
| `retomada_combinada` | `retomada.chamada` | quem pediu para ser chamada depois | nome | [Vamos retomar] [Agora não] | no dia e horário combinados, das 9h às 21h |
| `chamado_coordenadora` | `coordenadora.chamado` | a coordenadora | nome; quem e motivo (com o resumo ou o trecho) numa variável só | nenhum | a cada chamado, das 9h às 21h, menos os motivos `crise` e `risco`, que saem a qualquer hora |

## Terapia, para quem procura ou é paciente

| Modelo | Texto | Variáveis | Botões | Quando sai |
|---|---|---|---|---|
| `vaga_aberta` | `faixas.vaga_aberta` | nome, faixa | [Quero começar] [Agora não dá] [Não preciso mais] | quando os casos livres cobrem a fila da faixa, para todos dela, das 9h às 21h |
| `pagamento_recebido_horario` (a aprovar, decisão 39; o `pagamento_recebido`, com o texto antigo, fica sem uso) | `pagamento.recebido` | nome | [Vamos lá] | o pagamento cai com a janela fechada e a conversa ainda espera por ele |
| `pos_primeira_sessao` | `pos_sessao.paciente` | nome | [Tudo certo] [Teve, sim] | depois de "Aconteceu" ou do registro da sessão no Hamilton, uma vez; não sai quando a terapia é para outro adulto |
| `sessenta_dias` | `sessenta.abertura` | nome | nenhum (a pessoa responde com o número) | no dia do contato dos 60 dias |
| `sessenta_dias_lembrete` | `sessenta.lembrete` | nome | [Topo ajudar] [Prefiro não] | 3 dias depois, para quem não respondeu, uma vez |
| `pix_do_mes` | `mensalidade.pix_do_mes` | nome, mês | [Pagar com Pix] | no dia do vencimento, de manhã, para quem paga o Pix mês a mês |
| `migracao_asaas` | `transicao.migracao_asaas` | nome | [Escolher como pagar], que abre o link da assinatura | só se a equipe usar esse caminho na transição dos pacientes antigos (`troca.md`) |

## Terapia, para a equipe

| Modelo | Texto | Para quem | Variáveis | Botões | Quando sai |
|---|---|---|---|---|---|
| `confirmar_horario` (a aprovar, decisão 39) | `equipe.confirmar_horario` | o terapeuta | nome, paciente com a idade, dia, hora, primeira data | [Posso atender] [Não posso atender] | a pessoa escolhe o horário, antes de pagar |
| `pode_chamar` (a aprovar, decisão 39) | `equipe.pode_chamar` | o terapeuta | nome, paciente, dia, hora, quem chamar, telefone, primeira data, quem chamar de novo (a Meta não aceita repetir a variável) | [Já entrei em contato] [Não posso atender] | o pagamento do horário reservado cai; até a aprovação, sai o `paciente_novo` |
| `pode_chamar_em_conferencia` (a aprovar, decisão 39) | `equipe.pode_chamar_em_conferencia` | o terapeuta | as mesmas | os mesmos | o mesmo, com o pagamento em conferência; até a aprovação, sai o `paciente_novo_sem_pagamento` |
| `paciente_menor_de_idade` (a aprovar, decisão 39) | `equipe.menor_de_idade` | o terapeuta | paciente, idade, responsável | nenhum | junto com o aviso de paciente novo, quando o paciente tem menos de 18 anos |
| `horario_liberado` (a aprovar, decisão 39) | `equipe.horario_liberado` | o terapeuta | nome, paciente, dia, hora | nenhum | a pessoa não pagou no prazo ou escolheu outro horário |
| `paciente_novo` | `equipe.paciente_novo` | o terapeuta | nome, paciente, dia, hora, primeira data, quem chamar, telefone | [Vou chamar] [Não posso atender] | o horário é marcado, com o pagamento confirmado |
| `paciente_novo_sem_pagamento` | `equipe.paciente_novo`, sem "e já pagou a primeira mensalidade" | o terapeuta | as mesmas | as mesmas | com o pagamento em conferência, e na troca de terapeuta |
| `paciente_novo_sem_resposta` | `equipe.paciente_novo_sem_resposta` | a coordenadora e o supervisor, juntos | nome, Ontem, terapeuta, paciente, horário reservado, ele | [Vou ver] | 24 horas sem toque no aviso de paciente novo |
| `confirmacao_primeira_sessao` | `pos_sessao.confirmacao` | o terapeuta; depois o supervisor; depois a coordenadora | nome, paciente, terapeuta, data e hora | [Aconteceu] [Não aconteceu] [Foi remarcada] | 2 horas depois do horário marcado; 24 horas depois; 3 dias depois |
| `mensalidade_em_aberto` | `mensalidade.em_aberto` | o terapeuta, o supervisor e a coordenadora, juntos | nome, paciente, data, primeiro nome, terapeuta | [Tô ciente] [Já foi pago] | V + 7 dias sem pagamento |

## Parceiros (decisão 38; textos em `fluxos/parceiros/textos-fixos.md`)

| Modelo | Texto | Para quem | Quando sai |
|---|---|---|---|
| `paciente_novo_parceiro` | `parceiros.paciente_novo` | o terapeuta | no lugar do aviso de paciente novo, junto com o horário reservado, para quem vem por parceiro (nos dois modelos de pagamento) |
| `pos_primeira_sessao_parceiro` | `parceiros.pos_sessao` | o paciente | no lugar de `pos_primeira_sessao`, depois da primeira sessão de quem vem por parceiro (nos dois modelos de pagamento) |
| `lembrete_registro_parceiro` | `parceiros.lembrete_registro` | o terapeuta | dia 17, às 9h, para cada terapeuta com paciente de parceiro (rotina do mês, fora da entrega de 21/12) |

## Modelos de hoje

- **Ficam:** os lembretes de agenda dos terapeutas (a resposta aos botões deles é `agenda.resposta_botao`) e `inicio_contato_allos`, que a coordenadora usa para voltar a falar com o paciente fora da janela (estorno feito, horário encontrado, encontro da neuro, pagamento conferido).
- **Sai:** `convite_pesquisa_allos`.

## Para a equipe conferir com a Meta

- A categoria de cada modelo. Os mais sujeitos a cair em marketing: `retomada_combinada`, o lembrete dos 60 dias e `inicio_contato_allos`.
- Na aprovação, que nenhum modelo comece ou termine com variável e que nenhuma variável fique ao lado de outra (`chamado_coordenadora` já vai com {{quem}} e {{motivo}} numa só).
- Se os botões que abrem link (`pix_do_mes`, `migracao_asaas`) ficam como botão de link no modelo.
