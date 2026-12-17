# Arquitetura da Sofia nova

O contrato entre as quatro partes do código. Cada parte tem um dono (um construtor) e só mexe nos
seus arquivos; as outras partes a usam pela porta pública (`api.py` de cada módulo). Se uma porta
precisar mudar, quem é dono muda e avisa no relatório; quem usa se adapta.

## Pilha

Python 3.12, FastAPI, SQLAlchemy 2 assíncrono (asyncpg), Alembic, Postgres próprio, Jinja no
servidor para o painel (sem front separado), httpx para as bordas, SDK `openai`. Um serviço web
no Render (Frankfurt), com o agendador dentro do próprio processo. Dependências em
`requirements.txt`; ambiente em `.venv/`. Fuso `America/Sao_Paulo` em tudo (`zoneinfo`).

Rodar no computador: `.venv/bin/alembic upgrade head` e
`.venv/bin/uvicorn app.main:app --reload`. Banco local `sofia_v2` (o `DATABASE_URL` do `.env`).

## Onde fica cada coisa e quem é dono

```
app/
  main.py, config.py, db.py, registros.py     construtor 1 (base)
  nucleo/                                     construtor 1
    api.py                                    a porta do núcleo (abaixo)
  fluxos/
    terapia/, neuro/, parceiros/              construtor 2 (cada um com api.py)
  adaptadores/
    whatsapp/, openai/, hamilton/             construtor 3 (cada um com api.py)
  painel/                                     construtor 4 (rotas, templates/, static/)
alembic/                                      construtor 1 (migrações de todos; os outros
                                              descrevem as tabelas que precisam no relatório,
                                              ou criam a própria migração numerada depois da
                                              última, sem mexer nas outras)
requirements.txt                              construtor 1 (os outros pedem no relatório)
```

Modelos SQLAlchemy: cada parte declara as suas tabelas no próprio módulo (`modelos.py`), todas
sobre a mesma `Base` de `app/db.py`.

## Regras que valem para todas as partes

- `regras/` é a fonte dos textos, prompts, argumentos e Fatos; o que a equipe salva no painel vale
  por cima (decisão 23). Nenhum texto de copy dentro do código, nem em template do painel.
- Texto fixo: só pelo `enviar_texto_fixo(nome, marcadores)` do núcleo, numa mensagem só, com os
  botões do texto. Fala do modelo: só pelo `enviar_fala`, com as garantias e em bolhas.
- Textos novos (decisão 36): a equipe cria no painel `novo.<nome>` (tabela `textos_novos`, o texto
  em `textos_editados`) e o liga a etapas da venda; nelas o modelo o vê com o "quando usar" e o
  escolhe pelo nome na resposta, e o núcleo o manda pelo `enviar_texto_fixo`.
- A pessoa nunca fica sem resposta: falha, texto que falta ou parte não pronta → coordenadora.
- Registros técnicos (`logging`) sem o texto das mensagens, sem telefone inteiro, sem CPF.
- Nada é commitado pelos construtores: o orquestrador commita depois do ok do revisor.

## Porta do núcleo (`app/nucleo/api.py`)

O construtor 1 escreve esta porta primeiro, com estas assinaturas, para os outros poderem
importar desde o começo.

