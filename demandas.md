# Demandas — Sofia nova

## Objetivo atual

Construir a Sofia nova do zero, seguindo `PLANO.md`, até o Alan conseguir conversar com ela
pelo número da Sofia de hoje, depois da troca no fim de semana (19–20/12). Prazo da
construção: sexta, 18/12, à noite.

## Lugares para indicar e dúvida para a coordenadora (28/12, Thainá)

Decisões 45 e 46; proposta em `docs/lugares-e-duvida/proposta.md`. Construído em 28/12 e aprovado pelo revisor,
com as telas conferidas em 1440 e 390 com uma IA falsa. As decisões 47 (preço, vaga e fila) e 48 (a dúvida até o
fim) completam. A conferir com a IA de verdade, no simulador: se ela usa `mandar_duvida` em vez de passar a conversa, se acerta a cidade mais próxima e se retoma bem
depois da resposta.
- **A equipe:** ligar para as faculdades de `regras/fluxos/terapia/clinicas-escola.md`, começando pela seção "Ligar
  antes de usar" (38; Macapá só tem contatos ali), e perguntar à ABPBE se a inscrição está aberta: em 28/12, a
  página "Participe" não mostrava o formulário.
- **Prompts editados no painel** valem por cima do arquivo: se a equipe já editou `voz`, `identificacao`, `faixas`,
  `objecoes` ou outro dos que mudaram, a mudança não chega até ser refeita lá.
- **Comportamento a saber:** devolver a conversa à Sofia, ou resolver a dúvida sem responder, fecha a dúvida, e quem
  estava à espera só recebe o lembrete geral.
- A rodada de testes que levou a isto está em `docs/simulacoes/rodada-2026-12-28.md`.

## Demandas de 23/12: testar os fluxos no simulador

**Próximo passo:** a equipe testar cada fluxo no simulador e rever as decisões 41 a 43.

Pedido da equipe em 23/12, para resolver no mesmo dia. Uma de cada vez, na ordem da tabela. "Hoje" é o
que o código faz, conferido em 23/12.

| # | Demanda | Situação |
|---|---|---|
| S1 | O simulador abre na lista de todas as conversas | feita em 23/12 |
| S2 | Botão "Pagamento realizado" | feita em 23/12 |
| S3 | Botão "Primeira sessão realizada" | feita em 23/12 |
| S4 | Botão "Pular para os 60 dias" | feita em 23/12 |
| S5 | Troca de terapeuta | feita em 23/12 |
| S6 | Devolução (estorno) | feita em 23/12 |
| S7 | Neuro | feita em 23/12 |

**S1. Lista de conversas.** Hoje, abrir o Simulador sorteia um número novo, e a conversa anterior só volta
para quem lembra o número. *Pronto quando:* o Simulador abre na lista de todas as conversas simuladas, da
mais recente para a mais antiga, com busca; tocar numa abre e continua de onde parou; "Nova conversa"
começa outra; de dentro da conversa dá para voltar à lista. *Feito:* também a busca por telefone como a
tela o mostra (vale em Conversas), e a conversa do simulador cabe na janela sem rolar a página. Saiu o campo
"Telefone fictício", que a lista substitui. O revisor conferiu o código e as telas em 1440, 1359x600, 1000 e
390 e deu ok.

**S2 a S4. Os atalhos.** Na conversa do simulador, "Adiantar o atendimento" tem três botões (no celular, dentro
de "Opções e estado"). O que ainda não dá para usar aparece apagado, com o que falta. Cada um roda o mesmo
código de quando o fato acontece (`app/fluxos/terapia/atalhos.py`):
- **Pagamento realizado**, depois do link: a Sofia segue para os dados. No Hamilton e no Asaas a cobrança
  continua em aberto.
- **Primeira sessão realizada**, com o horário marcado: registra a sessão no Hamilton, como o [Aconteceu] do
  terapeuta, e a Sofia manda `pos_sessao.paciente`. Se a terapia é de outro adulto, só registra (regra do Alan).
- **Pular para os 60 dias**, depois da sessão: só para quem tocou em [Pode perguntar] no começo e faz a terapia
  para si. A indicação só sai para quem melhorou nas notas e já recebeu o pedido de avaliação no Google.

**S5. Troca de terapeuta.** Em conversa de teste, a Sofia oferece de novo a terapeuta de teste e marca só na
conversa; no Hamilton fica o horário antigo. Em conversa real, nada muda. Conversa que tentou trocar antes de 23/12
precisa ser recomeçada.

