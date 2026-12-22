# Demandas — Sofia nova

## Objetivo atual

Construir a Sofia nova do zero, seguindo `PLANO.md`, até o Alan conseguir conversar com ela
pelo número da Sofia de hoje, depois da troca no fim de semana (19–20/12). Prazo da
construção: sexta, 18/12, à noite.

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
  Versões de texto escritas por extenso (`docs/construcao/versoes.md`) em revisão. Falta a
  planilha das indicações fora da Allos (o artifact não abre daqui; pedida ao Victor).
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
- 22/12, horário antes do pagamento (decisão 39; pedido da Thainá): clínica, dados, horário com o nome de quem atende, reserva na Sofia até o fim do dia seguinte, pagamento, marcação no Hamilton. Tabela `terapia_horarios_guardados` (migração 0005). **Falta:** aprovar na Meta os seis modelos novos (`pagamento_recebido_horario`, `confirmar_horario`, `pode_chamar`, `pode_chamar_em_conferencia`, `paciente_menor_de_idade`, `horario_liberado`) e pô-los em Configuração, "Modelos da Meta aprovados"; conferir se o termo de autorização está com os terapeutas; avisar o Victor e o Alan (LGPD da venda ao menor).
- 22/12, presencial com a coordenadora (decisão 40; pedido da Thainá): seis textos `presencial.*`, pendência "Presencial" no painel com "Enviar" e "Não achei".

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
