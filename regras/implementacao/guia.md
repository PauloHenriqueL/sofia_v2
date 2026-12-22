# Sofia nova · guia de implementação

Para a IA que implementa (o Claude Code) e para quem acompanha. Diz em que ordem construir, o que ler antes de cada parte e como saber que ela ficou pronta. As regras de comportamento estão nas especificações; este guia aponta para elas e junta o que está espalhado. Se o guia e uma especificação discordarem, vale a especificação, e a divergência vai para `duvidas.md`.

---

## 1. Como usar este guia

- Leia `CLAUDE.md` (na raiz do pacote) e este arquivo inteiro antes de começar.
- Trabalhe uma fase por vez, na ordem. Cada fase tem: o objetivo, o que ler, o que construir, o que fica para depois, o que precisa estar revisto ou conferido antes e quando ela está pronta.
- Antes de construir uma fase, apresente à equipe o plano dela: os arquivos do código que vai mudar, o que vai criar e os testes. Só comece depois do ok.
- Os arquivos de apoio desta pasta:

| Arquivo | O que tem | Quem escreve |
|---|---|---|
| `contratos.md` | Cada ferramenta do modelo: onde vale, argumentos, o que o sistema faz, que texto sai. Os motivos de chamada da coordenadora | o pacote |
| `estado-e-eventos.md` | Os campos do estado da conversa, os eventos do funil, as pendências e os prazos de guarda | o pacote |
| `relogios.md` | Todos os prazos e horários num lugar só | o pacote |
| `modelos-meta.md` | Todos os modelos de mensagem da Meta | o pacote |
| `testes.md` | Os testes de cada fase, as personas do laboratório e os cenários de aceitação | o pacote |
| `revisao-do-alan.md` | O que o Alan precisa revisar antes de cada fase | o pacote; a equipe marca o que foi revisto |
| `conferir.md` | O que a equipe levanta antes de cada fase | o pacote; a equipe responde |
| `progresso.md` | O andamento, fase a fase | o Claude Code |
| `duvidas.md` | As perguntas que o pacote não responde | o Claude Code; a equipe responde |
| `mapa-do-codigo.md` | O código de hoje e o que acontece com cada parte | o Claude Code, na Fase 0 |
| `troca.md` | O que precisa estar pronto antes de ir ao ar, e a transição | o pacote |

---

## 2. A Sofia nova em uma página

- **Núcleo e fluxos.** O núcleo é igual para todos os serviços: recebe a mensagem, reconhece quem escreve, descobre o que a pessoa procura, guarda o estado e oferece os mecanismos (textos fixos, lembretes e retomadas, pendências da equipe, chamada da coordenadora, crise, Asaas, modelos da Meta, eventos, painel, laboratório). Cada fluxo (terapia, neuro, parceiros) tem as regras dele e uma ficha (`fluxos/<nome>/ficha.md`) com o que o núcleo precisa saber. Um fluxo nunca muda outro. Mecanismo fica no núcleo, com nome neutro; regra de negócio fica no fluxo. Fonte: `nucleo/especificacao.md`, Fluxos acopláveis.
- **Máquina de etapas.** Cada conversa está num fluxo e numa etapa, e só avança com um evento: toque em botão, chamada de ferramenta, pagamento confirmado (ou comprovante em conferência), resposta da equipe, relógio. Substitui a etapa deduzida por expressões no texto (`etapa.py`).
- **Texto fixo e modelo.** Onde o caminho é previsível, sai um texto fixo, com botões. Tudo o que a pessoa digita é lido pelo modelo da etapa: se é a resposta que a pergunta pediu, vale como o toque; se é outra coisa, o modelo responde e o fluxo retoma.
- **Cada chamada ao modelo** leva: prompt de voz + voz do fluxo + prompt da etapa + Fatos (só a seção "Fatos", sem os valores) + resumo do estado + mensagens recentes, e as ferramentas da etapa mais as gerais do núcleo. Fonte: `nucleo/especificacao.md`, Como cada chamada ao modelo é montada.
- **O código garante** o que não pode depender do modelo: preço só por texto fixo (a saída do modelo com valor em reais é barrada), nenhum nome da equipe para o paciente, vocativo errado cortado, nada de JSON ou marcador na mensagem, contatos só nos momentos declarados, horário de envio, fuso de São Paulo, a contagem da frase do trabalho, argumento sem repetição. Fontes: `nucleo/especificacao.md` e `fluxos/terapia/especificacao.md`, O que o código garante.
- **Dinheiro pelo Asaas.** Checkout sem dados do cliente, assinatura, avisos de pagamento, conciliação automática. A Sofia nunca cobra o paciente: mensalidade em aberto é com o terapeuta.
- **A equipe pelo mesmo número.** Toda mensagem que pede uma ação à equipe abre uma pendência no Hamilton, com dono, prazo, próximo nível e o que a fecha.

