# Construtor 1 · base e núcleo

Leia antes `docs/construcao/comum.md`. Você é o caminho crítico: a partir da troca, toda mensagem
precisa ter resposta.

## Leia
1. `CLAUDE.md`, `docs/arquitetura.md` (siga as assinaturas da porta do núcleo),
   `docs/decisoes-da-equipe.md` (atenção às 4, 5, 12, 13, 17, 18, 20, 21, 23–26, 29, A18, A33).
2. `regras/LEIA-ME.md`; `regras/nucleo/especificacao.md`; `regras/nucleo/textos-fixos.md`;
   `regras/nucleo/prompts/voz.md` e `identificacao.md`; `regras/nucleo/fatos-da-allos.md`;
   `regras/nucleo/lgpd.md` (seções 1 e 3).
3. `regras/implementacao/guia.md` (seção 3 e Fases 0, 1, 2); `contratos.md`; `estado-e-eventos.md`;
   `relogios.md`; `modelos-meta.md`; `testes.md` (T0–T2, só como lista do que conferir).
4. O formato dos textos: `regras/fluxos/terapia/textos-fixos.md`, "Como ler cada texto"
   (cabeçalho "### `nome`", **Quando:**, **Botões:** [..], o texto em linhas "> ") e a tabela
   "Marcadores" do fim; o mesmo formato em `fluxos/neuro` e `fluxos/parceiros`; argumentos em
   `fluxos/terapia/argumentos.md`.
5. `docs/hamilton.md` seções 2, 6, 7.1, 7.3 (pendências): você usa o adaptador do construtor 3.

## Seus arquivos
`app/main.py`, `app/config.py`, `app/db.py`, `app/registros.py`, `app/nucleo/**`, `alembic/` e
`alembic.ini`, `requirements.txt`. Em paralelo: construtor 2 (`app/fluxos/**`), 3
(`app/adaptadores/**`), 4 (`app/painel/**`). Você é dono do alembic; os outros podem criar
migrações próprias depois da sua: confira `alembic heads` e junte cabeças com uma migração de
merge. O `main.py` inclui os routers `app.adaptadores.whatsapp.rotas` e `app.painel.rotas`.

## O que construir (em fatias que já rodam)
**Fatia 1 (o mais cedo possível, os outros dependem):**
- config (pydantic-settings, variáveis do `.env.example`), db (engine assíncrono, `Base`, sessão),
  main (FastAPI, lifespan), alembic assíncrono, registros (sem texto de mensagem, sem telefone
  inteiro, sem CPF; JSON com `LOG_JSON`).
- `app/nucleo/api.py` com TODAS as assinaturas de `docs/arquitetura.md` primeiro.
- Modelos: Conversa (colunas do núcleo + `estado` JSONB por fluxo), Mensagem (entrada e saída; nome
  e versão do texto fixo quando for texto fixo; CPF mascarado, A18), Evento do funil, Agendamento
  (persistente), Pendencia local (espelho para o painel), Valor do painel (com histórico; sementes:
  preços e valores por sessão da tabela "Marcadores", horário de envio 9–21, prazos de
  `relogios.md`, os valores da decisão 26, frase dos vídeos sempre desligada, números de teste
  vazios, terapeuta de teste 88, lista de sinais de crise vazia), TextoEditado (decisão 23, com
  histórico).
- Carregador de textos (decisões 12 e 23): todos os textos fixos (núcleo, terapia, neuro,
  parceiros), prompts (sem a 1ª linha), argumentos, Fatos (só a seção "Fatos", com "o valor da
  mensagem de preço" no lugar dos marcadores de preço); o editado no painel vale por cima. Guarde o
  texto exatamente como está no arquivo (só tirando o "> " do começo de cada linha do bloco
  citado; linha "> " vazia = linha em branco). Conferência ao ligar (12.5): não sobe se um nome
  usado pelo código não existe, se falta marcador, botão > 20 caracteres, texto com botões > 1024.
  Textos "a escrever" e prompts não escritos (neuro, parceiros) não derrubam a subida: ficam "não
  disponível" e o fluxo vai para a coordenadora (decisão 24). `salvar_texto` aplica a mesma
  conferência e recusa o inválido.
- Envio em dois caminhos (decisões 4 e 12): `enviar_texto_fixo` = uma mensagem com os botões
  exatos (lista quando houver lista), sem bolhas e sem garantias que cortam, com a conferência no
  envio (montado × carregado com marcadores trocados; diferente não sai e avisa a equipe);
  `enviar_fala` = garantias + bolhas pela linha em branco.

**Fatia 2:**
- Garantias de saída: valor em reais do modelo barrado (refaz uma vez sem o valor; se vier de novo,
  a frase é cortada); nenhum nome da equipe para o paciente; vocativo errado cortado; nada de JSON,
  `{{...}}` ou lixo de formatação; fala que imita trecho grande de texto fixo é trocada ou cortada
  (12.6).
- Montagem (núcleo 2.4): voz + voz do fluxo + prompt da etapa + Fatos + resumo + mensagens
  recentes; ferramentas da etapa + gerais. O que a pessoa pediu para apagar não vai ao modelo. Laço
  de ferramentas; decisão 5 (resposta vazia depois de ferramenta → última chamada sem
  ferramentas; ainda falhou → `falha.ia` + coordenadora).
- Máquina de etapas, eventos, `registrar_fluxo`, roteamento; fluxo com `pronto()` False → coordenadora.
- Chegada: junção (`DEBOUNCE_SEGUNDOS`), lida/digitando (`SIMULAR_DIGITACAO`), portões (equipe pelo
  telefone → modo equipe; áudio → transcrição ou `audio.sem_transcricao` + chamado; anexo: com
  cobrança aberta, gancho no fluxo; senão `anexo.recebido` + chamado; sem texto; reação sem
  resposta; trava contra robô), crise (`acionar_crise` e a lista de sinais do painel, que o pacote
  não traz: registre em `duvidas.md`), reconhecimento pelo Hamilton (`reconhecimento.retomada`,
  `reconhecimento.qual_atendimento`), modo (venda, paciente, equipe), identificação e roteamento
  (o texto de preço é do fluxo de terapia).

**Fatia 3:**
- Coordenadora e crise (contratos.md seção 3): frase de cada motivo, passa ou só avisa,
  `conversa.na_coordenadora` uma vez, nenhum texto de etapa com ela, devolução pelo painel →
  `conversa.sofia_de_volta`. Fora da janela, `alerta_thaina` (A33) ao WhatsApp da coordenação
  (contatos do Hamilton), das 9h às 21h menos crise e risco. Notifica o painel por
  `app.painel.api.notificar(titulo, corpo, url)`. Abre pendência (local + Hamilton).
- Relógios: lembrete de etapa 23 h depois (22h–6h → 18h), `lembrete.geral`, regras de quando não
  sai; retomada combinada (fora da janela pelo `inicio_contato_allos`, A33; modelo não aprovado não
  sai, decisão 17); janela de 24 h; envio iniciado só das 9h às 21h; checagem da OpenAI a cada 30
  min; tarefas diárias dos fluxos.
- Pendências (abrir, fechar, subir de nível; espelho local); `registrar_pedido_dados`.
- Porta do painel (conversas, assumir/devolver, escrever como coordenadora, textos, valores,
  pendências, funil).

Não use o navegador nem o Playwright (são do construtor 4 e do revisor).
