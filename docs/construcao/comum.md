# Regras comuns a todos os construtores

Pasta (worktree git, rode tudo daqui):
`/home/paulo/Documentos/projetos/allos/sofia_v2/.claude/worktrees/sofia-nova-build-bd59fc`.
Tudo em português do Brasil (código, nomes, textos). Fuso America/Sao_Paulo. Prazo da construção
inteira: sexta, 18/12/2026, à noite; no fim de semana o número passa da Sofia antiga para esta e
o Alan testa conversando com ela.

**Retomada:** um construtor anterior começou esta mesma parte e foi parado. O que já existe nos
seus arquivos é ponto de partida: leia, aproveite o que estiver certo e continue.

## Copy: fidelidade absoluta (pedido explícito do Victor)

Os textos fixos que a Sofia manda são os que o Alan montou, sem edição nenhuma.

- Todo texto fixo sai byte a byte como está em `regras/` (ou como a equipe salvou no painel,
  decisão 23), só com os marcadores `{{...}}` trocados pelo código. Uma citação = uma mensagem do
  WhatsApp, com os botões exatos do arquivo.
- Proibido: corrigir digitação, trocar pontuação, aspas, emoji, negrito, quebra de linha; juntar
  ou dividir; resumir; "melhorar"; copiar o texto para dentro do código ou de um template.
- Versões de um texto: só pelos nomes que existem. O código nunca gera uma versão por substituição
  de trechos. As versões que o pacote descreve só em prosa ("X vira Y") estão sendo escritas por
  extenso em `regras/`, com nome próprio, por um agente à parte; a lista fica em
  `docs/construcao/versoes.md` (use os nomes dela; se ainda não existir quando você precisar,
  escreva contra o nome base + o sufixo descrito lá e anote no relatório).
- O modelo escolhe texto pelo nome, numa lista fechada da etapa; nunca escreve texto fixo.
- Faltou texto para um caso: o caso vai para a coordenadora e você anota em
  `regras/implementacao/duvidas.md` (decisão 25). Não pare para perguntar.
- O revisor confere isso com um script que compara cada texto enviado com o do arquivo.

## Outras regras

- Leia `CLAUDE.md`, `docs/arquitetura.md` (o contrato entre as partes) e
  `docs/decisoes-da-equipe.md` inteiro (as decisões valem acima do pacote) antes de tudo.
- NÃO leia nem copie nada do repositório da Sofia antiga (`allos/sofia`).
- Só mexa nos seus arquivos (ver o seu briefing). Use as portas `api.py` dos outros.
- Sem testes automáticos (pedido do Victor): não escreva teste nem rode suíte. Verifique rodando
  de verdade, com scripts descartáveis em `/tmp/claude-1000/s/509377755908/scratchpad` (fora do
  repositório) e dados fictícios.
- Hamilton de PRODUÇÃO (decisão 20), com dados reais: leituras sem imprimir dado pessoal (mostre
  contagens); escritas só com paciente fictício ("Teste Sofia Nova ...") e marcação só com a
  terapeuta 88. Anote todo id criado no Hamilton.
- `ENVIRONMENT=development`: o WhatsApp não envia nada de verdade. OpenAI real, só dado fictício.
- Nenhum dado real de paciente em log, print ou arquivo. Logs sem o texto das mensagens.
- Código enxuto: sem função que só repassa, sem comentário que repete o código, sem código
  morto, sem try/except que só relança, sem print de depuração, sem funcionalidade não pedida.
- NÃO faça commit nem push. O orquestrador commita depois do ok do revisor.
- Ao terminar (ou se o contexto estiver acabando), entregue um RELATÓRIO: arquivos; o que está
  pronto e verificado (comando e resultado); o que falta; o que precisa dos outros (assinaturas);
  ids criados no Hamilton; dúvidas anotadas.