---

## 3. Regras que uma implementação costuma errar

Cada uma já custou uma correção na revisão do pacote. Os testes de `testes.md` cobrem todas.

1. **Resposta escrita vale como o toque,** em toda etapa com botões, inclusive o aviso de IA e os contatos de acompanhamento. Quem lê é o prompt da etapa, com `como_botao`.
2. **Quem fica com a conversa depois de um chamado.** Os chamados que a Sofia abre falando com a pessoa passam a conversa para a coordenadora: a Sofia para de responder e não manda texto de etapa até ela devolver no painel ou fechar o chamado no Hamilton. Os outros só avisam, e a Sofia segue (inclusive o problema contado no acompanhamento, motivo `problema`). No modo equipe, nenhum passa. A lista está em `contratos.md`, Motivos.
3. **A troca de terapeuta não cancela a assinatura.** O fim do vínculo por qualquer outro motivo cancela: saem as cobranças futuras, e a vencida e não paga continua aberta.
4. **Crise, no essencial:** vale para quem escreve, inclusive alguém da equipe, e para outra pessoa de quem ela fala (quem vai ser atendido, alguém próximo); `acionar_crise` e a lista `SINAIS_CRISE` têm o mesmo efeito: a mensagem fixa com o CVV, o SAMU e o 190, o chamado da coordenadora com o motivo `crise`, a qualquer hora, e a conversa passa para ela. Mais do que isso (terapeuta livre, segundo alerta, plantão) não é do MVP.
5. **As ferramentas gerais do núcleo vão em toda chamada:** `acionar_crise`, `chamar_coordenadora` (com `pedido_humano`, no mínimo) e `registrar_pedido_dados`; nas etapas da venda, também `programar_retomada` e `mudar_caminho` (outro serviço).
6. **Quem só pode começar mais tarde:** mais adiante quer dizer a mais de duas semanas; com a data mais perto, nada muda além de a lista de horários começar nela. Antes de pagar, a data adia a cobrança uma vez só por venda: a Sofia combina o dia de chamá-la, e a escolha seguinte vai direto ao pagamento ou à conferência da vaga. Depois de pagar e antes de escolher o horário, a Sofia chama uma semana antes da data, a lista não mostra data antes dela, e o vencimento muda também na cobrança que o Asaas já gerou; depois da marcação, a data se combina com o terapeuta.
7. **A frase do trabalho** ("ajudo mesmo fora da Allos") chega à mesma pessoa no máximo duas vezes, contando todas as conversas; quem escolhe a versão com ou sem a frase é o código, por um contador por pessoa.
8. **O pitch acontece uma vez por conversa,** com no máximo três argumentos, e nenhum argumento se repete. "Conversa" é a venda aberta de uma pessoa, que recomeça depois de um fechamento dos 60 dias, de uma devolução ou do fim do vínculo.
9. **O valor visto vale 60 dias** para aquela pessoa, mesmo que o painel mude.
10. **Faixas:** a vaga sai das tags (Prioridade; Prioridade e Novato), e só há vaga sem fila na faixa e com caso livre depois das reservas abertas; a resposta vem 5 minutos depois; a reserva vale até as 21h do dia seguinte ou, escolhido o horário, até o prazo dele, com o link; o aviso de vaga aberta só sai quando os casos livres cobrem a fila inteira e vai para todos da fila daquela faixa; enquanto houver fila, quem chega entra nela.
11. **Escolha de quem atende:** restrições fortes; depois a clínica (para quem é da clínica-escola, inclusive nas faixas, primeiro quem não tem a tag Atende na Clínica Allos; a equipe da Clínica Allos só entra quando os outros não completam a lista); depois preferências; depois a disponibilidade (Prioridade antes, Poucos horários por último); depois a impressão da descoberta. A ordem das clínicas é só prioridade: os textos que explicam as clínicas ficam como estão.
12. **Pedido para apagar o que a pessoa contou** para de mandar isso ao modelo na hora; o apagamento em si segue o prazo do pedido.
13. **Pagamento em conferência não trava a venda,** e enquanto ele está em conferência nenhum texto diz que foi recebido. O aviso de pagamento recebido com a janela fechada só sai quando a conversa ainda espera o pagamento.
14. **Fora da janela de 24 horas, só modelo da Meta,** e um modelo não serve para outro texto. Mensagem que a Sofia inicia só sai das 9h às 21h, menos as de crise e o chamado de paciente em risco contado pela equipe. Toda variável vai numa linha só, cortada no tamanho máximo, e nunca vazia; nenhum modelo começa ou termina com variável, e duas nunca ficam lado a lado.
15. **Quando o lembrete não sai:** nem o lembrete de etapa nem as retomadas da decisão saem com a conversa na coordenadora, com retomada combinada marcada, depois de "não vou seguir" ou sem pergunta pendente.
16. **Quem pagou não fica sem dono:** a pendência de quem pagou e não terminou abre 24 horas depois do lembrete ou, com a janela fechada, do aviso de pagamento recebido.
17. **Liberar o horário:** [Não posso atender] e a troca antes da primeira sessão liberam o horário reservado e cancelam a confirmação e as pendências dele. A troca depois da primeira sessão não abre confirmação.
18. **A devolução e o fim do vínculo encerram a venda:** quem volta a escrever recomeça pela apresentação, se fez a descoberta, ou pelo aviso.
19. **Contato de acompanhamento não prende a pessoa:** outro assunto (o pagamento, parar) fecha o contato e vai para o modo paciente, ou, para quem não está em terapia na Allos, segue como quem volta a escrever. Quem ainda não tinha respondido nada ao contato e escreve outra coisa também fecha o contato.
20. **Aviso de paciente novo:** o toque em [Vou chamar] fecha a pendência, e a primeira sessão é a do horário reservado até o terapeuta contar outro dia.
21. **Contato depois da primeira sessão:** sai depois de "Aconteceu" ou do registro da sessão no Hamilton; não sai quando a terapia é para outro adulto (para menor, vai ao responsável).