```python
# Entrada (chamada pelo webhook do WhatsApp e pelo simulador do painel)
@dataclass
class MensagemRecebida:
    telefone: str            # só dígitos, com 55
    wamid: str
    quando: datetime
    tipo: str                # texto | botao | lista | audio | imagem | documento | reacao | outro
    texto: str | None        # o texto, ou o título do botão/lista tocado
    botao_id: str | None
    midia_id: str | None
    mime: str | None
    nome_perfil: str | None

async def receber(msg: MensagemRecebida) -> None

# Para os fluxos
class Fluxo(Protocol):
    nome: str                                  # "terapia", "neuro", "parceiros"
    def entra(self) -> str                     # o "Entra" da ficha, para o prompt da identificação
    async def ao_entrar(self, conversa, origem: str) -> None
    def prompts(self, conversa) -> list[str]   # nomes: voz do fluxo + prompt da etapa (o núcleo põe
                                               # a voz, os Fatos, o resumo e as mensagens)
    def ferramentas(self, conversa) -> list[dict]   # as da etapa (o núcleo põe as gerais)
    async def executar(self, conversa, nome: str, args: dict) -> dict
    async def ao_tocar(self, conversa, botao: str) -> bool    # True se tratou sem o modelo
    async def tarefa(self, conversa, tipo: str, dados: dict) -> None   # agendamentos do fluxo
    def tarefas_diarias(self) -> list[tuple[str, time]]           # ex.: Pix Automático
    async def rodar_tarefa_diaria(self, nome: str) -> None
    def resumo(self, conversa) -> str          # os campos do fluxo no resumo do estado
    def pronto(self) -> bool                   # False quando falta o prompt (neuro, parceiros)

def registrar_fluxo(fluxo: Fluxo) -> None
async def enviar_texto_fixo(conversa, nome: str, marcadores: dict | None = None) -> None
async def enviar_fala(conversa, texto: str) -> None
async def enviar_modelo_meta(telefone: str, nome_modelo: str, variaveis: list[str], *,
                             a_qualquer_hora: bool = False) -> bool
async def mudar_etapa(conversa, etapa: str, evento: dict | None = None) -> None
async def mudar_fluxo(conversa, fluxo: str, origem: str) -> None
async def registrar_evento(conversa, tipo: str, dados: dict) -> None
async def chamar_coordenadora(conversa, motivo: str, resumo: str = "") -> None
async def agendar(conversa, quando: datetime, tipo: str, dados: dict) -> int
async def cancelar_agendamentos(conversa, tipo: str | None = None) -> None
async def abrir_pendencia(conversa, chave: str, quem: str, prazo: datetime | None, dados: dict) -> int
async def fechar_pendencia(chave: str) -> None
def valor(chave: str)                          # valor do painel (preços, links, prazos, interruptores)
def texto(nome: str) -> Texto                  # texto fixo carregado (para conferir botões etc.)
def agora() -> datetime                        # sempre em São Paulo

# Para o painel
async def listar_conversas(filtro) ; async def obter_conversa(id)
async def assumir(conversa_id, usuario) ; async def devolver(conversa_id, usuario)
async def enviar_como_coordenadora(conversa_id, usuario, texto)
async def listar_textos() ; async def salvar_texto(nome, conteudo, botoes, usuario)
async def historico_texto(nome) ; async def ler_valores() ; async def salvar_valor(chave, v, usuario)
async def listar_pendencias(filtro) ; async def resolver_pendencia(id, usuario, nota)
async def funil(periodo)
```

A conversa (`Conversa`) tem as colunas do núcleo (telefone, nome, modo, fluxo, etapa, com quem
está, última mensagem da pessoa, lembrete, retomada, apagar) e um `estado` JSONB em que cada fluxo
guarda os seus campos sob o próprio nome (`estado["terapia"]`).

## Portas dos adaptadores (construtor 3)

- `app/adaptadores/whatsapp/api.py`: `enviar_texto(telefone, texto, botoes=None) -> wamid`,
  `enviar_lista(telefone, texto, botao, opcoes)`, `enviar_imagem(telefone, png_bytes, legenda=None)`,
  `enviar_modelo(telefone, nome, idioma, variaveis, botoes=None)`, `marcar_lida(wamid, digitando)`,
  `baixar_midia(midia_id) -> (bytes, mime)`, `limpar_variavel(texto, maximo)`. Rotas
  `GET/POST /webhook/whatsapp` (verificação e assinatura `X-Hub-Signature-256`), que traduzem a
  entrega da Meta em `MensagemRecebida` e chamam `nucleo.api.receber`. Com
  `ENVIRONMENT=development`, nada sai para a Meta: o envio é simulado (devolve um wamid falso).
- `app/adaptadores/openai/api.py`: `responder(mensagens, ferramentas, *, imagem=None) ->
  Resposta(texto, chamadas)`, `transcrever(audio, mime) -> str | None`, `checar() -> bool`.
- `app/adaptadores/hamilton/api.py`: uma função por rota de `docs/hamilton.md` e
  `docs/asaas.md` (login JWT com trava e novo login no 401). Hamilton de produção, com dados de
  produção (decisão 20).

## Painel (construtor 4)

Rotas sob `/painel`, sessão assinada com `SECRET_KEY`, login por pessoa. Telas: conversas,
conversa (assumir, devolver, escrever como coordenadora, card do estado, "texto fixo: <nome>"),
pendências, configuração (valores, links, interruptores, horários, números de teste, terapeuta
de teste, prompts e textos fixos com histórico), funil, usuários, registro de acesso. Notificação
web push. `/privacidade` (a página de `docs/`). Simulador de conversa só com
`ENVIRONMENT=development`, que chama `nucleo.api.receber`. Visual: `CLAUDE.md`, seção Telas.
