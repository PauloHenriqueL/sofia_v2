# Demandas — Sofia nova

## Objetivo atual

Construir a Sofia nova do zero, seguindo `PLANO.md`, até o Alan conseguir conversar com ela
pelo número da Sofia de hoje, depois da troca no fim de semana (19–20/12). Prazo da
construção: sexta, 18/12, à noite.

## Em andamento

**Próximo passo:** o Victor responde a rodada única de perguntas (lista em "Bloqueado"); com as
respostas, escrever `docs/arquitetura.md` (módulos, donos e contratos entre eles) e disparar os 4
construtores e, depois, o revisor. Daí em diante, construir sem parar para perguntar.

**Arquitetura proposta:** Python 3.12, FastAPI, SQLAlchemy assíncrono + Alembic, Postgres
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

- Rodada única de perguntas antes de construir (16/12): Render em Frankfurt, Hamilton na
  construção e depois da troca, cadastro real depois do pagamento no sandbox, lacunas do
  Hamilton, prompt da neuro, parceiros, texto que faltar, links do painel, planilha de fora,
  protótipo, usuários do painel, notificação no celular, conversas no meio na troca.