---

## 4. As fases

Em cada fase, "Antes" lista o que precisa estar revisto pelo Alan (`revisao-do-alan.md`) e conferido pela equipe (`conferir.md`). Uma fase pode começar com itens em aberto só se eles não tocam o que ela constrói; nesse caso, a parte que depende deles fica para depois e vai para `progresso.md`.

### Fase 0 · Levantamento e base

**Objetivo.** Saber exatamente o que existe no código e nos sistemas antes de mudar qualquer coisa, e preparar a base técnica que a LGPD exige.

**Ler.** `LEIA-ME.md`; `nucleo/especificacao.md` inteiro; `fluxos/terapia/ficha.md`; `nucleo/lgpd.md` (seções 1 e 3); `conferir.md`.

**Construir.**
- `mapa-do-codigo.md`: cada módulo, prompt e texto do código de hoje que o pacote cita (a lista de partida está na seção 5 deste guia), onde está, o que faz hoje e o que acontece com ele (fica, muda, sai, vira o quê). Inclua o que o código de hoje tem e o pacote não cita, como pergunta.
- Com a equipe, as respostas dos itens de `conferir.md` marcados para a Fase 0 (API do Hamilton, conta do Asaas, modelo de IA em produção e se ele lê imagem, categorias da Meta).
- Infraestrutura: servidor e banco da Sofia nova em Frankfurt (no Render, a região não muda depois de criado o serviço); projeto da OpenAI com residência de dados na Europa, inclusive para a transcrição dos áudios, com o compartilhamento para treino desligado; chaves fora do código; registros técnicos sem o texto das mensagens.
- Ambiente de laboratório: número de WhatsApp de teste, sandbox do Asaas, cópia de teste do Hamilton (ou o que a equipe indicar), sem nenhum dado real.

