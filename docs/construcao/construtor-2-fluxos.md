# Construtor 2 · fluxos (terapia, neuro, parceiros)

Leia antes `docs/construcao/comum.md`.

## Leia
1. `CLAUDE.md`, `docs/arquitetura.md` (o protocolo `Fluxo` que você implementa e a porta do núcleo),
   `docs/decisoes-da-equipe.md` (atenção às 4–9, 12, 16–18, 20–27, e A2, A7, A9, A10, A17–A25,
   A33–A36, A38, A39).
2. `regras/LEIA-ME.md`; `regras/nucleo/especificacao.md` (o que o núcleo faz);
   `regras/implementacao/guia.md` (seção 3 e Fases 4, 5, 6); `contratos.md`; `estado-e-eventos.md`;
   `relogios.md`; `modelos-meta.md`; `testes.md` (T4–T6 e cenários, só como lista do que conferir).
3. Terapia: `regras/fluxos/terapia/` inteiro (ficha, especificação, acompanhamento, textos fixos,
   argumentos, hamilton-tags, todos os prompts).
4. Neuro e parceiros: `regras/fluxos/neuro/` e `regras/fluxos/parceiros/` inteiros.
5. `docs/hamilton.md` e `docs/asaas.md` inteiros (cobrança só pelo Hamilton).

## Seus arquivos
`app/fluxos/**` (terapia, neuro, parceiros, cada um com `api.py`; `modelos.py` se tiver tabela
própria, como o pedido de férias e os argumentos usados; migração alembic própria, depois da
última, sem mexer nas outras).

## O que construir, por prioridade (o que não ficar pronto vai para a coordenadora)
1. **Terapia, a venda (Fase 4), etapas 3 a 11:** aviso e escolha (com o registro do toque),
   descoberta, apresentação, decisão e as duas retomadas, objeções com o banco de argumentos
   (filtros, ordem, o "E", versões por para quem é, sequência fixa do valor, fechamento pela
   contagem da frase do trabalho, pitch uma vez por conversa, `indicar_fora` como está no copy,
   decisão 27), faixas e fila (tags do Hamilton, 5 minutos, reserva até 21h do dia seguinte, vaga
   aberta), pagamento pelo Hamilton (nome completo e CPF com os textos do pacote, A7/A38; Pix
   Automático e cartão enquanto `pix_do_mes` não está aprovado, A25; entrega A19:
   copia-e-cola numa bolha separada + imagem do QR, ou o link; `conferir_pagamento`;
   `comprovante.em_conferencia`, reconferência em 15 min, `pagamento_nao_aparece`), dados que
   faltam, horário (horários livres, até 3 por rodada, 3 rodadas, reserva e marcação, mensagens ao
   terapeuta e à coordenadora), cadastro e marcação no Hamilton depois do pagamento. Quem pagou e
   só pode começar mais tarde vira pendência da coordenadora, que assume no painel (decisão 21).
   Valor visto vale 60 dias. Preços e valores por sessão sempre do painel, nunca calculados
   (decisão 6).
   **Números de teste (decisão 20):** telefone na lista de números de teste do painel → a escolha
   de horário só usa a terapeuta de teste (valor do painel, hoje 88). Fora disso, fluxo normal.
2. **Terapia, depois da venda (Fase 5):** confirmação da primeira sessão; contatos depois da
   primeira sessão e dos 60 dias (com A34–A36); modo paciente (troca de terapeuta, segunda via,
   troca da forma, conferência, valor e vencimento, devolução → coordenadora com o protocolo); modo
   equipe (respostas às pendências, data da primeira sessão, pedido de férias como em
   `prompts/equipe.md`, guardado numa tabela sua e aberto como pendência local da coordenação,
   decisão 22; outros assuntos → coordenadora; `risco` a qualquer hora); mensalidades (Pix do mês só
   com o modelo aprovado; mensalidade em aberto V+7 por `cobrancas/em-aberto`; tarefa diária
   `tarefas/pix-automatico`). Modelo da Meta não aprovado não sai (decisão 17).
3. **Neuro e parceiros (Fase 6):** como o pacote descreve, mas sem prompt ainda (o Victor põe pelo
   painel, decisão 24): `pronto()` False enquanto o prompt não existir; quando existir, funciona sem
   mudar código. As diferenças de parceiros ficam no fluxo de parceiros, nunca na terapia.

Para confirmar um pagamento de teste no sandbox, um script descartável fora do repositório pode
usar a `ASAAS_TESTE_API_KEY` de `/home/paulo/Documentos/projetos/allos/hamilton-api/.env`
(`receiveInCash`, `docs/asaas.md` seção 6). Isso nunca entra no código da Sofia. CPF só fictício
e válido. Não use o navegador.
