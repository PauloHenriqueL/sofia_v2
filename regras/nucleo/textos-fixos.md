# Sofia · núcleo · textos fixos

Os textos que qualquer fluxo usa. O formato é o mesmo dos textos de cada fluxo (ver `fluxos/terapia/textos-fixos.md`, "Como ler cada texto").

---

## 1. Retomada combinada

O mecanismo (quando sai o contato, o fim de semana, o horário) está na especificação do núcleo. O que vem depois do [Vamos retomar] é de cada fluxo e de cada etapa; quando o fluxo não define, a conversa volta à pergunta pendente, de onde a pessoa parou.

### `retomada.quando`

**Quando:** a pessoa pede para ser chamada depois sem dizer o dia (o prompt da etapa aciona o botão [Me chama depois]).
**Botões:** [Amanhã] [Semana que vem] [Mês que vem]

> Claro. Quando fica bom eu te chamar? Se tiver um dia certo, é só me dizer.

### `retomada.combinado`

**Quando:** depois da escolha do dia. {{quando}} já diz o dia certo: "amanhã", "na terça, dia 15", "no dia 11 de janeiro". Se a pessoa escrever algo que não é um dia ("quando cair o salário"), o modelo combina com ela.

> Combinado, te chamo {{quando}}.

### `retomada.chamada`

**Quando:** no dia combinado. **Modelo da Meta:** `retomada_combinada`.
**Botões:** [Vamos retomar] [Agora não]

> Oi, {{nome}}! Aqui é a Sofia, da Allos. Como combinamos, voltei pra gente continuar de onde parou. Vamos?

### `retomada.agora_nao`

**Quando:** depois de [Agora não].

> Tudo bem. Quando quiser, é só me chamar aqui, que eu respondo a qualquer hora. Se cuida!

---

## 2. Identificação

### `identificacao.abertura`

**Quando:** a primeira mensagem, quando a pessoa só cumprimentou. Texto copiado, palavra por palavra, do prompt da identificação ("A primeira mensagem"), a pedido do Victor (16/12).

> Oi! Aqui é a Sofia, assistente virtual da Allos. Como posso te ajudar?

### `identificacao.apresentacao`

**Quando:** a primeira resposta da Sofia é uma dúvida mandada à coordenadora (`mandar_duvida`): sai antes dela. São as palavras do prompt da identificação.

> Oi! Aqui é a Sofia, assistente virtual da Allos.

### `identificacao.opcoes`

**Quando:** a pessoa continua vaga depois da pergunta aberta da primeira mensagem (o prompt da identificação aciona `enviar_opcoes`). [Outro assunto] devolve a vez ao prompt da identificação, que pergunta o que é.
**Botões:** [Terapia] [Avaliação neuro] [Outro assunto]

> Posso te ajudar com terapia ou com avaliação neuropsicológica. O que você procura?

## 3. Crise

### `crise.pessoa` · a revisar na implementação

**Quando:** o modelo aciona `acionar_crise`, ou a mensagem bate na lista `SINAIS_CRISE`, em qualquer fluxo e em qualquer modo. A Sofia para o que estava fazendo, a coordenadora recebe o chamado com o motivo `crise` (sai a qualquer hora), e a conversa passa para ela. Uma bolha só, para os números chegarem junto com o aviso.

> Já estou chamando alguém da nossa equipe pra falar com você.
> Enquanto isso, o CVV atende a qualquer hora pelo 188, de graça e com sigilo. Se há risco de vida agora, liga pro SAMU, no 192. Se alguém está te ameaçando, liga pra polícia, no 190.

---

## 4. Chamado para a coordenadora

### `coordenadora.chamado` · a revisar na implementação

**Quando:** qualquer chamada à coordenadora, de qualquer fluxo: as do modelo (`chamar_coordenadora`) e as que o sistema abre. Com a janela com ela fechada, vai por **modelo da Meta** (`chamado_coordenadora`); aberta, vai direto, sem o cumprimento. Para ela, é sempre a mesma ação: abrir a conversa no painel. Que chamados passam a conversa para ela e quais só avisam está na especificação do núcleo (Passagem para a coordenadora).

No modelo, {{quem}} e {{motivo}} vão numa variável só, porque a Meta recusa duas variáveis lado a lado; a coordenadora lê o mesmo texto. {{quem}} é o nome completo da pessoa ou, sem ele, o primeiro nome ou o telefone; quando ela tem terapeuta, o nome dele vai entre parênteses, como em Maria Souza (Ana Lima). {{motivo}} é a frase do motivo: as do núcleo estão abaixo, e cada fluxo traz as dele.

> Oi, {{nome}}! Aqui é a Sofia, da Allos. {{quem}} {{motivo}}. A conversa está no painel.