**Fica para depois.** Qualquer mudança de comportamento.

**Antes.** Nada a revisar. Conferir: os itens da Fase 0.

**Pronto quando.** `mapa-do-codigo.md` revisado pela equipe; os itens de Fase 0 de `conferir.md` respondidos; a infraestrutura de pé, sem dados reais; os testes T0 de `testes.md`.

### Fase 1 · Núcleo: dados, montagem e garantias

**Objetivo.** A base sobre a qual todo fluxo roda.

**Ler.** `nucleo/especificacao.md` (Como uma mensagem anda; Mecanismos: máquina de etapas, estado, montagem, textos fixos, eventos; O que o código garante); `estado-e-eventos.md`; `contratos.md` (ferramentas gerais); o formato dos textos em `fluxos/terapia/textos-fixos.md` ("Como ler cada texto").

**Construir.**
- Estado da conversa (um registro por conversa, com os campos do núcleo e os que cada fluxo declara) e o resumo curto que vai ao modelo.
- Máquina de etapas, com fluxo e etapa por conversa, avançando só por eventos.
- Eventos do funil, gravados desde o primeiro dia (data, origem, fluxo, etapa e o que o fluxo acrescenta).
- Carregador dos textos fixos, direto dos arquivos do pacote: nome estável, versões, marcadores do painel, botões (até 3, até 20 caracteres) e listas (até 10). Um teste compara todos os nomes do pacote com os carregados.
- Carregador dos Fatos (só a seção "Fatos", com "o valor da mensagem de preço" no lugar de cada marcador de preço) e dos prompts (sem a primeira linha, a do título; com `{{link_detalhes}}` trocado pelo valor do painel).
- Montagem da chamada ao modelo, com as ferramentas da etapa e as gerais do núcleo.
- As garantias de saída: valor em reais escrito pelo modelo é barrado (o modelo refaz a resposta, sem o valor); nenhum nome da equipe para o paciente (o do terapeuta da própria pessoa só por marcador); vocativo com nome errado cortado; JSON, marcadores e lixo de formatação não saem; divisão em bolhas pela linha em branco (fica como hoje).
- Fuso de São Paulo em tudo e a janela de envio das 9h às 21h, com as exceções.

**Fica para depois.** As etapas dos fluxos.

**Antes.** Revisão: os itens da Fase 1. Conferir: os da Fase 1.

**Pronto quando.** Testes T1.

### Fase 2 · Mecanismos do núcleo

**Objetivo.** Tudo o que qualquer fluxo usa: reconhecer, identificar, lembrar, chamar a coordenadora, crise, arquivos.

**Ler.** `nucleo/especificacao.md` (Reconhecimento; Identificação e roteamento; Mecanismos; Coordenadora e encarregado); `nucleo/textos-fixos.md`; `nucleo/prompts/voz.md`; `nucleo/prompts/identificacao.md`; `contratos.md`; `relogios.md`.