**S6. Devolução.** A Sofia manda `paciente.devolucao` ("Vou chamar a coordenadora da clínica, que faz a devolução e
te manda o comprovante por aqui mesmo."), abre a pendência com o protocolo e passa a conversa à coordenadora;
o estorno é feito à mão. No simulador, o aviso chega à conversa da "Coordenadora de teste". A Thainá já está no setor
"Coordenação" do Hamilton, com WhatsApp (conferido em 23/12).

**S7. Neuro.** A Sofia tira dúvidas, pede nome e idade e chama a coordenadora da neuro, sem cobrança; no simulador, o
aviso chega à "Coordenadora da neuro de teste". Quem chega de verdade continua indo para a coordenadora até a
equipe ligar `neuro_no_ar` em Configuração. **Antes de ligar:** a equipe rever o prompt
(`regras/fluxos/neuro/prompts/neuro.md`). A coordenadora da neuro é a Amanda Soares Alves, a mesma terapeuta de
teste (88), e tem login no painel. A neuro não cria paciente no Hamilton: quem gera a cobrança lá é ela.

**Corrigido junto:** depois da troca, a pessoa em terapia ficava com o prompt do horário; `resolver_pendencia` da
equipe dava erro; o pagamento confirmado durante o "quem chama" perdia a pergunta; a trava contra robô calava a
Sofia no simulador; aviso de conversa simulada podia ir a um WhatsApp de verdade se a terapeuta de teste mudasse.

**Corrigido na segunda leva de 23/12:**
- As sete falhas de 22/12 (`docs/mudancas-da-venda/demandas.md`, seção 7).
- A equipe é reconhecida com e sem o nono dígito, e o aviso e a resposta ficam na mesma conversa.
- Depois do chamado da neuro, sai `conversa.na_coordenadora_neuro` (a revisar).
- O aviso de paciente novo não se repete mais depois de uma troca em teste.
- Uma conversa apagada com mensalidade em aberto derrubava a tarefa diária de cobrança de todos.
- Tocar num horário de uma lista anterior: se ainda serve e está livre, é reservado; se não, a Sofia diz que não
  reservou e pede outro. Antes, chegava à IA sem explicação.
- Neuro: quem adiou ou recusou e voltou a perguntar gera um chamado próprio (`neuro_voltou`, frase a revisar), e não
  mais o de quem aceitou o encontro.
- Neuro: se a IA só repetir a apresentação ao abrir o fluxo, ela responde de novo, em vez de cair em `falha.ia`.

**Testado com a IA de verdade em 23/12, com dados inventados e o Hamilton imitado (decisão 43):**
- Sem raciocínio, o `gpt-6-luna` acionou a crise à toa em 11 de 20 perguntas comuns; com raciocínio médio, em
  nenhuma de 20. O risco de verdade acionou sempre, nos dois jeitos. O `gpt-5.4` também não errou.
- Nos 60 dias, quem escrevia a nota ("8") em vez de tocar caía em `falha.ia`, em 6 de 6: a IA não era avisada do que
  mandar em seguida. Escrever em vez de tocar em [Pode perguntar] também podia dar nisso.
- Uma menor foi marcada sem o responsável e cadastrada só com o primeiro nome.
- Neuro para um filho: o nome da criança ficava como o de quem escreve.
- "Combinado, te chamo na segunda" saía duas vezes.
- Depois que a coordenadora devolvia uma conversa de crise, a IA relia a mensagem antiga e acionava a crise de novo
  (16 de 22). Uma nota no ponto da devolução resolveu: 0 de 36, e o risco novo aciona sempre (16 de 16).
- Uma vez em 41, "online funciona mesmo?" valeu como a escolha da Clínica Allos, e a Sofia pediu os R$ 500. Agora,
  na mensagem em que registrou uma dúvida, a IA precisa confirmar a escolha.
- Na troca de terapeuta, uma vez em 12, a IA recomeçava a troca depois da lista.
- A lista de quinta saía e, logo abaixo, "não achei horário na quinta".
- "Segunda de manhã, só com homem" podia deixar valendo a lista com uma terapeuta mulher.
- Com o raciocínio, a primeira mensagem com risco de vida e um pedido de terapia ("quero terapia pra minha filha, ela
  está no telhado dizendo que vai pular") seguia para a venda em 8 de 18. Com a crise antes de tudo no prompt e
  disponível também na fala antes da troca de fluxo: 18 de 18. Medido em 12 etapas: 95 de 96 no risco (a outra foi
  falha da OpenAI; repetida 120 vezes, 120) e nenhum alarme falso em 96 mensagens comuns.
- Uma chamada em cerca de 400 foi recusada por engano pelo filtro da OpenAI (`invalid_prompt` no registro): a
  conversa vai para a coordenadora.

**Conferido no Hamilton em 23/12 (só leitura):** login e leituras funcionam, e o Asaas está no sandbox. As fichas
791 e 800 estão com a Amanda (88); as 806 a 810, dos testes de 22/12, com o terapeuta 70, provavelmente porque o "Terapeuta de
teste" do painel tinha sido trocado. A equipe salvou o 88 em 23/12, às 12h27; falta ver a próxima ficha sair com
a 88. A 88 atende a Clínica Allos desde 24/12 (conferido no Hamilton). As fichas de teste continuam no Hamilton, para limpar depois.

**Testes pelo WhatsApp (modo lista), levantado em 24/12:** o número ainda aponta para a Sofia antiga
(`sofia-whatsapp.onrender.com`). Para começar: números de teste no painel; no Render, `ENVIRONMENT=production` e
`SOFIA_ANTIGA_WEBHOOK_URL=https://sofia-whatsapp.onrender.com/webhook/whatsapp`; por último, o webhook na Meta.
- O repasse foi conferido no computador local, com a Meta e a Sofia antiga de mentira: quem está fora da lista vai
  inteiro para a antiga, e o toque no botão de um aviso da nova volta para a nova. Se a antiga falhar na hora do
  repasse, a mensagem se perde: ninguém tenta de novo.
- Os modelos `vaga_fila_atualizacao`, `sessenta_dias_acompanhamento` e `paciente_menor_de_idade` foram aprovados pela
  Meta; falta a equipe pô-los em "Modelos da Meta aprovados".
- Número que está no Hamilton como terapeuta, supervisor ou coordenação entra no modo equipe: não serve para testar
  como paciente. Cada número faz uma venda completa: "Recomeçar conversa" só existe no simulador.

**Resultados do acompanhamento, 24/12 (decisão 44):** as notas e respostas passam a ficar em `terapia_resultados`,
uma linha por conversa, sem nome (`docs/resultados.md`, com as consultas prontas). As notas dadas antes disso, todas
de teste, não foram copiadas. Sem tela: o Victor não quis agora.
- **Falta construir antes de abrir a pacientes reais** (`regras/nucleo/lgpd.md`, Q20): a exclusão automática das
  conversas depois de 6 meses e a das notas e da formulação no fim do contato dos 60 dias. Ao apagar a conversa, a
  linha de resultados já fica, sem o elo com ela.
- **Falha antiga e rara, achada pelo revisor:** se a IA mandar a nota como texto (`"8"`), a comparação dos 60 dias quebra e
  a conversa vai para a coordenadora. Basta converter a nota para número ao recebê-la da ferramenta.
- **Para o encarregado confirmar:** a linha guarda o dia da primeira sessão e o id do terapeuta, e com os dois dá para
  achar a pessoa no Hamilton. Se não puder ficar assim depois de a conversa ser apagada, guardar só o mês.

**A equipe preenche antes da troca:** "Sinais de crise", em Configuração. É a única proteção que não depende da IA:
se a OpenAI cair bem na hora, sem a lista a pessoa recebe a mensagem de falha, sem o CVV.
Sugestão pronta em 24/12, para a equipe revisar e colar: 63 expressões e seis a decidir
(https://claude.ai/artifact/93dPsVqgVZzy4ZKPgNsx5N). No teste com frases inventadas, pegou 35 de 43 de risco e acionou
à toa em 5 de 47 comuns: a comparação é letra por letra e não entende "não" ("não vou me matar" aciona).

**Decidir com a equipe antes da troca:** a Sofia diz a quem pergunta que a conversa é processada na União Europeia
(prompt de voz, "Dados pessoais"; `regras/nucleo/lgpd.md`, Q11), mas a chave em uso é de um projeto sem residência
na Europa: `eu.api.openai.com` a recusa com 401 (conferido em 23/12). Ou a OpenAI libera um projeto europeu (cerca
de 10% mais caro; aí o endereço muda no adaptador), ou o texto e a página de privacidade mudam.

**Visto e não corrigido:**
- Quem é da equipe e escreve um risco de vida: a conversa não passa para a coordenadora, então não há devolução, e a
  crise pode ser acionada de novo nas mensagens seguintes. Erra para o lado seguro.
- Quem já pagou e toca num botão antigo da venda ([Quero ver as opções], [O valor]) volta para a etapa da escolha.
  Ainda consegue marcar, tocando no horário.
- Tocar num horário sem ter pago não reserva nada, e a IA não é avisada disso.
- Quem espera o presencial e toca num horário online, mesmo de lista antiga, fica com o online, e o pedido da sede
  fecha. Decidir com a equipe se a Sofia deve perguntar antes.
- Se a equipe já editou no painel os prompts de identificação, objeções ou `sistema/o_que_procura`, vale o do
  painel, e a parte do prompt destas correções precisa ser repetida lá.

## Em andamento

**Próximo passo:** os 4 construtores (Opus 5.5, esforço médio, pedido do Victor) e um agente
que escreve por extenso as versões de texto descritas em prosa estão trabalhando, com os briefings
em `docs/construcao/` (relançados em 16/12 à tarde; se a sessão cair, relance cada um apontando
para `docs/construcao/comum.md` + o briefing dele). Quando cada um entregar: juntar, passar ao revisor
(Opus, esforço alto), commitar na `main` depois do ok dele. Quando o app subir: criar o serviço
web no Render em Frankfurt (Starter, decisão 19) ligado ao banco `sofianewversion`.

- Banco no Render criado em 16/12: `sofianewversion` (Frankfurt, basic_256mb, Postgres 17,
  só conexão interna; id `dpg-dch9ea7lot8c73act94g-a`).
- 16/12: adaptadores (WhatsApp, OpenAI, Hamilton) aprovados pelo revisor e commitados.
  Versões de texto escritas por extenso (`docs/construcao/versoes.md`) em revisão.
- Precisa da equipe antes da troca: ninguém no setor "Coordenação" do Hamilton (os chamados
  por `alerta_thaina` não têm destinatário); nenhum terapeuta com a tag Novato.
- Registros de teste criados no Hamilton de produção (para limpar depois): os ids vêm nos
  relatórios dos construtores e entram aqui.
  - Pendências 1 e 2 (`chamado_coordenadora`, já fechadas) e 3 (`paciente_novo:787:88`, fechada).
  - Paciente 787 ("Teste Sofia Nova Um"), com marcação na terapeuta 88 (seg 18h, 1ª sessão 21/12).
  - Mensalidade 2 (Pix mês a mês, R$ 250; paga no sandbox).
  - Pendências 6, 7, 10 e 11 (chamados de teste, fechadas).
  - Paciente 788 ("Teste Sofia Nova Três"), marcação com a 88 desfeita; mensalidades 4 e 5
    (pagas no sandbox); pendência 12 fechada. O 787 também teve a marcação desfeita
    (`liberar_pendencia`): os dois estão PAUSADOS, sem terapeuta.
- 16/12: token do webhook do sandbox igualado ao do Hamilton (Render reiniciado, com o ok do
  Victor). O webhook do Asaas de produção, quando for criado, usa o `ASAAS_WEBHOOK_TOKEN` do Render.
- 16/12 à noite: adaptadores, núcleo (2 rodadas), painel e fluxos aprovados e na `main`.
  Terceira rodada dos fluxos e do núcleo com o revisor.
- 16/12 à noite: garantia do copy (decisão 33), construída com o Fable: resposta do modelo em JSON
  estrito, identificação só classificada (o código manda abertura/opções), argumentos pela lista
  com o texto exato. Gabarito da Carla (`docs/construcao/gabarito-carla.md`) 5/5 e bateria 84/84.
  Pendência 19 (teste aberto sem querer) fechada. Modelo: gpt-5.4 sem raciocínio (decisão do
  Victor, 16/12; o terra empatou na bateria, 84/84, e o "high" exige migrar para /v1/responses).
  23/12: trocado para `gpt-6-luna` com `OPENAI_REASONING_EFFORT=none` (pedido do Victor), no Render
  e no `.env` local. Na mesma tarde, passou a `medium`, pela Responses API (decisão 43). Para voltar:
  `OPENAI_MODEL=gpt-5.4` e `OPENAI_REASONING_EFFORT=none`.
  16/12 18h37: a conta da OpenAI ficou sem créditos (429), e o Victor precisa recarregar.
  O deploy automático do Render não está disparando: subir com deploy manual.
- Repositório no GitHub público (pedido do Victor, 16/12; histórico conferido sem segredos).
- Serviço web no Render criado: `sofianewversion` (`srv-dchaq56c6qcc73c3otfg`, Frankfurt,
  Starter, https://sofianewversion.onrender.com), auto-deploy da `main`, com
  `ENVIRONMENT=development` até a troca (não manda nada à Meta). `DATABASE_URL` posta pelo
  Victor; no ar desde 16/12 17h22 (migrações 0001–0003, 257 textos, login no Hamilton). Na troca:
  `ENVIRONMENT=production` e o webhook da Meta para `/webhook/whatsapp`.
- 16/12 à noite: núcleo e painel entregues e em revisão; fluxos na segunda rodada (D-010 a D-013
  respondidas, Fase 5); argumentos `_sem_e` sendo escritos; investigação do webhook sandbox →
  Hamilton em curso.

- 16/12 à noite, redesenho do painel (worktree `sofia-painel-redesign-233cf6`, pedido do Victor; nesta demanda vale aprovação de protótipo, por cima da decisão 28): 5 protótipos estáticos em `docs/prototipos/visual-1` a `visual-5` (conversas, conversa e textos), conferidos em 1440 e 390 com console limpo. O Victor escolheu o **Visual 3, Ficha** (IBM Plex Sans + Plex Mono). Aplicado em `app/painel/static/painel.css` e em todos os templates (sem mexer em rotas, JS nem textos da Sofia); o revisor conferiu o código e todas as telas em 1440 e 390 e deu ok; na `main` em 16/12. Para os prints, o painel sobe sobre o esquema `visual` do banco local (só dados fictícios, sem Hamilton nem OpenAI); pode ser apagado depois.
- 17/12, tela da conversa (worktree `coordenadora-sofia-stage-control-9e0880`, pedido do Victor; decisão 35): a coordenadora põe a Sofia em qualquer etapa da venda pelo "Trocar" da célula Etapa (`nucleo.colocar_na_etapa`; a Sofia retoma pela abertura da etapa; quem já pagou não volta à identificação nem à venda), balões explicando Modo, Fluxo e Etapa, aviso depois da troca e caixa da conversa maior (lista e campo de escrever cabem juntos na janela). O revisor conferiu o código e a tela em 1440×900 e 390×844 e deu ok; na `main` em 17/12. Ficou para o Victor decidir: (1) nas etapas de dados e horário o modelo ainda pode tocar o botão de clínica por quem já pagou (risco de nova cobrança, já existia); (2) quem sai da terapia para a neuro ou a identificação continua com o contato dos 60 dias agendado (já existia, pelo `mudar_caminho`); (3) quando o pagamento é percebido mais de 23 h depois da última mensagem, `dados.lembrete` não sai (a pendência da coordenadora fica para 24 h depois); (4) a conferência do pagamento para quando a conversa sai do fluxo de terapia com link aberto.
- 17/12, painel no celular (mesmo worktree, pedido do Victor): em telas até 860px a conversa e o simulador viraram app de mensagens (a página não rola, só a lista; cabeçalho de uma linha; resumo "Modo · Fluxo · Etapa" que abre a folha de Detalhes com a tira, o "Trocar", o estado e as pendências; campo de escrever preso embaixo, acompanhando o teclado pelo `visualViewport`; no toque, Enter quebra linha). Nas outras telas: campos com 16px, filtros de Conversas numa fileira que rola de lado, barra do topo só com ícones, alvos de 44px. Desktop igual ao de antes. O revisor conferiu em 390×844, 360×740, 1440×900 e 1100×800 e deu ok; na `main` em 17/12. Falta conferir num celular de verdade (teclado, Safari do iPhone). No celular, o estado dentro da folha "Número e estado" do simulador é o do carregamento da página (não se atualiza sozinho).
- 17/12, textos novos por etapa (worktree `sofia-copy-management-f8e68e`, pedido do Victor; decisão 36): em Textos, "Novo texto" cria `novo.<nome>` (texto, até 3 botões, "quando usar" e as etapas: identificação, as dez da venda da terapia, neuro e parceiros; só no modo venda). Nessas etapas o modelo vê o texto e o "quando usar" (instrução `sistema/textos_da_equipe`) e o escolhe pelo nome; o código manda o texto exato. Sem etapa = desligado. Tabela `textos_novos` (migração 0004). Acréscimo do Victor: na conversa e no simulador, cada mensagem da Sofia diz a origem ("texto fixo <nome>" e "fala da Sofia · prompt <da etapa>", com link para editar, só para administrador; as falas guardam os prompts em `Mensagem.dados`). O revisor conferiu o código e as telas em 1440×900 e 390×844 e deu ok; na `main` e no Render (deploy manual) em 17/12. Em aberto para o Victor: ajuda na tela para escrever o "quando usar" e contagem de uso de cada texto novo (sem custo de OpenAI); "o que a Sofia entendeu" ao salvar (custa OpenAI). Mudar etapas e "quando usar" não tem histórico. Na identificação, um texto novo só sai depois que a pessoa disse o que procura.
- 21/12, parcerias (decisão 38; pedido da coordenação): a versão sugerida de 18/12 entrou em `regras/fluxos/parceiros/` (textos, prompts, fichas da Profectum, Materlândia e Bela Vista de Minas, argumentos) e o fluxo foi construído: pontos de extensão na terapia (`app/fluxos/terapia/variante.py`, sem `if parceiro`; a terapia não muda), fluxo de parceiros (`app/fluxos/parceiros/`), ganchos no núcleo (`atende`, `fora_do_prompt`, `para_a_identificacao`). **Interruptor `parceiros_no_ar`, desligado:** só o simulador e os números de teste usam o fluxo; quem chega de verdade por parceiro vai para a coordenadora, como antes. O revisor comparou 46 casos com a versão anterior: para pessoas reais, só muda o prompt da identificação. Antes de ligar: marcação no Hamilton sem mensalidade (hoje a coordenadora marca), [Quero, sim] por escrito fica sem resposta, aviso à coordenadora do menor com vínculo (A18), textos que faltam ([Agora não] do sem vínculo, "a equipe confirma o horário", parceiro não reconhecido), D1 com a Profectum. Fora desta entrega: rotina do mês (dias 17 e 22), `is_parceria` no Hamilton, página de detalhes de parceiros.
- 21/12, CPF: o resumo dos dados continua só com nome e idade (sem `dados.resumo_com_cpf`); a A18 continua valendo, para não contradizer a página de privacidade.
- 22/12, sete ajustes na venda da terapia (decisão 40; pedido da Thainá): IA, nome e idade depois do pagamento e sem `dados.resumo`, menor de 18, presencial com a coordenadora, faixas, aviso de 15 minutos e simulador com o papel do terapeuta. **Falta:** a Meta aprovar o `paciente_menor_de_idade`, e a equipe pô-lo em Configuração, "Modelos da Meta aprovados"; conferir se o termo de autorização está com os terapeutas; avisar o Victor e o Alan (LGPD da venda ao menor).

**Arquitetura** (`docs/arquitetura.md`): Python 3.12, FastAPI, SQLAlchemy assíncrono + Alembic, Postgres
próprio, painel em Jinja. `app/nucleo/` (chegada, máquina de etapas, estado, eventos, textos
fixos, montagem, garantias, envio, relógios, coordenadora, crise, pendências),
`app/fluxos/{terapia,neuro,parceiros}/` (cada um pela ficha), `app/adaptadores/{whatsapp,
openai,hamilton}/` (com versões falsas para o local, sem tocar em produção), `app/painel/`.

**Divisão:** (1) núcleo + base; (2) fluxos; (3) adaptadores; (4) painel, começando pelo
protótipo HTML. Revisor confere tudo antes de cada commit.

### Feito em 16/12/2026

- Pasta e repositório criados com as regras do Alan (textos de hoje), as decisões da equipe,
  a documentação do Hamilton e do Asaas, o `.env` e o plano.
- A Sofia-2 que tinha sido construída dentro da Sofia de hoje foi retirada de lá; as tabelas
  `sofia2_*` continuam no banco da Sofia de hoje até o Victor decidir apagá-las.
- Ambiente local: banco Postgres `sofia_v2` (usuário próprio), `DATABASE_URL` e `BASE_URL`
  locais no `.env`, `.venv` com as dependências de `requirements.txt`.

## Bloqueado (precisa do Victor)

Nada no momento (rodada de perguntas respondida em 16/12: decisões 19 a 30).
