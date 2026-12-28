# Sofia · núcleo · especificação

O núcleo é a parte da Sofia que todo fluxo usa. Ele recebe a mensagem, reconhece quem escreve, descobre o que a pessoa procura, guarda o estado da conversa e monta cada chamada ao modelo. Também oferece os mecanismos que os fluxos usam: textos fixos, lembretes e retomadas, pendências da equipe, chamada da coordenadora, crise, Asaas, modelos da Meta, eventos do funil, painel e laboratório. O que cada serviço faz com a pessoa fica no fluxo dele (`fluxos/terapia/`, `fluxos/neuro/`).

Cada item que mexe no sistema de hoje começa com uma marca:

- **Novo:** não existe hoje.
- **Muda:** existe e muda.
- **Sai:** deixa de existir.
- **Fica:** continua como está no código de hoje. Vale para comportamento técnico; texto e regra de conversa que ficam estão escritos aqui.
- **Conferir:** a equipe levanta a informação antes de implementar.

Nomes de ferramentas, campos e modelos de mensagem são provisórios.

**Nada é herdado sem estar escrito.** O roteiro de hoje (`roteiro.txt`), a base de conhecimento, as notas de sistema e os resultados de ferramenta não são fonte de nada na Sofia nova. Eles têm números e regras que a refação mudou ou que já estavam errados, como "Menos de 5% passam na primeira tentativa", "menos de R$ 50 por sessão", "100% online" e "a primeira sessão é gratuita". O que a Sofia afirma sobre a Allos sai dos Fatos (`fatos-da-allos.md`). O que ela faz sai desta especificação, da especificação de cada fluxo, dos prompts e dos textos fixos.

---

## 1. Fluxos acopláveis

A arquitetura precisa permitir acoplar fluxos novos com facilidade. Fluxo é um caminho com regras próprias. Hoje são três: dois serviços da Allos, terapia e avaliação neuropsicológica, e o atendimento por parceiros (prefeituras e empresas que pagam o atendimento de quem tem vínculo com elas), que tem pipeline próprio para cada parceiro novo ser só uma ficha. As partes de um serviço ficam dentro do fluxo dele e não viram fluxos. Na terapia, as partes são venda, paciente em atendimento, equipe, acompanhamento e mensalidades. Se fossem fluxos, a cobrança da terapia se confundiria com a de alunos da pós, e o acompanhamento com o da venda de supervisão.

**O que fica no núcleo e o que fica no fluxo.** Mecanismo fica no núcleo, com nome neutro: o link de pagamento do Asaas, o envio de modelo da Meta, as pendências, a retomada combinada, os lembretes. Regra de negócio fica no fluxo: quanto custa, quando cobrar, que pendência abrir, o que dizer. Um fluxo usa os mecanismos do núcleo e nunca mexe em outro fluxo.

**A ficha.** Cada fluxo tem uma ficha (`fluxos/<nome>/ficha.md`) com o que o núcleo precisa saber dele:

1. **Para quê.**
2. **Entra:** quando a conversa entra no fluxo (o que a pessoa pede, link de captação, botão de outro fluxo). O prompt da identificação lê isso para rotear.
3. **Etapas:** a sequência, com o tipo de cada uma (prompt, texto fixo, código) e o que faz cada uma avançar.
4. **Prompts e textos fixos** do fluxo.
5. **Ferramentas** que o modelo do fluxo pode chamar, e os **motivos de chamada da coordenadora** que o fluxo acrescenta.
6. **Estado:** os campos que o fluxo acrescenta ao estado da conversa.
7. **Painel:** o que a equipe configura.
8. **Contatos ativos:** quando a Sofia pode puxar conversa nesse fluxo, e com que modelo da Meta.
9. **Eventos** do funil que o fluxo grava.
10. **Pendências** que o fluxo abre, com quem responde, prazo e próximo nível.
11. **Sai:** para onde a conversa vai quando o fluxo termina ou a pessoa pede outra coisa.

**De um fluxo para outro.** A pessoa pode passar de um fluxo para outro (quem procurava avaliação e pede terapia, por exemplo), e o que já se sabe dela vai junto, pelo estado da conversa. A passagem segue a entrada da ficha do fluxo de destino.

