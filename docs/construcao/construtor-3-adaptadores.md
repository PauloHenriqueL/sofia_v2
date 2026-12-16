# Construtor 3 · adaptadores (WhatsApp, OpenAI, Hamilton)

Leia antes `docs/construcao/comum.md`.

## Leia
1. `CLAUDE.md`, `docs/arquitetura.md` (as portas que você entrega e a `MensagemRecebida`/`receber`
   do núcleo), `docs/decisoes-da-equipe.md` (atenção às 2, 13, 14, 16, 17, 20, A6, A18, A19, A25,
   A33, A39).
2. `docs/hamilton.md` e `docs/asaas.md` inteiros.
3. `regras/nucleo/especificacao.md` seções 7 e 8; `regras/implementacao/modelos-meta.md`;
   `regras/implementacao/guia.md` Fase 3; `regras/nucleo/lgpd.md` seções 1 e 3.

## Seus arquivos
`app/adaptadores/whatsapp/`, `app/adaptadores/openai/`, `app/adaptadores/hamilton/` (cada um com
`api.py`), e `docs/modelos-meta-conta.md`. Variáveis de `app/config.py` (construtor 1). Dependência
nova: peça no relatório.

## O que construir (comece pelas assinaturas de `api.py`)
- **WhatsApp:** rotas `GET/POST /webhook/whatsapp` em `rotas.py` (verificação com
  `WHATSAPP_VERIFY_TOKEN`; POST conferindo `X-Hub-Signature-256` com `WHATSAPP_APP_SECRET`;
  responde 200 rápido e processa em segundo plano); cada entrega vira `MensagemRecebida` (texto,
  `interactive` button_reply/list_reply, `button` de modelo, áudio, imagem, documento, reação,
  outros; statuses ignorados) e chama `app.nucleo.api.receber`. Envio: texto com até 3 botões,
  lista (até 10 opções), imagem (PNG em bytes, upload), modelo (nome, idioma, variáveis, botões),
  lida com "digitando", baixar mídia, `limpar_variavel`. O texto vai à Meta exatamente como chega
  (nada de cortar, trocar ou formatar o corpo de um texto fixo). Com `ENVIRONMENT=development`
  nada sai para a Meta: envio simulado, wamid falso, log só com o tipo.
  Levante (só leitura, Graph API com `WHATSAPP_WABA_ID`) os modelos da conta e escreva
  `docs/modelos-meta-conta.md`: nome, status, categoria, idioma, corpo com as variáveis, botões
  (nenhum dado de pessoa). Em especial `alerta_thaina` e `inicio_contato_allos` (A33).
- **OpenAI:** `responder(mensagens, ferramentas, imagem=None)` com `OPENAI_MODEL` e chamada de
  ferramentas; imagem (comprovante); `transcrever` com `OPENAI_AUDIO_MODEL`; `checar()`. Falha e
  tempo limite sinalizados para o núcleo. Sem log de conteúdo.
- **Hamilton:** login JWT com trava, novo login e uma repetição no 401; uma função por rota de
  `docs/hamilton.md` (7.1 a 7.5) e `docs/asaas.md` (seção 4), com entradas e saídas tipadas e erros
  distintos (400 com o detalhe, 404, 502, fora do ar). Telefones pela seção 6. Hamilton de produção
  (`HAMILTON_API_URL`). Verifique só com leituras (login, horários livres, perfis, contatos,
  abordagens, captações, busca com telefone fictício), mostrando só contagens, chaves e códigos.
  A Sofia nunca chama o Asaas.

Webhook: verifique subindo o uvicorn e mandando POSTs locais no formato da Meta com a assinatura
calculada. Não use o navegador.
