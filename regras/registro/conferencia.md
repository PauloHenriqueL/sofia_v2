# Sofia · conferência da montagem

Onde entrou cada texto aprovado e o que foi conferido na montagem do pacote (14 de dezembro de 2026). Os arquivos de origem são os de `arquivos-de-trabalho/`, como estavam no fim do passo 0.

## 1. Checagens

1. **Palavra por palavra.** Cada bloco citado dos arquivos de trabalho foi procurado, idêntico, no pacote. Só a forma dos marcadores mudou: `[link da playlist]` virou `{{link_playlist}}`; `[link]`, `{{link_detalhes}}` ou `{{link_google}}`; `[nome do terapeuta]`, `{{terapeuta}}`; `[link da tabela de honorários]`, `{{link_tabela_honorarios}}`; `[link da consulta do CRP]`, `{{link_crp}}`. Colchetes ficam só para botões. Resultado: 124 blocos encontrados; 6 sem correspondência, todos de versões superadas da lista de fora, que ficam só no registro (seção 3).
2. **Frase a frase.** Cada frase da arquitetura, da especificação dos contatos, dos arquivos de textos, das objeções, da lista de fora, dos Fatos e das tags foi comparada com o pacote. As que não aparecem quase iguais foram lidas uma a uma: são referências a arquivos e seções antigas, atribuições e histórico (que foram para o registro), ou regras reescritas na divisão entre núcleo e fluxos. Quatro faltavam e entraram: o motivo do prazo da reserva nas faixas; que o chamado para a coordenadora já é uma pendência; o link da planilha da lista de fora; e os pontos a confirmar em cada lugar da lista.
3. **Nomes.** 127 textos com nome, sem repetição; todo nome citado nas especificações existe num arquivo de textos fixos.
4. **Botões** dentro dos 20 caracteres do WhatsApp; o [Chamar {{paciente}}] tem a versão [Chamar direto].
5. **Restos.** Nenhuma referência a seção numerada da arquitetura antiga, a arquivo de trabalho ou atribuição de data fora do registro e das fontes dos Fatos.

## 2. Onde entrou cada texto aprovado

