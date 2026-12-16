# O que o Alan revisa antes de cada fase

Tudo o que Claude escreveu ou decidiu sem a revisão do Alan está marcado, nos arquivos, "a revisar na implementação". O contexto de cada item (o que acontece, o que foi decidido e por quê) está em `o-que-falta.md`, seção 2, pelo número. Antes de cada fase, o Alan revisa os itens dela, e a equipe marca aqui, com a data e o que mudou. O Claude Code não implementa um item que não esteja marcado.

Os itens 43 e 92 de `o-que-falta.md` só resumem as mudanças em material que o Alan já tinha aprovado, o 88 junta correções de arquivos que carregavam a regra antiga, e o 90 é um ajuste no teste da proteção do pacote; cada assunto está no item da fase. O que a revisão final mudou no caminho principal está nos próprios itens e no parágrafo "Revisão final" da seção 2.

## Fase 1 · Núcleo: dados, montagem e garantias

- [ ] **18.** Ferramentas novas, com nomes provisórios
- [ ] **21.** Ferramentas gerais em toda chamada
- [ ] **57.** Valor barrado

## Fase 2 · Mecanismos do núcleo

- [ ] **1.** Prompt de voz
- [ ] **8.** Crise
- [ ] **9.** Chamado para a coordenadora
- [ ] **11.** Lembrete das primeiras etapas
- [ ] **13.** Textos de hoje reescritos
- [ ] **14.** Número com mais de um cadastro
- [ ] **20.** Nome no reconhecimento
- [ ] **28.** Crise de quem vai ser atendido
- [ ] **29.** Paciente em risco contado pela equipe
- [ ] **30.** Depois da crise
- [ ] **31.** Quem fica com a conversa depois de um chamado
- [ ] **36.** Chamados de áudio, arquivo e falha
- [ ] **39.** Apagar o que contou
- [ ] **42.** Definição de crise na descoberta, nas objeções e no acompanhamento
- [ ] **44.** Crise de outra pessoa
- [ ] **45.** Crise de quem é da equipe
- [ ] **46.** Lista de palavras de crise
- [ ] **47.** Ameaça de outra pessoa
- [ ] **48.** Quando o lembrete não sai
- [ ] **49.** Criança com menos de 11 anos
- [ ] **50.** A volta da conversa
- [ ] **74.** Variáveis dos modelos da Meta
- [ ] **75.** Mensagem com a conversa na coordenadora
- [ ] **76.** Chamado do comprovante
- [ ] **78.** Áudio que não abriu
- [ ] **81.** Leitura na identificação
- [ ] **87.** Criança com menos de 11 anos: um chamado só
- [ ] **89.** Página de detalhes

## Fase 3 · Integrações

- [ ] **15.** Trocas
- [ ] **25.** Troca de terapeuta e assinatura
- [ ] **53.** Começar mais tarde depois de pagar: a cobrança já gerada

## Fase 4 · Terapia: a venda

- [ ] **2.** Voz da terapia
- [ ] **3.** Faixas
- [ ] **4.** Pagamento, dados e horário
- [ ] **5.** Abordagens
- [ ] **10.** Pagamento e dados
- [ ] **16.** Lembrete dos dados
- [ ] **17.** Aviso ao terapeuta quando quem marcou é outro adulto
- [ ] **19.** Valor para quem paga faixa
- [ ] **23.** Quem saiu da fila e volta
- [ ] **24.** Pagamento recebido com a conversa parada
- [ ] **26.** Quem só pode começar mais tarde e ainda não escolheu a clínica
- [ ] **27.** Resposta escrita no aviso de IA e na escolha
- [ ] **33.** Começar mais tarde depois da marcação
- [ ] **34.** Nome completo nos dados
- [ ] **35.** Preferência de abordagem nas objeções
- [ ] **37.** Sem data registrada até o horário reservado
- [ ] **38.** Ferramentas que faltavam
- [ ] **40.** Horário reservado
- [ ] **52.** Quem pagou com a janela fechada
- [ ] **54.** Devolução e fim do vínculo
- [ ] **55.** Reserva da faixa vencida
- [ ] **56.** Valor nas faixas
- [ ] **59.** Terapeuta que não pode atender, e troca antes de começar
- [ ] **60.** Busca de horário sem resultado
- [ ] **61.** Lista e data de começo
- [ ] **62.** Quem só pode começar mais tarde: quando a data adia a cobrança
- [ ] **63.** Retomada depois do fechamento do pitch
- [ ] **64.** Menor de idade que procura para si
- [ ] **69.** Frase da fila
- [ ] **70.** Horário e dados para outra pessoa
- [ ] **71.** Quem o terapeuta chama, quando o paciente é menor
- [ ] **72.** Nome do paciente antes dos dados
- [ ] **73.** "Os dois" e "as duas"
- [ ] **79.** Itens 22 e 24 completos
- [ ] **80.** Preferência de abordagem nas objeções
- [ ] **82.** Tabela de honorários repetida
- [ ] **83.** Adulto que não quis começar
- [ ] **85.** Qual retomada desliga o desvio da cobrança
- [ ] **86.** Quem marca a chamada de quem pagou e começa mais tarde

## Fase 5 · Terapia: depois da venda

- [ ] **6.** Modo paciente
- [ ] **7.** Modo equipe
- [ ] **12.** Respostas à equipe e ao paciente
- [ ] **22.** Sessão que não aconteceu
- [ ] **32.** Troca depois da primeira sessão
- [ ] **41.** Prompt do acompanhamento
- [ ] **51.** Problema contado depois da primeira sessão
- [ ] **58.** Mensalidade paga
- [ ] **65.** Contato que captura tudo
- [ ] **66.** "Vou ver" na confirmação da sessão
- [ ] **67.** Oferta de volta a quem está em terapia fora
- [ ] **68.** Indicações dos 60 dias

## Fase 6 · Neuro e parceiros

- [ ] **84.** Neuro e parceiros

## Fase 10 · Análise semanal

- [ ] **77.** Análise semanal sem nome
- [ ] **91.** Análise semanal e a LGPD
- [ ] Os limiares da análise semanal (8 pacientes para um alerta; 20 usos para um argumento), "a aprovar quando a análise entrar" (`fluxos/terapia/especificacao.md`, Análise semanal)

## Como marcar

`- [x] **N.** título · revisto pelo Alan em AAAA-MM-DD · sem mudança` ou `· mudou: (o que mudou no pacote)`.
