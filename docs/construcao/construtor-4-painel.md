# Construtor 4 · painel

Leia antes `docs/construcao/comum.md`.

## Leia
1. `CLAUDE.md` (seção "Telas"), `docs/arquitetura.md` (as funções da porta do núcleo),
   `docs/decisoes-da-equipe.md` (atenção às 12, 18, 21–29).
2. `regras/nucleo/especificacao.md` seções 3, 9, 10; `regras/fluxos/terapia/especificacao.md`
   (Painel) e `ficha.md` (Painel); `regras/implementacao/estado-e-eventos.md`;
   `regras/implementacao/contratos.md` seção 3; `regras/nucleo/lgpd.md` (registro de acesso).
3. Referência visual: `/home/paulo/Documentos/projetos/allos/front/index.html` e os prints em
   `/home/paulo/Documentos/projetos/allos/front/.playwright-mcp/`. Dela: Inter e Inter Tight,
   respiro generoso, cartões arredondados, ícones de traço, animações leves de entrada (desligadas
   com `prefers-reduced-motion`), cores em variáveis CSS. Branco e laranja (#ff7a33), sem preto e
   sem tema escuro; texto em cinza-escuro quente, nunca preto.

## Seus arquivos
`app/painel/**` (`rotas.py` com o APIRouter que o main inclui; `api.py` com
`notificar(titulo, corpo, url)`, que o núcleo chama nos chamados; `modelos.py` para usuários,
registro de acesso e inscrições de notificação; `templates/`; `static/`). Tabelas suas: migração
própria, depois da última, sem mexer nas outras. Conversas, mensagens, textos, valores, pendências
e funil vêm de `app.nucleo.api`.

## O que construir (sem protótipo para aprovação, decisão 28)
- Login por pessoa (decisão 29): o primeiro administrador vem de `PAINEL_USER`/`PAINEL_PASSWORD`;
  ele cria os outros. Senha com hash, sessão assinada com `SECRET_KEY`.
- Conversas: lista (com a coordenadora em destaque, crise primeiro, busca); uma conversa
  (histórico em bolhas, "texto fixo: <nome>" nas mensagens de texto fixo, card do estado,
  Assumir / Devolver à Sofia, caixa para a coordenadora escrever quando assumiu). Todo acesso
  registrado.
- Pendências (decisão 21): chamados, pendências da Sofia, pedidos de férias (decisão 22), quem
  pagou e só pode começar mais tarde; resolver com nota; abrir a conversa.
- Configuração: valores (preços das clínicas e das faixas com o valor por sessão ao lado; prazos;
  horário de envio; links; interruptores das frases do Google e da fila; números de teste e
  terapeuta de teste; lista de sinais de crise) e PROMPTS E TEXTOS FIXOS (decisão 23): mudar
  qualquer um, ver o do pacote, o editado, o histórico, e voltar ao do pacote; o salvamento recusa
  o que a conferência do núcleo recusar, mostrando o motivo. O editor mostra e grava o texto
  exatamente como está (sem trocar aspas, espaços ou quebras de linha). Prompts da neuro e de
  parceiros aparecem como "a escrever".
- Funil por etapa; usuários; registro de acesso.
- Notificação web push com som no celular da coordenadora (`PUSH_VAPID_*`, pywebpush; service
  worker e manifest).
- `/privacidade`: serve `docs/pagina-de-privacidade.html` como está.
- Simulador de conversa, só com `ENVIRONMENT=development`: telefone fictício, caixa para escrever
  como a pessoa, botões das mensagens da Sofia clicáveis; chama `app.nucleo.api.receber` e mostra
  a conversa do banco. É por ele que o revisor passa pelo fluxo.
- Nenhum texto de copy da Sofia nos templates. Os rótulos do próprio painel são seus.

## Como verificar (obrigatório)
Suba o app local (`.venv/bin/alembic upgrade head`; `.venv/bin/uvicorn app.main:app --port 8000`),
abra cada tela com o Playwright (MCP playwright; o navegador é só seu agora) em 1440px e 390px,
passe pelo fluxo principal (login, lista, conversa, assumir, escrever, devolver, pendência
resolvida, salvar um valor, editar e voltar um texto, simulador), confira o console (zero erros)
e salve os prints em `.prints/`. Só dados fictícios.

JS mínimo, sem framework de front; CSS próprio com variáveis.