**Fluxos independentes.** Um fluxo novo não muda os que já existem, a não ser com aprovação explícita. Ele pode usar etapas de outro, como estão, quando a ficha dele diz quais; tudo o que muda para ele (um texto em outra versão, um passo a mais, uma regra diferente) fica escrito nele, e não no fluxo dono da etapa, que não sabe de quem o usa. Na implementação, vale o mesmo: as diferenças entram pelo fluxo que usa, e não como caso especial dentro do dono. O de parceiros usa as etapas da terapia a partir da descoberta, e todas as diferenças estão no fluxo de parceiros.

**Para acoplar um fluxo novo:** escrever a ficha, o prompt e os textos fixos dele; configurar no painel o que a ficha pede; acrescentar as personas dele no laboratório. O roteador e o painel acham o fluxo pela ficha, sem mexer nos outros. A neuro é o exemplo: um fluxo curto, com um prompt, um texto fixo e uma saída para a coordenadora.

---

## 2. Como uma mensagem anda

### 2.1 Chegada · código

Grava a mensagem, junta mensagens seguidas, passa pelos portões de hoje (terapeuta, conversa com a equipe, áudio e anexo, crise, trava contra robô) e consulta o Hamilton (reconhecimento). Decide o modo: venda (pessoa nova, ou que parou no meio e retoma pelo estado), paciente (em atendimento) ou equipe.

### 2.2 Reconhecimento

- **Muda · Reconhecimento.** A consulta ao Hamilton fica e passa a separar: paciente em atendimento, ex-paciente, quem começou a venda e parou (retoma pelo estado), terapeuta e supervisor. A Sofia retoma direto, chamando a pessoa pelo nome da ficha (o de quem tem aquele número: o paciente ou, se o número é do responsável ou de quem marcou, essa pessoa), sem a confirmação de hoje ("Você é a Ana, que está em atendimento?"). Quando o número tem mais de uma ficha, ela pergunta de qual atendimento se trata (a revisar na implementação), porque o número pode ser de quem cuida de duas pessoas em terapia (`reconhecimento.qual_atendimento`); a resposta escrita a essa pergunta é lida pelo prompt da identificação. Se a conversa é sobre outro assunto, ou quem escreve é outra pessoa, ela segue como com qualquer pessoa nova. Proteger do caso de alguém mexendo no celular da pessoa não compensa a fricção.
- **Fica · Fichas pelo telefone** no Hamilton.

### 2.3 Identificação e roteamento · prompt curto

O que a pessoa procura; o nome, a idade e para quem é, só se ela disser (decisão 40). O prompt da identificação conhece a entrada de cada fluxo, pela ficha, e manda a conversa para o fluxo certo. Cada fluxo pode pedir uma pergunta a mais aqui; a neuro pede o nome. Desvios:

- **Avaliação neuropsicológica:** fluxo da neuro.
- **Terapia:** fluxo de terapia.
- **Parceiro:** quem chega pelo link de um parceiro, ou fala dele, vai para o fluxo de parceiros. A Sofia nunca puxa o assunto.
- **Quem não procura atendimento** (estágio e formação, parceria, fornecedor, imprensa): a Sofia responde em uma frase o que souber pelos Fatos (a seleção nos fatos 7 a 9, nunca no texto de hoje) e leva a pessoa ao lugar certo de cada pedido, que a equipe configura no painel: um link, um contato ou a coordenadora. Sem outro destino configurado, chama a coordenadora (`nao_e_paciente`). Esses pedidos não entram em fluxo nenhum, a não ser que a pessoa também procure um serviço. A equipe detalha os destinos depois.

### 2.4 Como cada chamada ao modelo é montada

Prompt de voz (igual em todas as etapas de todos os fluxos) + voz do fluxo (o bloco que o fluxo acrescenta, quando tem) + prompt da etapa + Fatos da Allos (só a seção "Fatos", sem os valores) + resumo do estado da conversa + mensagens recentes. Nas objeções da terapia, entram também os argumentos disponíveis. Toda chamada leva também as ferramentas gerais do núcleo, que o prompt de voz usa em qualquer etapa: `acionar_crise`, `chamar_coordenadora` (com `pedido_humano`, no mínimo) e `registrar_pedido_dados`. Nas etapas da venda de cada fluxo, também `programar_retomada` e `mudar_caminho` com `outro_servico`, para quem passa a procurar outro serviço (de terapia para avaliação neuropsicológica, ou o contrário). As ferramentas só devolvem resultado; o que a Sofia faz em seguida está no prompt da etapa. Hoje, um prompt de 22,5 mil tokens vai inteiro em toda mensagem, e parte das instruções mora nos resultados das ferramentas e nas notas de sistema.