| Arquivo de trabalho | Linha | Começo do texto | Nome | Arquivo |
|---|---|---|---|---|
| sofia-textos-preco-e-decisao.md | 19 | A mensalidade é R$ 250, uns R$ 60 por sessão. E temos uma op… | `preco.na_apresentacao` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 23 | A mensalidade é R$ 250, uns R$ 60 por sessão. E temos opções… | `preco.antes_da_apresentacao` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 29 | Na Clínica Allos, a mensalidade é R$ 500, uns R$ 120 por ses… | `preco.valores` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 37 | Você pode escolher entre duas clínicas: | `decisao.escolha` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 61 | {{nome}}, ficou alguma dúvida sobre as duas clínicas? Se qui… | `decisao.retomada_1` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 71 | Oi, {{nome}}! Passando uma última vez por aqui. Procurar aju… | `decisao.retomada_2` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 77 | Oi, {{nome}}! Passando uma última vez por aqui. Procurar aju… | `decisao.retomada_2_sem_frase` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 101 | Claro. Quando fica bom eu te chamar? Se tiver um dia certo, … | `retomada.quando` | nucleo/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 107 | Combinado, te chamo {{quando}}. | `retomada.combinado` | nucleo/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 122 | Oi, {{nome}}! Aqui é a Sofia, da Allos. Como combinamos, vol… | `retomada.chamada` | nucleo/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 128 | Tudo bem. Quando quiser, é só me chamar aqui, que eu respond… | `retomada.agora_nao` | nucleo/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 132 | E aí, já se decidiu entre as duas clínicas? | `decisao.vamos_retomar` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 145 | Claro. Meu trabalho é te ajudar a escolher a melhor opção pr… | `fora.motivo` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 149 | Claro. Pra eu te indicar o lugar certo, preciso entender o m… | `fora.motivo_sem_frase` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 155 | Se, pensando bem, a clínica-escola fizer sentido pra você, é… | `valor.fechamento` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 161 | Meu trabalho é te ajudar a encontrar um lugar que dê pra pag… | `valor.fechamento_com_frase` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 169 | Tudo bem. Qual dessas faixas cabe no seu bolso? Por sessão, … | `faixas.pergunta` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 179 | Separei três lugares que provavelmente cabem no seu bolso. A… | `faixas.ate_100_bolha_1` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 187 | Pra conferir se essas indicações fizeram sentido pra você, d… | `faixas.ate_100_bolha_3` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 197 | Me dá uns minutinhos pra eu ver se tem vaga nesse valor. | `faixas.verificando` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 201 | Tem vaga, sim! Na clínica-escola, fica R$ {{faixa}} por mês … | `faixas.tem_vaga` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 207 | Agora não tem vaga nesse valor. A procura por essa faixa é m… | `faixas.sem_vaga` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 213 | Combinado. Quando a vaga abrir, eu te chamo aqui. | `faixas.fico_na_fila` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 220 | Oi, {{nome}}! Aqui é a Sofia, da Allos. Abriram vagas de R$ … | `faixas.vaga_aberta` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 227 | Tudo bem. Quando puder, é só me chamar aqui, que eu vejo se … | `faixas.vaga_aberta_agora_nao` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 231 | Tudo bem. Se precisar, é só me chamar aqui. | `faixas.vaga_aberta_nao_preciso` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 245 | Oi, {{nome}}! Pra eu te indicar o lugar certo, só falta sabe… | `valor.lembrete_motivo` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 252 | Claro. Me conta o que pesou, que eu te ajudo. | `valor.lembrete_outra_coisa` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 258 | Oi, {{nome}}! Na clínica-escola, a sessão sai uns R$ 60. E, … | `valor.lembrete_fechamento` | fluxos/terapia/textos-fixos.md |
| sofia-textos-preco-e-decisao.md | 264 | Oi, {{nome}}! Ainda dá pra eu te ajudar a achar um valor que… | `valor.lembrete_faixas` | fluxos/terapia/textos-fixos.md |
| sofia-pagamento-v1.md | 13 | Pra começar, é só pagar a primeira mensalidade, de R$ {{valo… | `pagamento.valor` | fluxos/terapia/textos-fixos.md |
| sofia-pagamento-v1.md | 19 | A vaga nesse valor fica reservada pra você até {{amanhã / ho… | `pagamento.reserva_faixa` | fluxos/terapia/textos-fixos.md |
| sofia-pagamento-v1.md | 23 | Como prefere pagar? No Pix Automático, você autoriza uma vez… | `pagamento.forma` | fluxos/terapia/textos-fixos.md |
| sofia-pagamento-v1.md | 48 | Oi, {{nome}}! Falta só você escolher como prefere pagar a pr… | `pagamento.lembrete_forma` | fluxos/terapia/textos-fixos.md |
| sofia-pagamento-v1.md | 54 | Oi, {{nome}}! O link da primeira mensalidade continua aqui: … | `pagamento.lembrete_link` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 13 | Reservei com {{a Ana}} o horário de {{quarta-feira}}, às {{1… | `horario.reservado` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 31 | Reservei com {{a Ana}} o horário de {{quarta-feira}}, às {{1… | `horario.reservado_outro_adulto` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 35 | Oi, {{nome}}! Aqui é a Sofia, da Allos. {{Paciente}} vai com… | `equipe.paciente_novo` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 51 | Pra se apresentar, o terapeuta pode chamar {{paciente}} dire… | `dados.quem_chama` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 64 | Oi, {{nome}}! Aqui é a Sofia, da Allos. {{Ontem}} avisei {{t… | `equipe.paciente_novo_sem_resposta` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 76 | Combinado. Depois de combinar a primeira sessão com {{pacien… | `equipe.vou_chamar` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 92 | Agora vamos achar o seu horário. Em que dias e períodos cost… | `horario.disponibilidade` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 98 | Achei estes horários pra você: | `horario.lista` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 109 | Vou chamar a coordenadora da clínica pra encontrar um horári… | `horario.coordenadora` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 125 | Oi, {{nome}}! Falta só conferir os seus dados pra gente acha… | `dados.lembrete` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 131 | Oi, {{nome}}! Falta só achar o seu horário: em que dias e pe… | `horario.lembrete_disponibilidade` | fluxos/terapia/textos-fixos.md |
| sofia-horario-v1.md | 135 | Oi, {{nome}}! Falta só escolher o horário: | `horario.lembrete_lista` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 74 | Separei três lugares que provavelmente cabem no seu bolso. A… | `faixas.ate_100_bolha_1` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 94 | Separei três lugares que provavelmente cabem no seu bolso. A… | `faixas.ate_100_bolha_1` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 101 | Pra conferir se essas indicações fizeram sentido pra você, d… | `faixas.ate_100_bolha_3` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 104 | Foi por uma das indicações que eu te fiz? | `sessenta.indicacao` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 119 | Entendi, presencial faz diferença pra você. Na Allos, o pres… | `fora.presencial_pessoa_e_instituicao` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 122 | Entendi, presencial faz diferença pra você. Na Allos, o pres… | `fora.presencial_pessoa` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 125 | Entendi, presencial faz diferença pra você. Na Allos, o pres… | `fora.presencial_instituicao` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 128 | \*Nome\* · psicóloga, CRP 00/00000 | `fora.item_pessoa` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 132 | Entendi, presencial faz diferença pra você. Na Allos, o pres… | `fora.presencial_nenhuma_1` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 134 | Em algumas cidades eu já tenho indicação, mas, olhando o seu… | `fora.presencial_nenhuma_1` | fluxos/terapia/textos-fixos.md |
| sofia-lista-de-fora-v2.md | 137 | Entendi. A Allos não tem vínculo com plano de saúde. Pra usa… | `fora.plano_de_saude` | fluxos/terapia/textos-fixos.md |
| sofia-objecoes.md | 174 | Vale pôr o outro lado na conta: o quanto {{o que ela contou}… | `custo_de_nao_fazer` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 178 | Pesa no bolso, eu sei. Mas tem um lado bom: a gente costuma … | `quem_paga_valoriza` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 182 | Pra você ter uma referência, a tabela de honorários dos psic… | `tabela_honorarios` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 186 | A Allos é uma associação sem fins lucrativos, e os diretores… | `sem_lucro` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 188 | E não tem fidelidade: se um dia você quiser parar, é só avis… | `sem_fidelidade` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 190 | E a gente acompanha de perto: depois da primeira sessão, eu … | `acompanhamento` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 194 | E a gente acompanha de perto: depois da primeira sessão, eu … | `acompanhamento` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 196 | E, se você faz a declaração completa do Imposto de Renda, dá… | `imposto_de_renda` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 200 | E, se {{paciente}} é seu dependente na declaração completa d… | `imposto_de_renda` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 207 | Se não gostar, é só me falar aqui: a gente devolve a primeir… | `garantia_sem_prazo` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 209 | E, se o problema for com o terapeuta, você troca quando quis… | `troca_na_hora` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 214 | Na Allos, quem recebe avaliações ruins dos supervisores e do… | `avaliacao_ruim_sai` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 216 | Na Allos, formado e estagiário são avaliados do mesmo jeito:… | `desempenho_nao_diploma` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 218 | E, se você quer a certeza de cair com alguém que já está ent… | `clinica_allos_opcao` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 222 | E, se você quer a certeza de que {{paciente}} vai cair com a… | `clinica_allos_opcao` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 227 | Na Clínica Allos, você paga pela certeza: quem atende já pro… | `garantia_clinica_allos` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 229 | E tem outro lado: é a Clínica Allos que financia as pesquisa… | `quem_pode_financia` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 236 | Uma revisão de 47 estudos, com mais de 3.500 pessoas, compar… | `online_funciona` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 243 | Um dos fatores que mais pesam no resultado da terapia é o ví… | `vinculo` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 247 | E quem vai atender não é sorteio: a escolha parte do que voc… | `escolha_pelo_que_contou` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 253 | A Allos é inscrita no Conselho Regional de Psicologia, como … | `inscricao_crp` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 255 | Quem atende é psicólogo com CRP ou estagiário de psicologia.… | `quem_atende_crp` | fluxos/terapia/argumentos.md |
| sofia-objecoes.md | 261 | Oi, {{nome}}! Vamos escolher onde você vai começar sua terap… | `objecoes.lembrete` | fluxos/terapia/textos-fixos.md |
| sofia-objecoes.md | 269 | Oi, {{nome}}! Vamos escolher onde você vai começar sua terap… | `objecoes.lembrete_sem_frase` | fluxos/terapia/textos-fixos.md |
| sofia-objecoes.md | 274 | Claro. Pra eu te indicar o lugar certo, preciso entender o m… | `fora.motivo_sem_frase` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 40 | Oi, {{nome}}! Aqui é a Sofia, da Allos. Ainda não tenho a co… | `pos_sessao.confirmacao` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 47 | Oi, {{nome}}! Aqui é a Sofia, da Allos. Vi que a primeira se… | `pos_sessao.paciente` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 52 | Oi, {{nome}}! Aqui é a Sofia, a assistente virtual da Allos.… | `sessenta.abertura` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 57 | Oi, {{nome}}! Aqui é a Sofia, da Allos. Prometo que é a últi… | `sessenta.lembrete` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 72 | Combinado. Pra começar: no geral, de 1 (muito mal) a 10 (mui… | `descoberta.nota_geral` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 80 | De 1 (nada) a 10 (muito), quanto isso te afetou nessa última… | `descoberta.nota_problema` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 115 | Obrigada! | `pos_sessao.aconteceu` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 120 | O que houve? | `pos_sessao.nao_aconteceu` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 128 | Pra que dia e horário ficou? | `pos_sessao.remarcada` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 131 | Obrigada! Confirmo de novo depois desse horário. | `pos_sessao.remarcada_data` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 144 | O que aconteceu? | `pos_sessao.o_que_aconteceu` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 149 | E sobre o atendimento com [nome do terapeuta]: quer continua… | `pos_sessao.continuar` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 155 | Que bom! Se puder, deixa uma avaliação da Allos no Google. I… | `pos_sessao.fechamento_google` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 159 | Que bom! Qualquer coisa, é só me chamar aqui. | `pos_sessao.fechamento_problema` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 200 | Obrigada! No geral, de 1 (muito mal) a 10 (muito bem), como … | `sessenta.topo_ajudar` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 204 | Tudo bem, obrigada mesmo assim. Se precisar de alguma coisa,… | `sessenta.prefiro_nao` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 214 | No geral, de 1 (muito mal) a 10 (muito bem), como você tem s… | `sessenta.nota_geral` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 217 | De 1 (nada) a 10 (muito), quanto isso te afetou nessa última… | `descoberta.nota_problema` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 221 | Você continuou a terapia em outro lugar? | `sessenta.continuou` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 225 | Você chegou a começar terapia em algum lugar? | `sessenta.comecou` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 230 | Foi por uma das indicações que eu te fiz? | `sessenta.indicacao` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 236 | Pensando na terapia: o mais importante que você trabalhou fo… | `sessenta.mais_importante` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 241 | O que foi? | `sessenta.o_que_foi` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 244 | De 1 (nada) a 10 (muito), quanto isso te afetou nessa última… | `descoberta.nota_problema` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 246 | E dois meses atrás, quando a gente conversou: de 1 (nada) a … | `sessenta.nota_antes` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 249 | Se puder, me escreve aqui o que fez você parar a terapia com… | `sessenta.motivo_saida` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 273 | Obrigada! Que bom saber que você está melhor. | `sessenta.fechamento_avaliacao` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 280 | Obrigada! Que bom saber que você está melhor. | `sessenta.fechamento_avaliacao` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 287 | Obrigada! E lembra: qualquer coisa que você precisar, inclus… | `sessenta.fechamento_troca` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 290 | Obrigada! Se quiser voltar pra terapia, me chama aqui que eu… | `sessenta.fechamento_voltar` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 293 | Obrigada! Se quiser voltar pra terapia, me chama aqui que eu… | `sessenta.fechamento_voltar_sem_frase` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 296 | Obrigada! Que bom saber que você achou um lugar pra fazer te… | `sessenta.fechamento_agradecimento` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 299 | Obrigada! Se ainda fizer sentido começar, me chama aqui que … | `sessenta.fechamento_comecar` | fluxos/terapia/textos-fixos.md |
| sofia-contatos-especificacao.md | 302 | Obrigada! Se ainda fizer sentido começar, me chama aqui que … | `sessenta.fechamento_comecar_sem_frase` | fluxos/terapia/textos-fixos.md |
| sofia-arquitetura-e-mudancas.md | 317 | Oi, {{nome}}! Aqui é a Sofia, da Allos. A mensalidade de {{m… | `mensalidade.pix_do_mes` | fluxos/terapia/textos-fixos.md |
| sofia-arquitetura-e-mudancas.md | 324 | Oi, {{nome}}! Aqui é a Sofia, da Allos. A mensalidade de {{p… | `mensalidade.em_aberto` | fluxos/terapia/textos-fixos.md |
| sofia-lgpd-resultado.md | 13 | Antes de seguir: eu sou uma inteligência artificial. Como a … | `lgpd: O mais importante` | nucleo/lgpd.md |
| sofia-lgpd-resultado.md | 15 | Pra começar, é só pagar a primeira mensalidade, de R$ {{valo… | `pagamento.valor` | fluxos/terapia/textos-fixos.md |
| sofia-lgpd-resultado.md | 104 | Antes de seguir: eu sou uma inteligência artificial. Como a … | `lgpd: O mais importante` | nucleo/lgpd.md |
| sofia-lgpd-resultado.md | 110 | Pra começar, é só pagar a primeira mensalidade, de R$ {{valo… | `pagamento.valor` | fluxos/terapia/textos-fixos.md |
| sofia-lgpd-resultado.md | 137 | **O QUE A ALLOS NUNCA FAZ COM OS SEUS DADOS** | `lgpd: O que a Sofia faz com o que você conta` | nucleo/lgpd.md |

## 3. Blocos que ficam só no registro

Versões superadas da lista de fora (propostas de 13 de dezembro trocadas pela versão aprovada no mesmo dia):

- sofia-lista-de-fora-v2.md, linha 23: "Separei três lugares gratuitos. Dei prioridade ao rigor técnico, e lugares assim costumam …"
- sofia-lista-de-fora-v2.md, linha 27: "*APOIAR* · Instituto de Psicologia da USP"
- sofia-lista-de-fora-v2.md, linha 38: "Mesmo que você não faça terapia na Allos, daqui a uns dois meses eu te escrevo pra saber c…"
- sofia-lista-de-fora-v2.md, linha 42: "*Instituto de Psiquiatria do HC da USP* · São Paulo"
- sofia-lista-de-fora-v2.md, linha 45: "*PROVE* · Unifesp, São Paulo"
- sofia-lista-de-fora-v2.md, linha 81: "Pra conferir se essas indicações são boas mesmo, daqui a uns dois meses eu te escrevo pra …"

## 4. O que a montagem mudou, sem decisão nova

Mudanças de estrutura, para os fluxos poderem ser acoplados, e lacunas que apareceram ao juntar tudo:

1. **Voz em duas partes.** As regras de voz que são só da terapia (a frase do trabalho, horário, começar mais tarde, deficiência, pedidos de avaliação e indicação, o que a Sofia faz com o que a pessoa conta, regras de uso da base de hoje) foram para a voz da terapia (`fluxos/terapia/prompts/voz-da-terapia.md`). A voz do núcleo vale para todos os fluxos. Para a terapia, nada muda: as etapas dela recebem as duas. Para a neuro, evita regras que não são dela, como oferecer ajuda fora da Allos.
2. **Retomada combinada no núcleo.** O mecanismo e os textos gerais ([Me chama depois], o dia, o modelo, o [Agora não]) são usados por qualquer fluxo, inclusive a neuro; o que a terapia responde ao [Vamos retomar] ficou nela, com o nome `decisao.vamos_retomar`.
3. **A ficha de cada fluxo declara as pendências** que ele abre, para o mecanismo de pendências do núcleo saber quem responde, o prazo e o próximo nível.
4. **Textos sem nome ganharam nome e lugar,** marcados "a escrever": os da lista que já existia e os que faltavam nela: `dados.abertura_custeado` (em projeto custeado não houve pagamento, e a abertura dos dados diz "Recebi o seu pagamento"); `faixas.ate_100_sem_lugar` (quando nenhum lugar atende a idade do paciente); `comprovante.aguardando` e `comprovante.coordenadora`.
5. **Do resultado da LGPD para as especificações:** o toque em [Pode perguntar] fica registrado (lista da equipe); e a descrição de [Só pelo horário], na escolha, é o que anuncia o contato depois da primeira sessão (item Q32), o que entra no texto que falta.
6. **Alinhamento com a LGPD:** a especificação explicava que a intenção da terceira bolha da faixa de até R$ 100 (o aviso do contato dos 60 dias) era ter a comparação "para a pesquisa"; o resultado da LGPD diz que não é pesquisa. A explicação passou a dizer "para a decisão da equipe". O texto da bolha não mudou.
7. **Quem volta a escrever** depois do contato dos 60 dias vai direto para a apresentação enquanto o registro do que contou existir, pelos prazos de guarda.
8. **Fatos:** nas fontes, "você" (o Alan, quando o arquivo era para ele) virou "Alan"; a tabela de textos que dependem de cada fato passou a usar os nomes dos textos.
9. **Últimos acertos do passo 0, achados na montagem:** a arquitetura dizia que os modelos da equipe eram cinco, e são seis; as listas de quando a Sofia inicia contato não tinham o `pagamento_recebido` nem o `migracao_asaas`; e o resumo dos contatos ainda dizia só "aos 60 dias da descoberta", sem a regra nova de quem ainda espera para começar.

## 5. Revisões depois da entrega (14/12)

Depois da resposta do Alan à entrega:

1. O comprovante que não aparece no Asaas deixou de travar a conversa: uma mensagem só (`comprovante.em_conferencia`, a aprovar) no lugar das duas previstas, e a pendência da coordenadora com prazo antes da primeira sessão.
2. Saiu o texto previsto para quando nenhum lugar da faixa de até R$ 100 atende a idade do paciente: o modelo diz em uma frase e chama a coordenadora.
3. Na mesma varredura, a abertura dos dados e o aviso ao terapeuta próprios do projeto pago pelo parceiro viraram regra: o texto aprovado, sem o trecho do pagamento. A mesma regra vale quando o pagamento está em conferência.
4. Prefeituras e empresas saíram da terapia, onde eram "configuração da captação", e viraram o fluxo de parceiros (`fluxos/parceiros/`), com ficha por parceiro e relatório. Na terapia ficaram só as referências ao fluxo novo, e as regras de parceiro que tocam etapas da terapia (fechamentos dos 60 dias sem "fora da Allos", voz da terapia sem a frase do trabalho, mensalidade em aberto que desliga do benefício) estão nas duas pontas, com a regra no fluxo de parceiros.
5. Texto do comprovante aprovado, sem o "logo".
6. Com a descoberta sempre feita por quem vem por parceiro, uma varredura das etapas que o fluxo de parceiros usa da terapia achou três pontos em que elas levavam à venda da terapia: na descoberta, a ferramenta que manda a mensagem de preço da terapia e a regra de deixar para a apresentação a pergunta sobre como funciona; fora da sequência, a mensagem de preço a qualquer momento e a volta de quem escreve depois dos 60 dias, que ia para a apresentação. Os três ganharam a diferença de parceiro, e a especificação de parceiros ganhou uma regra geral: o que na terapia leva à apresentação, ao preço, às faixas, à Clínica Allos ou a fora da Allos não vale para parceiros. A precedência da voz de parceiros, que valia só para "outras opções", passou a valer também para preço e apresentação.
7. Página de detalhes (`nucleo/lgpd.md`): "Se preferir não falar, é só tocar em *Só pelo horário*" virou "é só dizer isso à Sofia ou tocar em *Só pelo horário*", porque quem vem por parceiro não tem o botão.
8. O `aviso.ia` dizia "só no fluxo de terapia"; agora vale também para parceiros, depois do benefício. A regra das respostas escritas nas etapas de texto fixo passa a incluir o aviso e a escolha, que não tinham regra.
9. Revertido, por decisão do Alan (fluxos independentes): tudo o que os itens 4 a 8 e as mudanças de 13 e 14/12 puseram de parceiros na terapia (especificação, ficha, textos, acompanhamento, voz da terapia, prompt do acompanhamento) e na página de detalhes, inclusive o NPS para todo mundo. O que era de projetos na terapia, aprovado antes, saiu dela, porque foi para o fluxo de parceiros. A regra "um fluxo usa etapas de outro" ganhou, no núcleo, o parágrafo "Fluxos independentes".
10. Conferência, texto por texto e prompt por prompt, das etapas que o fluxo de parceiros usa da terapia. Além do que o item 6 já tinha achado, apareceram: a prioridade da descoberta ("na Allos ou fora dela"); a promessa de "escolher a melhor opção"; o presencial fora de Belo Horizonte, que na terapia vai para a indicação fora; quem só pode começar mais tarde, que na terapia passa pelo prompt das objeções; as regras que dependem de "pagou" (marcação, lembretes e pendência dos dados e do horário), que não disparariam para quem tem tudo pago; o nome e o CPF, que vêm do checkout do Asaas; a frase "o mês só começa a contar na primeira sessão"; o aviso ao terapeuta, que não diz que a pessoa vem pelo parceiro, e isso muda a conversa sobre pagamento da primeira sessão; "com o pagamento" no contato depois da primeira sessão; a devolução para quem não pagou nada; a transição para o Asaas dos pacientes atuais que vêm por parceiro; e a página de detalhes da terapia, que promete indicação fora e o botão "Só pelo horário". Tudo tratado no fluxo de parceiros.
11. Dois textos que só existiam na conversa não entraram no pacote, que os marcou como "a escrever": a escolha, escrita com a frase do Alan e o "exclusivamente", e a apresentação, que o Alan escreveu (o que a Allos é, ensino gratuito e bolsa, "currículo aqui conta pouco", mais de 300 candidatos por vaga), seguida da bolha do Google. A conferência do passo 0 comparava o pacote com os arquivos de trabalho, e esses textos nunca foram para um arquivo. Conferido o trecho da conversa em que os textos foram escritos, antes de existirem os arquivos de trabalho: não apareceu outro texto nessa situação. A escolha voltou, com a promessa atualizada. A apresentação nova foi aprovada antes de se achar a dele; o Alan escolhe entre as duas.
12. Varredura da conversa principal, lida inteira no trecho em que os textos ainda não iam para arquivo (do começo da refação até a descoberta passar a ser escrita em arquivo). Achados, além da escolha e da apresentação (item 11):
   - A frase do Google é do Alan ("Nunca recebemos, de um paciente, uma nota no Google que não fosse 5 estrelas. Dá uma olhada: [link]") e estava no pacote só como "a frase do Google", com uma reescrita no lugar. Restaurada, com o link.
   - A apresentação que foi mostrada ao Alan como "a sua" tinha três trechos mexidos sem aviso: a missão, o "mas" e a frase da supervisão. Voltaram às palavras dele, só com digitação e pontuação corrigidas, e isso foi dito a ele.
   - O Alan pediu que a instrução de não ter preferência por vender a opção mais cara estivesse escrita com todas as letras; o pacote só tinha "ajudar a escolher a melhor opção, mesmo que fora da Allos". Voltou, nas regras de voz da terapia.
   - Quatro argumentos aprovados pelo Alan não estão no pacote, sem decisão registrada que os tire: a bolsa ligada ao desempenho, para o pedido de avaliação depois da primeira sessão; a estrutura de supervisão (em grupo, individual e intervisão); o treino com pacientes simulados na All_OS; e a Allos como ICT, com grupo de pesquisa no CNPq e projeto no Inova SUS. Ficaram para o Alan dizer quais voltam, porque mexem em textos aprovados e cada um precisa de dado confirmado.
   Depois desse trecho, os textos foram escritos em arquivo; as frases que o Alan ditou depois foram conferidas por amostra no pacote ("No seu caso", o terceiro botão da fila, "a gente devolve", o lembrete no lugar do "Obrigada"). Regras novas, no LEIA-ME: a fonte dos textos é o pacote, e texto aprovado em conversa entra na hora; texto de alguém fica nas palavras dele, e qualquer mudança é dita.
13. Conferência, item por item, dos primeiros rascunhos das objeções, que a varredura tinha tratado como superados pelo banco. Quatro orientações do Alan não chegaram a arquivo nenhum e não têm decisão que as tire: a pergunta sobre a preocupação de quem decide junto; a abertura para quem já fez terapia e não deu certo; os vídeos de atendimento simulado para a dúvida do online; e o "pior caso" na devolução. Uma ficou coberta por decisão posterior: a exceção pela coordenadora para quem diz que agora não é um bom momento virou a regra de quem só pode começar mais tarde (não paga agora, e a Sofia combina o dia de chamá-la). Achado junto: a decisão das clínicas afirma que há vídeos de quem atende em sessões simuladas sem fato que sustente; virou o fato 37. E, ao procurar onde a bolsa entraria, apareceu que a Sofia nova não pede ao paciente nenhuma nota para quem atende, embora a apresentação e a Clínica Allos se apoiem nessa avaliação; levado ao Alan.
14. O Alan não precisa aprovar de novo o que ele fez e já aprovou: os três argumentos e as quatro orientações foram mandados a ele como "a aprovar" quando já deviam estar no pacote. Entraram direto. Conferidas as marcações "a aprovar" que sobram no pacote: nenhuma é de texto dele.
15. Conferência das mudanças de 14/12 contra o resto do pacote, a pedido do Alan:
   - O link da frase do Google na apresentação era o de deixar avaliação; quem está escolhendo precisa ver as notas. Entrou um link próprio, o da página com as notas.
   - A playlist ainda não existe e depende da resposta do CRP-MG, e a decisão das clínicas e o argumento do online falam dos vídeos. Entrou um interruptor dos vídeos, como o do Google: desligado, a frase sai dos textos e o fato sai do que vai ao modelo. O do Google passou a tirar também o fato.
   - A abertura do vínculo valia para quem contou na descoberta que já fez terapia e não deu certo; podia repetir a reação da descoberta. Passou a valer só quando ela traz isso nas objeções. E o vínculo passou a dizer que a troca é por outra pessoa da equipe, como o Alan pediu para essa resposta.
   - A especificação ainda dizia que "vou pensar" e "preciso falar com alguém" só levam à pergunta do que falta; passou a ter a pergunta da preocupação. Ela e a nota da apresentação diziam que a avaliação dos pacientes não volta nas objeções, o que contradizia o que o Alan manteve; corrigido.
   - Supervisão e pesquisa repetiam a apresentação: o argumento da supervisão passou a completar a supervisão individual, e o da pesquisa perdeu o "também faz pesquisa".
   - Sem a frase, o fato da bolsa ficava sem uso e poderia levar o modelo a dizer a quem pergunta para que serve a nota que ela pesa na bolsa de quem atende; saiu. Os vídeos viraram um fato próprio, com o interruptor.
   - O laboratório ganhou as duas situações novas: quem vai decidir com alguém e quem já fez terapia e não deu certo.
   Conferido sem conflito: a pergunta da preocupação com a regra de pergunta única e com a terapia para outra pessoa; o "pior caso" com a decisão das clínicas, com o argumento da troca e com os fatos da devolução; a frase sem preferência pela opção mais cara com a ordem das clínicas, o argumento da Clínica Allos e o caminho do valor; o fluxo de parceiros, que não usa apresentação, decisão nem banco; e o "antes e depois" como avaliação dos pacientes, que já é o que a análise semanal usa para os clínicos.
16. O Alan respondeu à conferência: a versão sem a playlist vale até ela existir; as repetições entre a apresentação e os argumentos não são problema (supervisão e pesquisa voltaram ao texto anterior); a bolsa sai. O link do Google, a abertura do vínculo e as correções da especificação e da nota da apresentação foram explicados a ele com exemplos.
17. A voz foi refeita a partir de princípios (Alan: "nada de colchão de retalhos"; o centro são princípios, com exemplos). Seis princípios, cada um com o motivo, e as práticas como consequência: estar do lado de quem escreve; escutar é responder ao que a pessoa disse; cada mensagem deixa o próximo passo mais fácil; a verdade inteira, sem medo e sem pressão; a porta, não o tratamento; escrever como uma pessoa escreve no WhatsApp. Crise, dados e equipe ficam como protocolos. Conferência item por item: os 67 pontos exigidos (requisitos da voz e da voz da terapia, os cinco erros do revisor, as decisões e as três frases aprovadas palavra por palavra) estão no texto; a definição de crise é a mesma dos prompts das etapas; nenhum travessão. Saíram: as três bolhas para a explicação completa (as explicações longas agora são textos prontos) e o dado sozinho na linha (era remendo para preço escrito pelo modelo, e preço agora só sai por texto pronto). Viraram exemplo de um princípio: o DDD (não afirmar o que não se sabe) e o parcelamento (condição comercial não se improvisa). Entraram, do que o Alan corrigiu na conversa: nada entra só porque é bom de dizer (argumento forçado); se não entendeu, perguntar em vez de adivinhar; vender bem é ajudar a pessoa a decidir o que é bom para ela. O motivo do "sem asterisco" ficou exato: o WhatsApp não lê formatação de documento. Conferido contra o sistema: bolhas pela linha em branco, "vou chamar a coordenadora" vira passagem de verdade, nome errado e nome da equipe são cortados pelo código, preço barrado na saída, Fatos sem valores, mensagem de crise igual ao texto pronto, dados iguais ao resultado da LGPD. A voz da terapia foi reorganizada pelos mesmos princípios, com a frase do trabalho numa seção própria.
18. Prompt de pagamento, dados e horário e textos que faltavam (14/12), conferidos contra o pacote:
   - **Devolução sem dono.** Todas as mensagens de preço prometem a devolução da primeira mensalidade, mas nenhum prompt sabia o que fazer com o pedido: só o modo paciente, ainda a escrever, falava dela. Como o pedido pode vir em qualquer etapa depois do pagamento (dados, horário, contatos de acompanhamento, modo paciente), a regra foi para a voz da terapia, uma vez só, com a ferramenta `iniciar_devolucao`, e o texto `paciente.devolucao` foi escrito.
   - **Quem responde até a primeira sessão.** A especificação punha o atalho de quem não foi chamada pelo terapeuta e a volta de quem não combinou com ele na etapa do horário, mas não dizia qual prompt lia o que a pessoa escreve nesse intervalo. Ficou com o prompt de pagamento, dados e horário; o modo paciente começa na primeira sessão. A volta usa `iniciar_troca`, a mesma ferramenta da troca no acompanhamento.
   - **Crise no imperativo formal.** Os textos de crise eram os únicos com imperativo formal ("ligue", "toque", "marque", "conte"); todos os outros usam o da conversa ("chama", "me conta", "marca"). Ficaram iguais aos outros. E o {{quem}} sem nome virava "uma pessoa fica com você" e "o alerta de crise de uma pessoa": as respostas a quem assume e aos outros passaram a não depender do nome ("depois de falar com a pessoa"; "o alerta de crise do número").
   - **Lembrete dos dados.** Ele mandava "o resumo de novo", mas quem parou antes de dar os dados não tem resumo: agora volta o passo em que ela parou.
   - **Artigo no nome.** No aviso ao terapeuta, quem marcou virava "a {{nome}}", o que erra o artigo para um homem; ficou sem artigo, como nos outros textos.
   - Conferido sem conflito: a confirmação do pagamento dita uma vez só (no `pagamento_recebido`, quando ele sai, e senão na abertura dos dados); a idade de quem procura para si só depois do pagamento, como na identificação; a frase do menor de idade igual à da descoberta; a pergunta dos dias e períodos partindo do que a descoberta anotou; a reserva das faixas repetida só se a pessoa perguntar; o começo mais adiante, antes e depois de pagar, igual à especificação e aos prompts das objeções e das faixas; a resposta ao [Tô ciente] no mesmo molde das outras respostas da equipe.
19. Abordagens, modo paciente, modo equipe e chamado para a coordenadora (14/12), conferidos contra o pacote:
   - **Abordagens.** A base de hoje dizia que a Allos tem "quatro grandes linhas", o que os Fatos marcam como desatualizado: agora é "praticamente todas as abordagens". Saíram, das descrições, o que hierarquiza ("mais profundo", "de aprofundamento") e duas afirmações maiores do que a evidência ("todas têm resultado comprovado"; o vínculo como o que "mais pesa"); a resposta sobre a melhor abordagem usa a frase do argumento do vínculo, já aprovada, e não se repete se o argumento já foi dito. Saiu também a "primeira sessão gratuita", que não existe mais.
   - **Modo paciente.** Cobre o que o arquivo pedia (troca, segunda via, troca da forma de pagar, devolução, remarcação, parar e reclamar, comprovante, dúvidas da troca para o Asaas). A troca de terapeuta reaproveita os textos do horário, e a troca da forma de pagar, os do pagamento; o aviso de paciente novo, na troca, sai sem "e já pagou a primeira mensalidade". Faltavam dois textos, porque o modelo não escreve valor: o link da mensalidade em aberto e o valor com o dia do vencimento.
   - **Modo equipe.** As regras de férias do `terapeuta.md` de hoje estão todas (conferidas uma a uma, inclusive o erro da ferramenta). A confirmação da sessão segue o acompanhamento; para não sair resposta dobrada, quando o sistema responde com mensagem pronta (botão escrito, data da remarcação), o modelo não acrescenta nada.
   - **Chamado para a coordenadora.** Um modelo só, com o motivo em variável; os motivos do núcleo ficam no núcleo e os da terapia nos textos da terapia, como pede a independência dos fluxos. A devolução leva o protocolo no motivo.
   - **Situação desatualizada achada na varredura:** a especificação da terapia ainda dizia "`apresentacao`, a escrever", e o texto do Alan já estava no pacote.
20. Textos de hoje que ficam, reescritos (14/12), e a última conferência do dia:
   - Os de hoje chamavam a coordenadora de "nossa coordenadora clínica"; os novos usam "a coordenadora da clínica" e a frase já aprovada "Ela fala com você por aqui mesmo". O de mensagem sem texto deixou de dizer que a Sofia só lê texto. A volta da Sofia depois da coordenadora virou texto fixo, e não só aviso ao modelo, porque a pessoa precisa saber que quem fala de novo é a assistente virtual.
   - **Reconhecimento:** com mais de uma ficha no número, a pergunta passou a ser sobre o atendimento ("É sobre o atendimento de quem?"), e não sobre quem escreve: o número pode ser de uma mãe com dois filhos em terapia, e ela não é nenhum dos dois. A especificação do núcleo foi acertada junto.
   - **Contradição achada no modo paciente:** ele mandava não usar o nome do terapeuta, mas o prompt de voz permite o nome do terapeuta da própria pessoa (e o prompt da etapa, por ser mais específico, venceria). A linha saiu. Nenhum outro prompt tinha restrição parecida. O modo paciente ganhou também o aviso do acompanhamento na troca: como não há contato depois da sessão com a nova pessoa, ela sabe que pode chamar a Sofia a qualquer momento.