**Construir.**
- Chegada: junção de mensagens (cerca de 5 segundos), portões (terapeuta, conversa com a equipe, áudio e anexo, crise, trava contra robô).
- Reconhecimento pelo Hamilton (uma ficha: retoma pelo nome de quem tem o número; mais de uma: a pergunta sobre o atendimento) e a decisão do modo (venda, paciente, equipe).
- Identificação e roteamento, com os desvios (neuro, parceiro, quem não procura atendimento, criança com menos de 11, menor que procura para si).
- Agendador: lembrete de cada etapa (23 h; entre 22h e 6h, às 18h), retomada combinada (com o modelo `retomada_combinada`), lembrete geral das primeiras etapas, com as regras de quando o lembrete não sai (conversa na coordenadora, retomada marcada, "não vou seguir", sem pergunta pendente).
- Pendências da equipe no Hamilton: abrir, fechar sozinha quando a resposta resolve, fechar quando alguém marca ou conta à Sofia, subir de nível no prazo.
- Chamada da coordenadora (`chamar_coordenadora` e os chamados do sistema), com a frase de cada motivo e a regra de quem fica com a conversa; `conversa.na_coordenadora` uma vez; nenhum texto de etapa enquanto a conversa está com ela; a coordenadora devolve a conversa no painel, ou fecha o chamado no Hamilton, e a Sofia volta com `conversa.sofia_de_volta`.
- Crise no essencial (`acionar_crise` e a lista `SINAIS_CRISE`; `crise.pessoa`; o chamado com o motivo `crise`, a qualquer hora, com o trecho numa linha só; a conversa passa para a coordenadora).
- Anexo e comprovante: conferência no Asaas, reconferência em 15 minutos, pendência de pagamento que não aparece; áudio sem transcrição; mensagem sem texto; falha do modelo.
- Pedidos sobre os próprios dados (`registrar_pedido_dados`), com a parada imediata do uso do que a pessoa pediu para apagar.

**Fica para depois.** As etapas da terapia.

**Antes.** Revisão: os itens da Fase 2 (voz, crise, chamado, textos de hoje reescritos, reconhecimento, quem fica com a conversa). Conferir: os da Fase 2.

**Pronto quando.** Testes T2.

### Fase 3 · Integrações

**Objetivo.** Hamilton, Asaas e Meta funcionando com o que os fluxos precisam.

**Ler.** `nucleo/especificacao.md` (Hamilton; WhatsApp e Meta; Asaas); `fluxos/terapia/especificacao.md` (Hamilton; Modelos da Meta; Pagamento; Mensalidades); `fluxos/terapia/acompanhamento.md` (Hamilton); `modelos-meta.md`.

**Construir.**
- **Hamilton:** leitura de agenda (horários livres para paciente novo), perfil, tags, primeira sessão, vínculo, contatos da equipe e supervisores; escrita do cadastro depois do pagamento (sem nada da descoberta), da marcação, da troca (encerra o vínculo com motivo "troca" e marca com o novo terapeuta, sem mexer na assinatura), da situação do pagamento de cada mês e das pendências. As tags com o sinal de troca manual e as explicações ao passar o mouse (`fluxos/terapia/hamilton-tags.md`).
- **Asaas:** checkout criado sem dados do cliente, no valor que o fluxo definiu; cliente e assinatura ligados à ficha pelo aviso de pagamento; avisos de pago, vencido e cartão recusado; mudança da data da próxima cobrança (quem pagou e começa mais tarde); troca da forma de pagar; cancelamento da assinatura e do Pix Automático no fim do vínculo, menos na troca; a cobrança seguinte que o Asaas já gerou, movida junto com a data; aviso de estorno; registro de pagamento feito por fora (pela coordenadora); estorno da devolução (pela coordenadora).
- **Meta:** envio por modelo fora da janela de 24 horas e direto dentro dela; mensagem de lista (até 10 opções); botões; as variáveis numa linha só, cortadas no tamanho máximo, nunca vazias.

**Antes.** Revisão: os itens da Fase 3. Conferir: Hamilton, Asaas e Meta (todos os itens dessas seções).

**Pronto quando.** Testes T3, no sandbox do Asaas e na cópia de teste do Hamilton.

### Fase 4 · Terapia: a venda

**Objetivo.** As etapas 2 a 11 da terapia, até a primeira sessão.

**Ler.** `fluxos/terapia/ficha.md`; `fluxos/terapia/especificacao.md` (O que já está decidido; A venda, etapa por etapa; Fora da sequência; O que o código garante; Estado); `fluxos/terapia/textos-fixos.md` (seções 1 a 12); `fluxos/terapia/argumentos.md`; os prompts `voz-da-terapia.md`, `aviso.md`, `descoberta.md`, `abordagens.md`, `objecoes.md`, `faixas.md`, `pagamento-dados-horario.md`; `fluxos/terapia/acompanhamento.md` (Descoberta).

