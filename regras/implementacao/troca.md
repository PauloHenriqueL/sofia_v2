# A troca: o que precisa estar pronto e a transição

Tudo entra junto, com calma, quando estiver pronto e testado no laboratório. Nada vai ao ar em partes. A exceção é a análise semanal, que pode entrar depois, porque lê o histórico que o sistema grava desde o primeiro dia.

## O que precisa estar pronto antes da troca

A equipe marca cada item, com a data e quem conferiu. O Alan dá o ok final.

- [ ] Todos os textos e prompts aprovados: nada marcado "a escrever" ou "a revisar na implementação" (`o-que-falta.md`; `revisao-do-alan.md`).
- [ ] Ligação com o Asaas: cliente, assinatura, avisos de pagamento, troca da forma de pagar, mudança da data da próxima cobrança, cancelamento no fim do vínculo (menos na troca de terapeuta).
- [ ] Ajustes do Hamilton: agenda, perfis, tags (com o sinal da troca manual e as explicações), marcação, cadastro sem o que a descoberta registrou, vínculo, pendências, contatos da equipe e supervisores.
- [ ] Modelos aprovados pela Meta, o que pode levar dias (`modelos-meta.md`).
- [ ] O que a LGPD pede da implementação (`nucleo/lgpd.md`, seção 3, lista da equipe): página de detalhes dos dados no ar; OpenAI com residência na Europa, inclusive para a transcrição dos áudios, e sem compartilhar dados para treino; servidor e banco da Sofia em Frankfurt; checkout do Asaas sem dados do cliente; prazos de guarda com exclusão automática e anonimização no fim do contato dos 60 dias; registros técnicos sem o texto das mensagens; registro de todo acesso às conversas; acesso restrito ao banco, ao painel e à planilha da lista de fora; chaves fora do código; registro do toque em [Pode perguntar]; pendência no Hamilton para os pedidos sobre dados; telefone ou e-mail da Allos no perfil do WhatsApp.
- [ ] O que está fora do sistema e é necessário no primeiro dia (`o-que-falta.md`, Fora do sistema): a lista de encaminhamento externo conferida por telefone, com a autorização de cada pessoa de confiança; os dois links do Google; o critério de "mais bem avaliados" da Clínica Allos aplicado às tags.
- [ ] Laboratório rodado com as personas novas e todos os testes e cenários de `testes.md` passando.
- [ ] A equipe treinada na rotina nova (`fluxos/terapia/especificacao.md`, Rotina da equipe): agenda e perfil em dia, respostas às pendências, confirmação da sessão, mensalidade em aberto.

## Transição

Os pacientes atuais e quem foi cadastrado antes da troca ficam com a equipe, que decide como passam para o jeito novo (Alan, 14/12: "não se preocupe com pacientes antigos"). O que o pacote já tem serve de ponto de partida, sem obrigação: o grupo cadastrado antes segue o combinado antigo (primeira sessão gratuita) com a coordenadora, e a conversa de cobrança de hoje (`cobranca.md`) fica só até ele acabar; os pacientes atuais migram para a assinatura do Asaas pelo modelo `migracao_asaas` (`transicao.migracao_asaas`).
