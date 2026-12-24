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
- `docs/resultados.md` — a tabela das notas e respostas do acompanhamento, com consultas prontas.
- `PLANO.md` — o que construir e em que ordem. `demandas.md` — onde parou.
- `.env` (nunca versionado) e `.env.example` — as variáveis.

## Regras deste projeto

1. **Nada da Sofia de hoje é herdado:** nem código, nem telas, nem regras. O repositório
   `allos/sofia` não é fonte de nada. Onde o pacote diz "Fica" (comportamento que continuava
   no código de hoje), aqui ele é construído novo, seguindo o que o pacote descreve.
2. **Textos e prompts são dados:** o código os carrega de `regras/` (e, por cima, do que a
   equipe salvou no painel, decisão 23) e manda exatamente como estão, só trocando os marcadores (`{{nome}}`, valores do painel). Nunca reescreva, encurte
   ou copie um texto para dentro do código. Um texto fixo sai numa mensagem só; só a fala do
   modelo é dividida em bolhas. O modelo escolhe o texto pelo nome, nunca pelo conteúdo: as
   seis garantias estão em `docs/decisoes-da-equipe.md`, decisão 12. Faltou texto para um
   caso: pergunte, não escreva.
3. **Quando o pacote não responde, não invente:** pergunte ao Victor (e anote em
   `regras/implementacao/duvidas.md`).
4. **Hamilton é o único sistema compartilhado,** o de produção desde a construção (decisão 20);
   marcação de teste só com a terapeuta de teste. A Sofia tem banco próprio; paciente,
   terapeuta, horário, vínculo, pendência e cobrança vêm do Hamilton pela API.
5. **O Asaas só pelo Hamilton.** A Sofia nunca chama o Asaas.
6. **Sem testes automáticos** (pedido do Victor): ninguém escreve teste nem roda suíte de
   testes. A única verificação é a de tela (ver "Como trabalhar"); o teste de verdade é o
   Alan conversando com a Sofia depois da troca. Isto substitui, neste projeto, a regra de
   testes E2E das instruções gerais e as fases "pronto quando os testes passarem" do pacote.
7. **Commits direto na `main`**, sem branch. Nunca versionar o `.env`.
8. **A Sofia nova não fala com ninguém até a troca** (fim de semana, 19–20/12; decisões 13 e
   15). Asaas só no sandbox (decisão 16).
9. **LGPD:** nada de dado de paciente em log, commit ou print; CPF nunca pedido de outro jeito
   que o decidido (A7/A38); registros técnicos sem o texto das mensagens.

## Como trabalhar (decisão do Victor, 16/12)

- **O Claude da conversa orquestra:** divide o trabalho, distribui, junta e commita. Não
  escreve o grosso do código.
- **4 agentes construtores**, Opus 5.5 (`model: "opus"`) com esforço médio (`effort: "medium"`),
  em paralelo, cada um numa parte do negócio que não mexe nos arquivos dos outros (por
  exemplo: núcleo; fluxo de terapia; Hamilton, Asaas, WhatsApp e OpenAI; painel). Cada um
  recebe um briefing completo: o que ler em `regras/` e `docs/`, o que construir, onde, e o
  que é "pronto". Os construtores não commitam.
- **1 agente revisor**, também Opus 5.5 com esforço médio, revisa tudo o que os construtores
  entregam: confere contra `regras/` e `docs/decisoes-da-equipe.md`, procura bug, código
  sobrando e texto fixo alterado. Nada é commitado sem o ok dele.
- **Verificação de tela, só ela, feita pelo revisor:** sobe o app local (banco local, nunca o
  de produção), abre cada tela com o Playwright em desktop (1440px) e celular (390px), passa
  pelo fluxo principal, confere o console e mostra os prints ao Victor. Só dados fictícios.
- O orquestrador commita direto na `main` e faz push depois do ok do revisor, e mantém o
  `demandas.md` atualizado a cada passo.

## Telas (decisão do Victor, 16/12)

- **Muito mais bonitas que o painel da Sofia antiga.** Referência do gosto do Victor:
  `/home/paulo/Documentos/projetos/allos/front` (`index.html` e os prints em
  `.playwright-mcp/`). Dela vêm: as fontes Inter e Inter Tight, o respiro generoso entre os
  blocos, os cartões arredondados, os ícones de traço, as animações leves de entrada
  (desligadas com `prefers-reduced-motion`) e as cores em variáveis CSS.
- **Branco e laranja, sem preto:** fundo branco, sem tema escuro; laranja de destaque (o da
  referência, `#ff7a33`); texto em cinza-escuro quente, nunca preto.
- **Sem aprovação de protótipo** (decisão 28): a tela vale quando passa na verificação do
  revisor no Playwright, em desktop e celular.