**Construir.**
- Aviso de IA e escolha, com o registro do toque em [Pode perguntar] (número, data e hora, botão, versão do texto), e o prompt do aviso para quem escreve.
- Descoberta (notas, formulação, ponte, registro), com o bloco das abordagens.
- Apresentação, decisão, as duas retomadas da decisão e a retomada combinada com `decisao.vamos_retomar`.
- Objeções: banco de argumentos como dado, com os filtros (já usados, só os que valem para a pessoa, os do caminho do valor), a ordem de preferência, o "E" do começo, as versões por para quem é a terapia, a sequência fixa do valor, o fechamento na versão que o código escolhe, a contagem da frase do trabalho, o pitch uma vez por conversa e as indicações fora da Allos (`indicar_fora`, com a planilha).
- Opções fora da Allos e faixas: pergunta das faixas, verificação em 5 minutos pelas tags, reserva (vencida, a conferência da vaga antes de qualquer link), fila, vaga aberta, até R$ 100 com o filtro de idade, lembrete do caminho do valor, o valor da faixa por texto pronto, o interruptor da frase da fila.
- Pagamento: mensagem, forma de pagar, links, lembrete, pagamento recebido com a janela fechada, comprovante em conferência, quem só pode começar mais tarde (antes de pagar).
- Dados que faltam: pedido, resumo, quem o terapeuta chama, WhatsApp do paciente, lembrete.
- Horário: pergunta de disponibilidade, lista de até 3 horários pela ordem da escolha (sem data antes da data de começo; busca vazia sem lista, contada como rodada), até 3 rodadas, reserva e marcação (com a liberação do horário em [Não posso atender] e na troca), mensagens ao terapeuta e à coordenadora, até a primeira sessão (o prompt de pagamento, dados e horário).
- Quem volta a escrever (depois do fechamento dos 60 dias, da devolução ou do fim do vínculo), a mensagem de preço a qualquer momento e o valor visto por 60 dias.
- Menor que procura para si: a venda não segue; nos dados, a coordenadora é chamada.

**Antes.** Revisão: os itens da Fase 4 (voz da terapia, aviso, faixas, pagamento, dados e horário, abordagens e os textos e decisões deles). Conferir: os da Fase 4 (lista final dos dados do Hamilton; Pix Automático no checkout; planilha de fora conferida por telefone; links).

**Pronto quando.** Testes T4 e os cenários de aceitação da venda.

### Fase 5 · Terapia: depois da venda

**Objetivo.** Confirmação da primeira sessão, contatos de acompanhamento, modo paciente, modo equipe, mensalidades.

**Ler.** `fluxos/terapia/especificacao.md` (Paciente em atendimento; Equipe; Mensalidades; Pagamento; Rotina da equipe); `fluxos/terapia/acompanhamento.md`; `fluxos/terapia/textos-fixos.md` (seções 12 a 17); os prompts `acompanhamento.md`, `paciente.md`, `equipe.md`.

**Construir.**
- Confirmação da primeira sessão (terapeuta, supervisor, coordenadora, um de cada vez; remarcada recomeça 2 horas depois do novo horário; não resolvida chama a coordenadora uma vez, pelo sistema).
- Contato depois da primeira sessão e contato dos 60 dias (grupos A, B e C, perguntas, notas, "melhorou", fechamentos, pedidos de avaliação e de indicação, recusa e adiamento), com a passagem de outro assunto ao modo paciente.
- Modo paciente: troca de terapeuta (com a escolha do horário lida pelo prompt do horário), segunda via, troca da forma de pagar, conferência de pagamento, valor e vencimento, devolução, o que vai para o terapeuta e para a coordenadora.
- Modo equipe: respostas às pendências (botão ou escrito), data da primeira sessão, pedido de férias como hoje, outros assuntos para a coordenadora, paciente em risco contado pela equipe (motivo `risco`, a qualquer hora).
- Mensalidades: vencimento, Pix do mês, mensalidade em aberto (V + 7) para os três, [Tô ciente] e [Já foi pago], fechamento quando o pagamento cai; nenhum aviso de atraso ao paciente.
- Devolução: o protocolo da coordenadora (estorno, cancelamento, comprovante com convite para a ligação, registro com categoria, aviso ao terapeuta, fim do vínculo).

