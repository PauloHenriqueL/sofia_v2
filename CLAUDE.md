# Sofia nova (sofia_v2)

Assistente de WhatsApp da Associação Allos, construída **do zero** a partir das regras do Alan.
Tudo em português do Brasil (código, textos, commits). Fuso: America/Sao_Paulo.

## Onde está cada coisa

- `regras/` — o pacote do Alan: especificação do núcleo e dos fluxos (terapia, neuro,
  parceiros), textos fixos, prompts, argumentos, Fatos da Allos, contratos das ferramentas,
  estado e eventos, relógios, modelos da Meta, LGPD. **É a única fonte do que a Sofia diz e
  faz.** As instruções originais dele estão em `regras/INSTRUCOES-DO-ALAN.md`.
- `docs/decisoes-da-equipe.md` — o que o Victor decidiu sobre o pacote. Onde muda o pacote,
  vale a decisão.
- `docs/hamilton.md` — como ler e gravar dados no Hamilton (rotas, campos, login).
- `docs/asaas.md` — a cobrança, que passa sempre pelo Hamilton.
- `PLANO.md` — o que construir e em que ordem. `demandas.md` — onde parou.
- `.env` (nunca versionado) e `.env.example` — as variáveis.

## Regras deste projeto

1. **Nada da Sofia de hoje é herdado:** nem código, nem telas, nem regras. O repositório
   `allos/sofia` não é fonte de nada. Onde o pacote diz "Fica" (comportamento que continuava
   no código de hoje), aqui ele é construído novo, seguindo o que o pacote descreve.
2. **Textos e prompts são dados:** o código os carrega de `regras/` e manda exatamente como
   estão, só trocando os marcadores (`{{nome}}`, valores do painel). Nunca reescreva, encurte
   ou copie um texto para dentro do código. Um texto fixo sai numa mensagem só; só a fala do
   modelo é dividida em bolhas. O modelo escolhe o texto pelo nome, nunca pelo conteúdo: as
   seis garantias estão em `docs/decisoes-da-equipe.md`, decisão 12. Faltou texto para um
   caso: pergunte, não escreva.
3. **Quando o pacote não responde, não invente:** pergunte ao Victor (e anote em
   `regras/implementacao/duvidas.md`).
4. **Hamilton é o único sistema compartilhado.** A Sofia tem banco próprio; paciente,
   terapeuta, horário, vínculo, pendência e cobrança vêm do Hamilton pela API.
5. **O Asaas só pelo Hamilton.** A Sofia nunca chama o Asaas.
6. **Sem testes automáticos** (pedido do Victor): o teste é o Alan conversando com a Sofia.
   Isto substitui, neste projeto, a regra de testes E2E das instruções gerais e as fases
   "pronto quando os testes passarem" do pacote.
7. **Commits direto na `main`**, sem branch. Nunca versionar o `.env`.
8. **Nenhuma mensagem para pessoa real** fora dos números de teste até a troca
   (`regras/implementacao/troca.md`). Asaas só no sandbox até lá.
9. **LGPD:** nada de dado de paciente em log, commit ou print; CPF nunca pedido de outro jeito
   que o decidido (A7/A38); registros técnicos sem o texto das mensagens.
