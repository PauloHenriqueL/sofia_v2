# Construtor: textos novos por etapa (decisão 36)

Pasta (worktree git, rode tudo daqui):
`/home/paulo/Documentos/projetos/allos/sofia_v2/.claude/worktrees/sofia-copy-management-f8e68e`.
O `.env` e o ambiente Python ficam no checkout principal
(`/home/paulo/Documentos/projetos/allos/sofia_v2`); use-os de lá, sem copiar o `.env` para cá.

Leia antes: `CLAUDE.md`, `docs/construcao/comum.md` (vale tudo, menos a pasta, que é esta, e o
scratchpad, que é `/tmp/claude-1000/s/281105128404/scratchpad`), `docs/arquitetura.md` e
`docs/decisoes-da-equipe.md` (em especial 12, 23, 33 e 36).

## O pedido (Victor, 17/12)

A equipe cria, pelo painel, **textos novos** (copy) e liga cada um a uma ou mais **etapas**. Na
etapa, a Sofia (o modelo) vê o texto com o "quando usar" escrito pela equipe e o escolhe **pelo
nome** quando a situação bate; o código manda o texto exato. É o mesmo caminho dos argumentos
(decisão 33): o modelo nunca escreve nem muda o texto.

## O que construir

### Núcleo (`app/nucleo/`)

1. **Tabela `textos_novos`** (`modelos.py` + migração `alembic/versions/0004_...`): `id`, `nome`
   (único, `novo.<slug>`, slug `[a-z0-9_]`), `etapas` (JSONB, lista de chaves de etapa), `quando`
   (o "quando usar", texto), `usuario`, `criado_em`. O conteúdo e os botões ficam em
   `textos_editados` (histórico, como os outros textos). Sem apagar: tirar de todas as etapas é
   como a equipe desliga um texto (o nome fica reservado, o histórico fica).
2. **Chave da etapa:** `identificacao` (sem fluxo) ou `<fluxo>/<etapa>` (ex.: `terapia/objecoes`).
   As etapas que a equipe pode escolher: a identificação, as dez da venda da terapia (as de
   `Terapia.etapas`), e as de neuro e parceiros. Só no modo venda. Confira como neuro e parceiros
   ficam (`etapa` e `modo`) e escolha a chave certa. Os rótulos vêm de `app/painel/rotulos.py`
   (`ETAPAS`); não repita nomes.
3. **`textos.py`:** em `carregar()`, cada linha de `textos_novos` entra no catálogo como `Texto`
   `tipo="novo"`, `arquivo="painel"`, com as partes e os botões do último salvamento, o `quando`
   e as etapas (campo novo no `Texto`). A conferência ao ligar e ao salvar (`problemas`) vale
   igual: botões até 3 e até 20 caracteres, texto com botões até 1024, só marcadores do painel
   (`valores.SEMENTES`). Funções para o painel, pela porta `api.py`: criar (recusa nome repetido,
   nome fora do padrão, etapa desconhecida, "quando usar" vazio e o que `problemas` recusa) e
   mudar as etapas e o "quando usar". O texto e os botões de um texto novo mudam pelo
   `salvar_texto` de hoje; "voltar ao pacote" não existe para ele (recuse). Uma função que diz
   os nomes dos textos novos da etapa em que a conversa está.
4. **`montagem.py`:** na etapa com textos novos,
   - o prompt do sistema ganha uma instrução nova, `sistema/textos_da_equipe` (escreva em
     `regras/nucleo/prompts/sistema.md`, com "**Quando:** ... Escrita pelo Claude em 17/12
     (decisão 36)", no estilo das outras: curta, diz que cada texto vai em `mensagens` como
     `fixo`, pelo nome, só quando a situação bate com o "quando usar", e que a fala não repete o
     texto), seguida da lista: nome, "quando usar" e o texto, como `_argumento` faz;
   - os nomes entram no `enum` do `fixo` do schema da resposta (`_formato`), junto com os do
     fluxo;
   - no `_enviar`, um `fixo` que é texto novo sai pelo núcleo (`enviar_texto_fixo`), também na
     identificação (sem fluxo); os outros seguem para o fluxo como hoje;
   - `uma_por_vez`, o molde do `refazer_com_argumento` e o `responda_com` continuam só com os
     textos do fluxo.
   Toque num botão de texto novo: hoje um toque que ninguém trata chega ao modelo como a
   mensagem da pessoa (`chegada._tocou`). Confirme que é isso e não mude.

### Painel (`app/painel/`)

5. Em **Textos** (só administrador): botão "Novo texto"; filtro e grupo "Criados pela equipe".
6. **Criar** (`/painel/textos/novo`, registre antes da rota `{nome:path}`): nome (o `novo.` vem
   fixo, a equipe digita o resto), etapas (caixas de marcar, agrupadas por fluxo, com os rótulos
   do painel), "quando usar" (obrigatório; diga na tela que é o que a Sofia lê para decidir), o
   texto (uma mensagem) e os botões (opcionais, um por linha, até 3). Erros na tela, como na
   edição de hoje, sem perder o que foi digitado.
7. **Editar** um texto novo na tela de texto de hoje (`texto.html`): além do texto e dos botões,
   as etapas e o "quando usar"; sem o "voltar ao pacote"; histórico como os outros.
8. Visual: o do painel de hoje (visual Ficha, `painel.css`), em desktop e celular (390px), sem
   tela nova de estilo próprio. Reaproveite as classes que existem.

### Documentação

9. `docs/arquitetura.md` e a docstring de `app/nucleo/api.py`: uma linha cada sobre os textos
   novos. `docs/guia-para-a-equipe.html`, se ele explica a tela de textos: um parágrafo curto.

## Pronto quando

- `alembic upgrade head` roda no banco local `sofia_v2` (nunca no do Render).
- Um script descartável no scratchpad, no banco local e com os adaptadores falsos (nada de
  OpenAI: a conta está sem créditos e não se gasta crédito em teste), mostra: criar um texto
  novo ligado a `terapia/objecoes`; `carregar()` o põe no catálogo; numa conversa fictícia nessa
  etapa, o prompt montado traz a instrução e o texto, e o schema traz o nome no `enum`; numa
  conversa noutra etapa, não traz; uma resposta `{"mensagens": [{"tipo": "fixo", "nome":
  "novo.x"}]}` grava a mensagem de saída com `texto_fixo = "novo.x"` e o texto exato; o mesmo na
  identificação; criar com botão de 21 caracteres, marcador desconhecido ou nome repetido é
  recusado. Apague o que o script criou.
- O app sobe localmente e as telas de criar e editar funcionam (o revisor faz a verificação de
  tela com Playwright).

Não commite. Entregue o relatório pedido em `comum.md`.