**Antes.** Revisão: os itens da Fase 5 (modo paciente, modo equipe, acompanhamento, respostas à equipe e ao paciente, sessão não resolvida, troca depois da primeira sessão). Conferir: os da Fase 5.

**Pronto quando.** Testes T5 e os cenários de aceitação do depois da venda.

### Fase 6 · Neuro e parceiros

**Objetivo.** Os outros dois fluxos, sem mudar nada na terapia.

**Ler.** `fluxos/neuro/`; `fluxos/parceiros/`.

**Construir.** O fluxo da neuro com o prompt e o texto do valor que a equipe escreve, com os princípios do prompt de voz; o fluxo de parceiros depois da revisão da equipe (`o-que-falta.md`, A equipe levanta). Tudo o que muda para parceiros fica no fluxo de parceiros, e não como caso especial dentro da terapia.

**Antes.** O prompt e o texto da neuro escritos pela equipe; a revisão do fluxo de parceiros; as fichas dos parceiros ativos.

**Pronto quando.** Testes T6, com as personas da neuro e dos parceiros, e os testes T4 e T5 da terapia passando sem mudança.

### Fase 7 · Painel

**Objetivo.** O que a equipe configura e vê.

**Ler.** `nucleo/especificacao.md` (Painel); `fluxos/terapia/especificacao.md` (Painel); `fluxos/terapia/ficha.md` (Painel).

**Construir.** A configuração do núcleo e da terapia (horário de envio, prazos, links, destinos de quem não procura atendimento, preços e faixas com o valor por sessão, ordem do banco de argumentos, interruptores da frase do Google, da frase dos vídeos e da frase da fila, marcadores dos valores); as telas do funil por etapa e das pendências abertas; o card do estado da conversa; o registro de todo acesso às conversas. Sai o interruptor "revisar respostas" e o piso de desconto.

**Pronto quando.** Testes T7.

### Fase 8 · Laboratório completo

**Objetivo.** Provar, antes de ir ao ar, que a Sofia faz o que o pacote diz.

**Ler.** `nucleo/especificacao.md` (Laboratório); `fluxos/terapia/especificacao.md` (Laboratório); `testes.md`.

**Construir.** As personas, a grade com piso de qualidade (que também pega o excesso de ressalva), os testes automáticos de todas as transições e garantias, e a conferência de que nada do roteiro de hoje vaza ("Menos de 5%", "menos de R$ 50", "100% online", "primeira sessão gratuita", "nada é cobrado antes"). Vale testar um modelo mais forte nas etapas de conversa (descoberta e objeções). O laboratório não usa conversas reais.

**Pronto quando.** Todos os testes e cenários de `testes.md` passando, com o resultado revisado pela equipe e pelo Alan.

### Fase 9 · A troca

**Objetivo.** Ir ao ar inteira, de uma vez.

**Ler.** `troca.md`; `o-que-falta.md` (Fora do sistema).

**Construir.** A lista de `troca.md` conferida item por item; a transição dos pacientes antigos, do jeito que a equipe decidir (`troca.md`, Transição); a página de detalhes publicada no site; os modelos aprovados pela Meta.

**Pronto quando.** A equipe e o Alan dão o ok, com `troca.md` inteira marcada.

### Fase 10 · Análise semanal

**Objetivo.** O que substitui o revisor de hoje. Pode entrar depois da troca, porque lê o histórico gravado desde o primeiro dia.

**Ler.** `fluxos/terapia/especificacao.md` (Análise semanal).

**Construir.** A organização dos dados da venda e dos clínicos, a leitura da semana com amostras, as respostas a quem consulta e os alertas sobre clínicos, com os limiares propostos (a aprovar quando a análise entrar).