Nos arquivos de prompt, o título (a primeira linha, com #) é para quem lê o arquivo; o resto vai para o modelo como está. Um link que o prompt precisa dar à pessoa entra por marcador e é trocado pelo valor do painel na montagem da chamada (no prompt de voz, `{{link_detalhes}}`).

**Texto fixo e modelo.** Texto fixo onde o caminho é previsível: pitch, pergunta com botão, dado num formato (data, nota). Tudo o que a pessoa digita é lido pelo modelo da etapa. Se é a resposta que a pergunta pediu, segue o texto fixo; se é outra coisa (dúvida, pedido, relato), o modelo responde, com o prompt de voz e o da etapa, e o fluxo retoma. Depois de um relato de problema, quem responde é sempre o modelo, nunca um texto fixo.

---

## 3. Mecanismos

- **Novo · Máquina de etapas.** O código guarda em que fluxo e em que etapa cada conversa está e só avança com um evento: toque em botão, chamada de ferramenta, pagamento confirmado (ou comprovante em conferência), resposta da equipe. Substitui a escolha de modo de hoje e a etapa deduzida por expressões no texto (`etapa.py`).
- **Novo · Estado da conversa.** Um registro por conversa, que o modelo recebe a cada turno como um resumo curto: nome, idade, para quem é, fluxo, etapa, notas, pendências e os campos que cada fluxo acrescenta (os da terapia estão na especificação dela). Resolve a memória curta de hoje (20 mensagens, com `dados_coletados` fora do prompt) e permite retomar uma conversa dias depois do ponto em que parou.
- **Muda · Montagem do prompt.** Como em "Como cada chamada ao modelo é montada", acima.
- **Novo · Textos fixos em arquivo,** um do núcleo e um por fluxo, cada texto com um nome estável e com marcadores do painel para preços, links e prazos. Hoje os textos fixos estão espalhados por vários módulos (`webhook.py`, `escalation.py`, `encaminhamento.py`, `seguimento.py` e outros).
- **Novo · Eventos do funil.** Um registro a cada mudança de etapa, com data, origem e fluxo, mais o que cada fluxo acrescenta (na terapia: clínica, faixa, objeção e argumento). Alimentam o painel e a análise semanal, e começam no primeiro dia.
- **Muda · Lembrete a quem parou de responder** (hoje `seguimento.py`, com [Sim, quero] [Agora não]). Cada etapa tem um lembrete só, que repete a pergunta em que a pessoa parou. Ele sai 23 horas depois da última mensagem dela, perto do fim da janela de 24 h; se esse horário cair entre 22h e 6h, às 18h, que é o horário com melhor resposta nos dados de consumidor. Sai dentro da janela, sem modelo da Meta. Os textos são de cada etapa. A decisão da terapia tem duas retomadas, descritas no fluxo. As primeiras etapas que não têm lembrete próprio (a identificação e as do começo de cada fluxo) usam `lembrete.geral`, a partir do lembrete geral de hoje, reescrito.

  **Quando o lembrete não sai** (a revisar na implementação): o lembrete de etapa, e as retomadas da decisão, não saem quando a conversa está com a coordenadora, quando há retomada combinada marcada, quando a pessoa disse que não vai seguir ou quando a etapa não tem pergunta pendente (quem pediu informação de estágio e recebeu o link, por exemplo). Sem lembrete, a pendência que viria depois dele também não abre.
- **Fica · Retomada combinada** (`programar_retomada`), agora com modelo próprio (`retomada_combinada`). Existe em toda etapa em que a pessoa pode pedir para ser chamada depois. Serve também quando o fluxo combina com a pessoa a data de chamá-la (na terapia, quem só pode começar mais adiante). Quando sai o contato:
  - Amanhã: o dia seguinte.
  - Semana que vem: o mesmo dia da semana, sete dias depois.
  - Mês que vem: dia 10 do mês seguinte, quando o salário costuma já ter caído.
  - Dia escrito pela pessoa: esse dia.
  - Fim de semana: só quando é o dia que a própria pessoa escreveu; quando a Sofia escolhe o dia, passa para a segunda-feira.
  - No mesmo horário em que a pessoa respondeu. Se ele cair fora das 9h às 21h, horário dos modelos da Meta, às 18h.

  No dia, [Vamos retomar] volta à pergunta pendente da etapa, de onde a pessoa parou, a não ser que o fluxo diga outra coisa. Se a pessoa escrever algo que não é um dia, o modelo combina com ela.
- **Novo · Pendências da equipe.** Um mecanismo só para tudo o que a equipe precisa responder: o que é, quem responde, prazo, próximo nível e o que resolve. Toda mensagem de WhatsApp que pede uma ação à equipe cria uma pendência no Hamilton. Quando a própria resposta resolve (a confirmação da sessão, o pagamento que cai), o sistema fecha a pendência sozinho. Quando a ação acontece fora da conversa (chamar o paciente, resolver um caso), quem resolveu marca no Hamilton ou conta para a Sofia, que atualiza o Hamilton; a resposta da Sofia ao botão lembra dos dois caminhos. No sistema completo, os dois caminhos existem; se o MVP começa só pelo Hamilton, é decisão de implementação da equipe. Cada fluxo abre as pendências dele, declaradas na ficha; o núcleo abre as dos pedidos sobre dados (ver, corrigir, apagar), para o encarregado, pela ferramenta `registrar_pedido_dados`, que vale em qualquer fluxo. Quando o pedido é apagar o que a pessoa contou na conversa (a descoberta, por exemplo), o código para na hora de mandar isso ao modelo; o apagamento segue o pedido. O chamado para a coordenadora já é, ele mesmo, uma pendência. Reaproveita o módulo dos lembretes de agenda (`lembretes_terapeutas.py`), que já fala com os terapeutas por este número.
- **Muda · Passagem para a coordenadora.** `escalar_para_thaina` vira `chamar_coordenadora`, com menos motivos. Do núcleo: `pedido_humano`, `nao_e_paciente` (quem não procura atendimento, sem outro destino configurado), `pagamento_nao_aparece` (anexo e comprovante, abaixo) e `outro`. Cada fluxo acrescenta os seus: a terapia, `devolucao`, `risco` e `problema`; a neuro, `neuro_reuniao`. Saem `preco` e `gratuidade` (as faixas resolvem), `prefeitura` (vira o fluxo de parceiros) e `ja_paciente` (modo paciente); `crise` fica como motivo do chamado que a ferramenta `acionar_crise` abre. A coordenadora recebe o chamado (`coordenadora.chamado`) com o resumo do estado e abre a conversa no painel. **Quem fica com a conversa** (a revisar na implementação): os chamados que a Sofia abre falando com a pessoa passam a conversa para a coordenadora, e a Sofia para de responder (`conversa.na_coordenadora`, uma vez) até a conversa voltar (abaixo): `pedido_humano`, `nao_e_paciente`, `outro`, os motivos de cada fluxo, a crise, o horário que não bate em três buscas e, como hoje, o áudio que não abriu, o arquivo e a falha da Sofia. Os outros só avisam, e a Sofia segue com a pessoa: `pagamento_nao_aparece`, a troca de terapeuta, o terapeuta que não pode atender, quem pagou e não terminou, a primeira sessão não resolvida e o problema contado num contato de acompanhamento (na terapia, motivo `problema`). No modo equipe, nenhum chamado passa a conversa. Enquanto a conversa está com a coordenadora, a Sofia não manda texto de etapa. A conversa volta para a Sofia quando a coordenadora a devolve no painel ou fecha o chamado no Hamilton. **A dúvida** que a Sofia não sabe responder não passa a conversa (decisão 46, 28/12): `mandar_duvida` avisa a coordenadora, e a pessoa escolhe entre continuar o cadastro e esperar a resposta, que a coordenadora dá pelo painel.
- **Muda · Crise.** Só risco imediato, iminente e significativo, de quem escreve ou de outra pessoa de quem ela fala (quem vai ser atendido, por exemplo). A ferramenta `acionar_crise` substitui a escalada com motivo `crise`, em qualquer fluxo e em qualquer modo, e uma mensagem que bate na lista `SINAIS_CRISE`, que fica, tem o mesmo efeito. A Sofia para o que estava fazendo; a pessoa recebe a mensagem fixa (`crise.pessoa`), com o CVV (188), o SAMU (192) e a polícia (190); a coordenadora recebe o chamado com o motivo `crise`, que sai a qualquer hora, como hoje; e a conversa passa para ela, como nos outros chamados que passam a conversa, até ela devolver. O que mais a crise pode ter (avisar também um terapeuta livre, um segundo alerta, um plantão) fica para depois do MVP, se a equipe quiser.
- **Muda · Anexo e comprovante.** Hoje, todo arquivo vai para a coordenadora (`ANEXO_RECEBIDO`), inclusive o comprovante de Pix, que na Sofia nova ela deixa de conferir. Agora, com cobrança aberta no Asaas, um comprovante mandado na conversa, ou um "já paguei", leva a Sofia a conferir o pagamento no Asaas (`conferir_pagamento`). Se caiu, ela confirma e segue a conversa. Se não caiu, a conversa não trava: a Sofia diz que o pagamento ainda não apareceu, que, se não aparecer, a coordenadora confere e fala com a pessoa, e segue (`comprovante.em_conferencia`); na venda, segue para os dados e o horário. O código confere de novo 15 minutos depois: o Pix cai em segundos, então quem pagou pelo link já aparece. Se ainda não tiver caído, abre a pendência da coordenadora com o arquivo (`pagamento_nao_aparece`), com prazo antes da primeira sessão (para quem já é paciente, antes do aviso de mensalidade em aberto, 7 dias depois do vencimento): é o caso de quem pagou fora do link, na chave antiga, por exemplo. Se ela achar o pagamento, registra o recebimento no Asaas (**Conferir:** como registrar no Asaas um pagamento feito por fora); se não achar, fala com a pessoa antes da primeira sessão e avisa o terapeuta. Enquanto o pagamento está em conferência, os textos não dizem que ele foi recebido. Sem cobrança aberta, ou quando o arquivo não é comprovante, ele vai para a coordenadora. Vale também para quem já é paciente e manda o comprovante do Pix do mês, como fazia na cobrança de hoje. **Conferir:** se o modelo recebe a imagem; sem isso, com cobrança aberta, todo arquivo é tratado como possível comprovante.
- **Muda · Fuso.** Toda data e hora em horário de Brasília. Hoje a data do prompt usa o relógio do servidor, sem fuso, e entre 21h e meia-noite pode virar o dia seguinte.
- **Novo · Horário de envio.** Mensagem que a Sofia inicia por modelo da Meta, para paciente ou equipe, só sai entre 9h e 21h (painel), menos as de crise e o chamado de paciente em risco contado pela equipe (`risco`).
- **Conferir · Modelo de IA.** Qual está hoje no Render. Com o prompt muito menor, o custo por mensagem cai, e vale testar no laboratório um modelo mais forte nas etapas de conversa (na terapia, descoberta e objeções).
- **Muda · Laboratório.** Cada fluxo traz as personas dele (as da terapia estão na especificação dela). Valem para todos: personas por jeito de escrever (curto, longo, formal, com humor); uma grade com piso de qualidade em qualquer persona, que também pega o excesso de ressalva (a Sofia enfraquecendo uma frase verdadeira por medo de uma leitura improvável); personas para cada caminho que vem da Sofia de hoje (estágio, neuro, prefeitura e outros parceiros, áudio, anexo e comprovante, comprovante de um pagamento que não aparece, criança, quem só pode começar mais tarde antes e depois de pagar, número já cadastrado, deficiência contada pela pessoa), com uma conferência de que nada do roteiro de hoje vaza: "Menos de 5%", "menos de R$ 50", "100% online", "primeira sessão gratuita", "nada é cobrado antes". Testes automáticos para as transições de etapa e as garantias novas. O laboratório não usa conversas reais.
- **Muda · `docs/DECISOES.md`** recebe as decisões desta refação (`registro/decisoes.md`). O rascunho de `prompt-fora-de-uso/catalogo/` vai para o histórico.
- **Fica:** divisão da fala do modelo em bolhas pela linha em branco (o prompt de voz conta com isso); junção de mensagens (~5 s), trava contra robô, transcrição de áudio, checagem da OpenAI de 30 em 30 min, conversa assumida pela coordenadora no painel (com a Sofia se reapresentando ao voltar), retomada combinada e pedido de férias dos terapeutas.
- **Sai · Revisor.** Não era uma checagem ética nem clínica. Depois de cada fala do acolhimento, quando "revisar respostas" estava ligado, uma segunda chamada ao modelo (temperatura 0, até 12 s) procurava cinco problemas e reescrevia a fala: dizer que fez algo sem ter feito; dizer que não consegue algo que consegue; chamar a pessoa por um nome que não é o dela; repetir o que já disse; passar do tamanho. Na arquitetura nova, esses erros são evitados na origem. A análise semanal da terapia lê uma amostra das falas da Sofia contra as regras dos prompts, depois e por amostra.
- **Sai · Leituras em segundo plano:** anotação, cadastro abandonado e critérios do encaminhamento. O que elas extraíam passa a ser registrado na hora, pelas ferramentas de cada etapa. Fica o reconhecimento.

---

## 4. O que o código garante

- **Fica:** "vou chamar a coordenadora" sem a ferramenta vira passagem de verdade; crise responde na hora; áudio sem transcrição, imagem e documento vão para a equipe, menos o comprovante de pagamento com cobrança aberta, que a Sofia confere no Asaas; o nome da coordenadora não chega ao paciente; JSON, marcadores e lixo de formatação não saem; conversa com outro robô é travada.
- **Muda:** vocativo com nome errado é cortado sempre (hoje só com o revisor ligado); os dados não dependem de o modelo lembrar (hoje pelas leituras, agora pelo estado); a origem não é mais escolhida pelo modelo (vem do link ou de lista), e a troca de origem inventada por "Não sei" perde o objeto.
- **Sai:** pedir nome, nascimento e horários antes de passar para a coordenadora: ela passa a ver o resumo do estado, e horário não se pergunta mais.
- **Novo:**
  - preço só sai por texto fixo: a versão dos Fatos que vai ao modelo não traz os valores (diz "o valor da mensagem de preço"), e uma checagem de saída barra valor em reais escrito pelo modelo: barrada a resposta, o modelo a refaz, sem o valor (a revisar na implementação);
  - com o paciente, a Sofia só inicia contato nos momentos que cada fluxo declara na ficha, sempre no horário de envio;
  - datas e horas no fuso de São Paulo, em tudo (prazos, "amanhã, às 21h", "a partir de 17/12", janela das 9h às 21h, 60 dias): o código de hoje usa o relógio do servidor, que pode estar em UTC e virar o dia às 21h de Brasília;
  - nenhum nome de pessoa da equipe nos prompts nem nos textos para paciente: a coordenadora é "a coordenadora da clínica", e a de neuropsicologia, "a diretora de neuropsicologia" (há teste para isso hoje). A exceção é o nome do terapeuta da própria pessoa, que entra por marcador nos textos do horário e do pós-sessão.

---

## 5. Prompts e textos do núcleo

- **Novo · Prompt de voz** (`prompts/voz.md`): igual em todas as etapas de todos os fluxos. Junta as regras de escrita da Sofia de hoje que corrigiram erros reais, os cinco erros que o revisor pegava (agora evitados na origem) e o que a refação decidiu sobre o jeito de conversar.
- **Novo · Prompt da identificação** (`prompts/identificacao.md`).
- **Novo · Fatos da Allos** (`fatos-da-allos.md`). Fonte única do que a Sofia pode afirmar sobre a Allos: os textos fixos e os prompts usam esses fatos e não os reescrevem, e um fato que muda muda ali primeiro. Substitui `sofia-base-conhecimento.md`, com o que ela tem e continua verdade, e acrescenta a seleção e a entrada na equipe. Só entra o que vale para qualquer pessoa, em qualquer momento, sem depender do que a Sofia faz; faixas, parceiros, contatos, aviso de IA e pedidos ficam nas especificações e nos prompts, e o que acontece dentro da sessão não entra. Cada fato tem fonte e data, e o preço vai só por marcador.
- **Novo · Textos fixos do núcleo** (`textos-fixos.md`).
- **Muda · Textos fixos de hoje.** Os de áudio, anexo, mensagem sem texto, falha da IA e conversa com a equipe são reescritos na voz nova, e não copiados: o de mensagem sem texto diz hoje que a Sofia só lê texto (ela lê áudio), e o de anexo chama a coordenadora para todo arquivo, inclusive comprovante de pagamento.
- **Sai:** `roteiro.txt`; `revisao.txt`; os prompts escritos no código das leituras que saem; as instruções de comportamento nos resultados de ferramenta (`instrucao`, `orientacao`) e nas notas de sistema. Os prompts de hoje que são da terapia saem pela especificação da terapia.

---

## 6. Hamilton

O que o núcleo lê e escreve. O resto é de cada fluxo.

- **Fica · Fichas pelo telefone** (reconhecimento).
- **Novo · Contatos da equipe:** WhatsApp de terapeutas, supervisores e coordenadora, e quem supervisiona cada terapeuta.
- **Novo · Pendências da equipe:** cada mensagem que pede ação à equipe vira uma pendência no Hamilton, com quem responde, prazo e nível. Ela é resolvida no próprio Hamilton ou pela conversa com a Sofia, que atualiza o Hamilton.
- **Muda · Captações:** cada parceiro tem a sua captação, com o link reconhecido pelo código; o que vale para o parceiro está na ficha dele (fluxo de parceiros).
- **Conferir:** se o Hamilton tem API para tudo isso, ou o que falta construir; se supervisores e números de WhatsApp estão cadastrados.

---

## 7. WhatsApp e Meta

Pela API oficial do WhatsApp, a Sofia só pode puxar conversa, ou voltar a escrever depois de 24 h sem resposta da pessoa, com textos aprovados antes pela Meta: os modelos. Depois que a pessoa responde, a Sofia escreve o que quiser por 24 h. Os lembretes de cada etapa saem antes de a janela fechar. A pessoa pode responder depois que ela fecha: a resposta dela abre uma janela nova. O modelo da Sofia, sozinho, não abre.

- **Mensagens à equipe por modelo.** Modelo da Meta só quando a Sofia precisa puxar conversa fora da janela de 24 h e o assunto não pode esperar outro canal (Hamilton, painel, a coordenadora) nem ir junto com outro modelo. Cada um é específico, já com o conteúdo e os botões, porque modelo genérico, que só abre a janela, a Meta trata como venda (marketing) e cobra muito mais. O mesmo modelo serve para terapeuta, supervisor ou coordenadora; para supervisor e coordenadora, o paciente vem sempre com o nome do terapeuta, entre parênteses quando o texto não o cita, como em Maria Souza (Ana Lima). Se a janela com a pessoa já estiver aberta, a mensagem vai direto, sem modelo. Do núcleo é um, o chamado para a coordenadora (`coordenadora.chamado`), que também leva a crise. Os de cada fluxo estão na especificação dele.
- **Novo · Modelo da retomada combinada:** `retomada_combinada` (`retomada.chamada`).
- **Muda · Modelos de hoje.** Ficam os dos lembretes de agenda dos terapeutas. A resposta de hoje aos botões deles ("Por aqui eu só consigo ler mensagem de texto...") vale só para esses lembretes e é reescrita (`agenda.resposta_botao`): os modelos novos da equipe têm botões que a Sofia lê. Sai `convite_pesquisa_allos`. Fica `inicio_contato_allos` (hoje descrito como "Retorno de um contato que a pessoa pediu"), que a coordenadora usa para voltar a falar com o paciente fora da janela de 24 h: estorno feito, horário encontrado, encontro da neuro, pagamento conferido. **Conferir:** a categoria dele na Meta (é genérico e pode cair em marketing) e, mais adiante, se vale trocá-lo por modelos específicos.
- **Novo · Mensagem de lista** (até 10 opções), para a nota de 1 a 10 e para a pergunta das indicações no contato dos 60 dias. Se o código de envio ainda não tiver, precisa ganhar; os botões já existem.
- **Novo · Variáveis dos modelos** (a revisar na implementação). A Meta recusa variável com quebra de linha, tabulação ou mais de quatro espaços seguidos, e o modelo não sai: o código troca quebra de linha e tabulação por espaço, junta espaços e corta no tamanho máximo, em toda variável (o chamado de crise leva o trecho da pessoa, que costuma vir em várias linhas). Nenhum modelo começa ou termina com variável, e duas variáveis nunca ficam lado a lado: no chamado para a coordenadora, {{quem}} e {{motivo}} vão numa variável só, sem mudar o texto. Nos modelos para paciente, {{nome}} é o primeiro nome de quem conversa com a Sofia (o que ela deu na conversa; na ficha, o de quem tem o número), e nunca vai vazio, porque a Meta não aceita.
- **Conferir · Categoria de cada modelo.** A Meta classifica cada modelo como utilidade ou marketing, e isso muda custo e entrega. Os mais sujeitos a cair em marketing são a retomada combinada, que faz parte da venda, e o lembrete dos 60 dias.

---

## 8. Asaas

A Allos já usa o Asaas para o cartão. Agora, ele passa a cuidar também do Pix.

**Como o Asaas funciona, em resumo**

- Cada pagador é um cliente (nome, CPF, contato), ligado à ficha do paciente; quem paga pode não ser o paciente.
- Cada cobrança tem o próprio link e, no Pix, o próprio código.
- Uma assinatura gera a cobrança de todo mês sozinha. No cartão, o Asaas tenta o débito 3 vezes no dia do vencimento e mais 2 nos dias seguintes. No Pix, a pessoa paga cada mês, a não ser que autorize o Pix Automático, o que pela API acontece no próprio pagamento da primeira cobrança.
- O Asaas avisa o sistema da Allos quando uma cobrança é paga, quando vence, quando é estornada e quando o cartão é recusado (webhook).
- O Asaas também manda avisos de cobrança ao cliente, por e-mail, SMS e WhatsApp, e eles podem ser desligados cliente a cliente.
- Tarifas da tabela padrão: Pix, R$ 1,99 por cobrança recebida (R$ 0,99 nos três primeiros meses), inclusive no Pix Automático; cartão à vista, R$ 0,49 + 2,99%. A tabela da conta da Allos pode ser outra.

**Mudanças**

- **Novo · Ligação da Sofia com o Asaas.** O código manda o link do checkout do Asaas, criado sem dados do cliente, no valor que o fluxo definiu: quem paga preenche nome e CPF na página do Asaas, e nada de CPF na conversa, porque a política do WhatsApp proíbe pedir documento. O código recebe o aviso de pagamento e liga o cliente e a assinatura à ficha. **Conferir:** se o checkout com assinatura oferece o Pix Automático. A primeira mensalidade da terapia depende dessa ligação de qualquer jeito: é o único jeito de a Sofia ver o pagamento enquanto a conversa acontece.
- **Novo · Conciliação automática.** Cada cobrança fica ligada à ficha da pessoa, e o sistema sabe quem pagou sem ler extrato.
- **Conferir:** a tabela de tarifas da conta da Allos; se o Pix Automático está liberado na conta (é para pessoa jurídica); onde está hoje a chave CNPJ (banco ou Asaas); quais avisos do Asaas estão ligados hoje; se a Allos usa a emissão de nota fiscal do Asaas.

Fontes: docs.asaas.com (eventos de webhook, assinaturas, Pix Automático, notificações); asaas.com/precos-e-taxas; blog.asaas.com (cobrança recorrente no cartão, Pix Automático).

---

## 9. Painel

- **Novo · Configuração do núcleo:** horário de envio; prazos das pendências; links gerais (detalhes dos dados, site e Instagram da Allos); destino de cada pedido de quem não procura atendimento (estágio e formação, parceria, fornecedor, imprensa): um link, um contato ou a coordenadora, que é o destino enquanto a equipe não configurar outro. Cada fluxo acrescenta a configuração dele.
- **Sai:** interruptor "revisar respostas".
- **Novo · Telas:** funil por etapa de cada fluxo (no lugar da etapa deduzida por expressões); pendências abertas, com o nível em que estão.
- **Muda · Card "Dados coletados":** passa a mostrar o estado da conversa.

---

## 10. Coordenadora e encarregado de dados

- **Coordenadora da clínica** (hoje, a Thainá). No núcleo, continua com crise, pedido de falar com uma pessoa, quem não procura atendimento enquanto não houver outro destino, casos fora das regras e o último nível das pendências, e recebe o comprovante de um pagamento que não aparece no Asaas. É também o caminho para uma pessoa: a Sofia passa a conversa para a coordenação, e o telefone ou e-mail da Allos fica no perfil do WhatsApp e na página de detalhes. O que ela faz em cada fluxo está na especificação dele.
- **Encarregado de dados:** Victor Abdallah Rogana. Recebe as pendências dos pedidos sobre dados (ver, corrigir, apagar), e a equipe responde em até 15 dias.

---

## 11. LGPD

O resultado da conversa da LGPD está em `lgpd.md`. Ele vale como especificação do que a Sofia faz com os dados e é a fonte da página de detalhes, dos prazos de guarda e das listas da equipe, do advogado e de terceiros. A seção 4 dele ("O que muda na arquitetura") já está aplicada nesta especificação e na dos fluxos.

O mais importante: a base para o que a pessoa conta é a tutela da saúde (LGPD, art. 11, II, f), sem pedido de consentimento; a OpenAI fica num projeto com residência de dados na Europa, inclusive para os áudios; o servidor e o banco da Sofia ficam em Frankfurt; o CPF só é pedido no checkout do Asaas; não há contrato; o "exclusivamente" da descoberta fica; o encarregado de dados é o Victor Abdallah Rogana.

O critério para o que vier depois: antes de acrescentar qualquer texto, etapa ou documento "por causa da lei", pergunta-se o que a lei de fato exige; se ela não exige, não entra.

- **Página de detalhes dos dados** (o link do aviso de IA): texto final em `lgpd.md`, seção 2, item 4, a publicar no site da Allos.
- **Pesquisa: não é.** Os dados servem ao uso interno e à decisão da equipe, e a melhoria usa só dados anonimizados; se um dia houver pesquisa, a coleta recomeça do zero e passa pelo comitê de ética.