| Motivo | {{motivo}} |
|---|---|
| `crise` (sai a qualquer hora) | escreveu algo que indica risco imediato e já recebeu o CVV, o SAMU e o 190: "{{trecho}}" |
| `pedido_humano` | pediu para falar com uma pessoa |
| `nao_e_paciente` | não procura atendimento: {{resumo}} |
| `duvida` (só avisa: a conversa segue com a Sofia) | tem uma dúvida: {{resumo}} |
| `duvida_sem_resposta` (o segundo aviso, 3 horas depois) | ainda espera a sua resposta: {{resumo}} |
| `pagamento_nao_aparece` | disse que pagou, e o pagamento não aparece no Asaas |
| `outro` | precisa de você: {{resumo}} |
| Áudio que não abriu (`audio.sem_transcricao`) | mandou um áudio que não deu para abrir |
| Arquivo (`anexo.recebido`) | mandou um arquivo |
| Falha da Sofia (`falha.ia`) | ficou sem resposta, porque a Sofia teve um problema |

O {{trecho}} é a mensagem que motivou a crise, numa linha só, cortada no tamanho que a Meta aceita. O {{resumo}} é o de uma linha que o modelo escreve, com a primeira letra em minúscula. Exemplo: "Maria Souza (Ana Lima) precisa de você: o terapeuta ainda não chamou para combinar a primeira sessão."

### `coordenadora.chamado_janela_aberta`

**Quando:** no lugar de `coordenadora.chamado`, quando a janela com a coordenadora está aberta ("vai direto, sem o cumprimento"). Sai só o cumprimento "Oi, {{nome}}!" (decisão do Claude, D-003, 16/12).

> Aqui é a Sofia, da Allos. {{quem}} {{motivo}}. A conversa está no painel.

### `coordenadora.chamado_modelo`

**Quando:** no lugar de `coordenadora.chamado`, quando a janela com a coordenadora está fechada (decisão A33). É o corpo aprovado na Meta (`docs/modelos-meta-conta.md`), que a Meta manda; aqui, ele serve para o simulador mostrar a mensagem. Mudar este texto não muda o da Meta. **Modelo da Meta:** `alerta_thaina`.

> Atenção: paciente {{quem}} precisa da sua atenção no painel da Sofia. Motivo: {{motivo}}. Acesse para responder.

---

## Dúvida para a coordenadora

A Sofia responde o que sabe; o que não sabe, manda para a coordenadora (`mandar_duvida`) e segue com a pessoa. A coordenadora responde pelo painel, sem assumir a conversa. Aprovado pela Thainá em 28/12.

### `duvida.encaminhada`

**Quando:** a Sofia mandou a dúvida para a coordenadora. [Continuar o cadastro]: a Sofia segue de onde a conversa parou. [Esperar a resposta]: `duvida.esperar`.
**Botões:** [Continuar o cadastro] [Esperar a resposta]

> Pra te responder certinho, vou mandar essa dúvida pra coordenadora da clínica, e assim que possível ela te responde por aqui. Quer continuar o seu cadastro enquanto isso ou prefere esperar a resposta dela?

### `duvida.esperar`

**Quando:** depois de [Esperar a resposta]. Quando a coordenadora responde, a Sofia retoma de onde parou.

> Combinado. Assim que ela responder, a gente continua.

### `duvida.resposta`

**Quando:** a coordenadora respondeu pelo painel. {{resposta}} é o que ela escreveu, sem mudança. Com a janela de 24 h fechada, sai o modelo `inicio_contato_allos`, e este texto vai quando a pessoa escrever.

> *Resposta da coordenadora da clínica:*
>
> {{resposta}}

### `duvida.ainda_espera`

**Quando:** no lugar de `lembrete.geral`, 23 horas depois da última mensagem da pessoa (entre 22h e 6h, às 18h), se a conversa está parada na dúvida e a coordenadora ainda não respondeu.
**Botões:** [Continuar o cadastro] [Esperar a resposta]

> Oi, {{nome}}! A coordenadora ainda não respondeu a sua dúvida, e eu não esqueci de você. Quer continuar o seu cadastro enquanto isso ou prefere esperar mais um pouco?

---

## 5. Lembrete das primeiras etapas

### `lembrete.geral` · a revisar na implementação

**Quando:** a pessoa parou de responder na identificação, ou numa das primeiras etapas de um fluxo que não tem lembrete próprio. Um só, 23 horas depois da última mensagem dela; entre 22h e 6h, às 18h. Dentro da janela de 24 h, sem modelo da Meta.

É o lembrete geral da Sofia de hoje, sem o "Você ainda tem interesse?" e sem os botões dele ([Sim, quero] [Agora não]): em seguida, sai de novo a pergunta em que ela parou, com os botões dela. Sem o nome, "Oi!".

> Oi, {{nome}}! A gente começou a conversar e acabou ficando pelo caminho.

### `lembrete.geral_sem_nome` · a revisar na implementação

**Quando:** Versão de `lembrete.geral` quando não há o nome da pessoa, escrita por extenso a partir da regra do pacote.

> Oi! A gente começou a conversar e acabou ficando pelo caminho.

---

## 6. Comprovante de pagamento

### `comprovante.em_conferencia`

**Quando:** com cobrança aberta no Asaas, a pessoa manda um comprovante ou diz "já paguei", e o pagamento não aparece. A conversa não para: na venda, segue para os dados. Para quem já é paciente (Pix do mês), o texto sai sem a última frase.