**Pronto quando.** Testes T10.

---

## 5. Mapa de partida do código de hoje

O que o pacote cita do código de hoje. Na Fase 0, o Claude Code confere cada item no repositório e completa em `mapa-do-codigo.md`.

| No código de hoje | O que acontece | Onde está a regra |
|---|---|---|
| `webhook.py` (chegada, portões, textos de áudio e anexo, `ANEXO_RECEBIDO`) | Muda: portões ficam; anexo com cobrança aberta vai para a conferência no Asaas; textos reescritos | núcleo, Anexo e comprovante; textos de hoje reescritos |
| `etapa.py` (etapa deduzida por expressões) | Sai: vira a máquina de etapas | núcleo, Máquina de etapas |
| `escalation.py` (`escalar_para_thaina`, motivos) | Muda: vira `chamar_coordenadora`, com menos motivos | núcleo, Passagem para a coordenadora |
| `encaminhamento.py` (proposta de duas opções, aceite do terapeuta, reserva de horário) | Muda: fica a reserva e o tratamento de horário ocupado; saem a proposta e o aceite | terapia, Hamilton, Marcação |
| `seguimento.py` (lembrete com [Sim, quero] [Agora não]) | Muda: um lembrete por etapa | núcleo, Lembrete a quem parou de responder |
| `lembretes_terapeutas.py` | Fica e é reaproveitado para as pendências da equipe | núcleo, Pendências |
| `prompt/roteiro.txt`, `revisao.txt`, `sofia-base-conhecimento.md` | Saem; nada deles é fonte | núcleo, Prompts e textos do núcleo |
| Revisor ("revisar respostas") | Sai; a análise semanal lê amostras depois | núcleo, Revisor |
| Leituras em segundo plano (anotação, cadastro abandonado, critérios do encaminhamento) | Saem; o registro passa a ser feito na hora, pelas ferramentas | núcleo, Leituras em segundo plano |
| Modos pesquisa e cobrança; `pesquisa-*.md`; `pesquisa-conducao.txt`; `pesquisa-extracao.txt` | Saem; `cobranca.md` fica enquanto a equipe precisar dela para os pacientes antigos (`troca.md`, Transição) | terapia, Sai do código de hoje; `troca.md` |
| Modo terapeuta | Muda: vira o modo equipe | terapia, Equipe |
| `SINAIS_CRISE` e a resposta imediata | A lista fica e tem o mesmo efeito de `acionar_crise`; a resposta imediata de hoje sai, trocada por `crise.pessoa`; a escalada com motivo `crise` vira a ferramenta `acionar_crise` | núcleo, Crise |
| `oferecer_desconto`, piso de desconto, `registrar_forma_pagamento`, `{{PARCELAS_MAX}}` | Saem | terapia, Pagamento; Painel |
| `{{PRECO_CLINICA_ALLOS}}`, `{{PRECO_TERAPIA}}`, `{{PRECO_TERAPIA_SESSAO}}` | Mudam: viram os marcadores de valor do painel | terapia, Painel |
| `TEXTO_MENSALIDADE_DEPOIS` | Sai | terapia, Prompts e textos |
| Modelos da Meta: lembretes de agenda, `inicio_contato_allos`, `convite_pesquisa_allos` | Ficam os dois primeiros (com a resposta aos botões reescrita); sai o terceiro | núcleo, WhatsApp e Meta |
| Memória de 20 mensagens, `dados_coletados` fora do prompt | Muda: estado da conversa | núcleo, Estado da conversa |
| Fuso pelo relógio do servidor | Muda: São Paulo em tudo | núcleo, Fuso |
| `docs/DECISOES.md`; `prompt-fora-de-uso/catalogo/` | O primeiro recebe `registro/decisoes.md`; o segundo vai para o histórico | núcleo, Mecanismos |
| Junção de mensagens, trava contra robô, transcrição de áudio, checagem da OpenAI de 30 em 30 minutos, conversa assumida no painel, retomada combinada, pedido de férias | Ficam | núcleo, Mecanismos (Fica) |