> O seu pagamento ainda não apareceu por aqui. Se não aparecer, a coordenadora da clínica confere e fala com você. Enquanto isso, vamos seguindo.

### `comprovante.em_conferencia_paciente`

**Quando:** Versão de `comprovante.em_conferencia` para quem já é paciente (Pix do mês), escrita por extenso a partir da regra do pacote.

> O seu pagamento ainda não apareceu por aqui. Se não aparecer, a coordenadora da clínica confere e fala com você.

---

## 7. Textos da Sofia de hoje que ficam, reescritos

Reescritos na voz nova, e não copiados. O que cada um faz no sistema continua como hoje, menos onde a especificação do núcleo diz outra coisa.

### `audio.sem_transcricao` · a revisar na implementação

**Quando:** o áudio não pôde ser transcrito. Vai para a coordenadora, como hoje.

> Não consegui abrir o seu áudio. Vou chamar a coordenadora da clínica, que escuta e fala com você por aqui mesmo.

### `anexo.recebido` · a revisar na implementação

**Quando:** a pessoa manda imagem ou documento que não é comprovante de uma cobrança aberta. Vai para a coordenadora. O de hoje chamava a coordenadora para todo arquivo, inclusive comprovante; este não.

> Recebi o seu arquivo. Vou chamar a coordenadora da clínica, que dá uma olhada e fala com você por aqui mesmo.

### `mensagem.sem_texto` · a revisar na implementação

**Quando:** mensagem que não é texto, áudio, imagem nem documento (figurinha, localização, contato). Reação a uma mensagem não tem resposta. O de hoje dizia que a Sofia só lê texto, e ela lê áudio.

> Por aqui eu leio texto e áudio. Pode me escrever ou mandar um áudio?

### `falha.ia` · a revisar na implementação

**Quando:** o modelo não respondeu. A conversa vai para a coordenadora, como hoje. Para quem é da equipe, a segunda versão.

> Tive um problema aqui pra te responder. Vou chamar a coordenadora da clínica, que fala com você por aqui mesmo.

### `falha.ia_equipe` · a revisar na implementação

**Quando:** Versão de `falha.ia` para quem é da equipe. Versão já escrita no pacote, agora com nome próprio.

> Tive um problema aqui pra te responder. Passei a sua mensagem para a coordenadora da clínica.

### `conversa.na_coordenadora` · a revisar na implementação

**Quando:** a pessoa escreve depois que a conversa passou para a coordenadora e antes de ela escrever. Uma vez só; daí em diante, as mensagens só chegam ao painel.

> A sua mensagem chegou pra coordenadora da clínica. Ela fala com você por aqui mesmo.

### `conversa.na_coordenadora_neuro` · a revisar na implementação

**Quando:** Versão de `conversa.na_coordenadora` para quem foi passado à coordenadora da neuropsicologia (`neuro_reuniao` ou `neuro_voltou`). Escrita pelo Claude em 23/12, a revisar.

> A sua mensagem chegou pra coordenadora da neuropsicologia. Ela fala com você por aqui mesmo.

### `conversa.sofia_de_volta` · a revisar na implementação

**Quando:** a primeira resposta da Sofia depois que a coordenadora devolve a conversa no painel, ou fecha o chamado no Hamilton, na frente da resposta do modelo, para a pessoa saber que quem fala agora não é mais uma pessoa da equipe.

> Aqui é a Sofia de novo, a assistente virtual da Allos.

### `agenda.resposta_botao` · a revisar na implementação

**Quando:** o terapeuta toca num botão dos lembretes de agenda, que a Sofia não lê. Vale só para esses lembretes: os modelos novos da equipe têm botões que ela lê.

> Não consigo ler o botão desse lembrete. Se precisar de alguma coisa, é só me escrever.

### `reconhecimento.retomada` · a revisar na implementação

**Quando:** a pessoa volta a escrever depois de um tempo, e o sistema a reconhece por uma ficha só no Hamilton. A Sofia retoma direto, pelo nome da ficha, sem perguntar se é ela: o nome de quem tem este número na ficha, que é o paciente ou, quando o número é do responsável ou de quem marcou, essa pessoa; sem esse nome, "Oi!". Vai na frente da resposta do modelo, que não cumprimenta de novo.

> Oi, {{nome}}! Aqui é a Sofia, da Allos.

### `reconhecimento.retomada_sem_nome` · a revisar na implementação

**Quando:** Versão de `reconhecimento.retomada` quando a ficha não tem o nome de quem tem este número, escrita por extenso a partir da regra do pacote.

> Oi! Aqui é a Sofia, da Allos.

### `reconhecimento.qual_atendimento` · a revisar na implementação

**Quando:** o número tem mais de uma ficha no Hamilton. A pergunta é sobre o atendimento, e não sobre quem escreve, porque o número pode ser de quem cuida de duas pessoas em terapia (uma mãe com dois filhos, por exemplo). [Outro assunto] segue como com qualquer pessoa nova.
**Botões:** o primeiro nome de cada ficha e [Outro assunto]; com mais de duas fichas, vira lista.

> Oi! Aqui é a Sofia, da Allos. Vi que este número está ligado a mais de uma pessoa. É sobre o atendimento de quem?
