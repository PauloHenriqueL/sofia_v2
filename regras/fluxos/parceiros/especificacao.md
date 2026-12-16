# Sofia · fluxo de parceiros · especificação

O fluxo de parceiros atende quem chega por uma instituição parceira da Allos (prefeituras, empresas) que paga todo ou parte do atendimento de quem tem vínculo com ela. Tem pipeline próprio para que cada parceiro novo seja só uma ficha, com as regras dele, sem mexer na venda de terapia. Ele cuida da entrada (reconhecer o parceiro, confirmar o vínculo, apresentar o benefício) e, daí em diante, usa as etapas da terapia, com as regras de parceiro abaixo. A terapia não muda por causa dele: tudo o que é diferente para quem vem por parceiro está aqui. Usa os mecanismos do núcleo (`nucleo/especificacao.md`); a ficha do fluxo (`ficha.md`) resume o que o núcleo precisa saber dele. As marcas (Novo, Muda, Sai, Fica, Conferir) são as mesmas do núcleo.

Cada parceiro tem a sua ficha em `fichas/`, que a equipe preenche (`fichas/modelo.md`). O relatório que todo parceiro recebe está em `relatorio.md`.

**Revisão:** o desenho é de Claude, a partir das decisões do Alan. O Alan achou razoável e passou a revisão para a equipe, antes de implementar; o que revisar está em `o-que-falta.md`, seção 3.

---

## 1. Regras que valem para todo parceiro

1. **A Sofia nunca levanta o assunto.** Não pergunta se a pessoa tem vínculo com algum parceiro, não oferece o benefício e não diz que existem parceiros. Quem tem direito já sabe e chega dizendo, porque o parceiro avisa. Puxar o assunto com quem não tem direito cria uma expectativa que depois precisa ser desfeita, e é constrangedor para os dois lados.
2. **Sempre clínica-escola.** Todo parceiro é atendido na clínica-escola, e nenhuma outra opção é comentada: nem a Clínica Allos, nem faixa, nem valor de quem não vem por parceiro.
3. **Sem pitch, sem faixas e sem indicação fora da Allos.** Não existe downsell nem busca de outro lugar para quem vem por parceiro: a instituição confiou na Allos. Isso vale em todas as etapas, inclusive nas que o fluxo usa da terapia, e mesmo que a pessoa peça.
4. **Quem não paga a parte dela sai do benefício.** Na entrada, quem diz que não consegue pagar a parte dela não começa, e a Sofia não oferece outra opção. Depois, quem deixa de pagar é desligado do benefício pela coordenadora, depois do aviso de mensalidade em aberto da terapia.
5. **O parceiro sabe quantos fazem terapia, nunca quem.** Nada do que identifica uma pessoa vai para o parceiro: nem no relatório, nem na cobrança da parte dele.
6. **Relatório para todo parceiro,** igual para todos (`relatorio.md`).

---

## 2. Entrada

### Reconhecer o parceiro · código e prompt

A conversa entra no fluxo pelo link de captação do parceiro (o código reconhece o texto já preenchido) ou quando, na identificação, a pessoa fala do parceiro ("sou servidora da prefeitura de X", "a empresa onde eu trabalho tem convênio"). A Sofia confere se o parceiro está na lista de parceiros ativos (as fichas).

- **Está:** segue para o vínculo.
- **Não está, ou não dá para saber qual é:** a Sofia diz que vai confirmar com a coordenadora e a chama (`outro`), com um resumo. Não promete o benefício a quem não sabe se tem direito.

### Vínculo · texto fixo

A Sofia confirma o vínculo do jeito que a ficha do parceiro pede, com uma pergunta simples e direta (`parceiros.vinculo`). Na prefeitura, o convênio vale só para funcionários da prefeitura, e não para quem mora na cidade nem para familiares.

- **Tem o vínculo:** a Sofia registra a declaração (por exemplo, "Declarou ser servidora da Prefeitura de X") e segue.
- **Não tem:** a Sofia explica com naturalidade que o benefício é para quem tem o vínculo e oferece o atendimento normal (`parceiros.sem_vinculo`). A conversa passa para a venda da terapia, como a de quem chega pela identificação procurando terapia, sem constrangimento e sem insistir no assunto do parceiro.

### Benefício · texto fixo

`parceiros.beneficio`, com o que a ficha do parceiro diz: como funciona (online por chamada de vídeo, sessões semanais de 50 minutos em dia e horário fixos, troca de terapeuta sem custo se a pessoa não se sentir bem), quem paga e, se a pessoa paga uma parte, quanto é por mês.

- **Quando o parceiro paga tudo,** a Sofia nunca cita valor nenhum: não fala de mensalidade, nem de quanto o parceiro paga, nem "normalmente custa X, mas pra você é grátis". Diz só que o atendimento é pago pelo parceiro e não custa nada para a pessoa. Se a pessoa perguntar se precisa pagar alguma coisa, a Sofia reafirma, com tranquilidade, que não.
- **Quando a pessoa paga uma parte,** a Sofia diz o valor da parte dela. Se ela disser que não consegue pagar, a Sofia diz que entende e que, se mudar, é só chamar, sem oferecer outra opção.

---

## 3. Etapas que o fluxo usa da terapia

Na ordem, depois do benefício. Cada etapa funciona como está na especificação da terapia, que não muda por causa deste fluxo: todas as diferenças estão aqui. A lista saiu de uma conferência, texto por texto e prompt por prompt, de tudo o que essas etapas trazem da venda da terapia (preço, apresentação, faixas, Clínica Allos, lugares fora da Allos, pagamento). Em qualquer etapa, o que na terapia leva a isso não vale aqui (regras 2 e 3), mesmo que não esteja listado.

### 3.1 Aviso de IA e descoberta, sempre

O relatório faz parte do combinado com o parceiro, e é da descoberta que sai o "antes" dele. Por isso a conversa inicial faz parte do atendimento pelo parceiro, e não há escolha.

- **Aviso:** o `aviso.ia` da terapia, com o link da página de detalhes de parceiros (3.10), e logo depois o aviso de parceiros (`parceiros.aviso`), no lugar do `aviso.escolha`, sem [Só pelo horário]. O toque em [Pode perguntar] fica registrado como na terapia.
- **O que contar continua sendo escolha da pessoa,** como diz o `aviso.ia`: vale o que a terapia diz de quem não quer falar de algo, prefere não contar mais nada ou desiste da descoberta. Essa pessoa segue no atendimento e fica fora só da média do antes e depois.
- **Diferenças no prompt da descoberta.** O código tira a ferramenta de preço, e a voz de parceiros tem precedência sobre o resto:
  - a primeira prioridade é ela começar terapia na Allos, sem "ou fora dela";
  - o que ela conta serve para escolher quem vai atender (não há "melhor opção" entre clínicas) e, depois, saber como ela está; o parceiro recebe só números gerais, sem nome;
  - sem `enviar_mensagem_preco`: a pergunta de valor se responde pela ficha do parceiro, e a conversa segue. Como a checagem do núcleo barra valor escrito pelo modelo, a parte da pessoa sai por um texto pronto do parceiro (`parceiros.valor`, a escrever), mandado por `enviar_valores`, também no pagamento, no lugar de `preco.valores` (a revisar na implementação);
  - a pergunta sobre como funciona, quem atende ou o que é a Allos, que na terapia fica para a apresentação, se responde na hora, em uma frase, pelo benefício e pelos Fatos, sem falar da Clínica Allos;
  - presencial: vale o fato da Allos (na sede, com poucas vagas, para quem mora em Belo Horizonte); a quem não pode fazer online, a Sofia explica isso, sem indicar lugar fora;
  - a ponte leva ao passo seguinte do parceiro: o pagamento da parte da pessoa, ou os dados.

### 3.2 Pagamento da parte da pessoa

Só quando ela paga uma parte. Os textos `pagamento.*` são os da terapia, com `{{valor}}` igual à parte dela; a devolução prometida em `pagamento.valor` é a da parte dela. Não há reserva de faixa.

- **Quem só pode começar mais tarde:** na terapia, quem combina o dia de chamá-la é o prompt das objeções, que este fluxo não usa; aqui é o prompt de parceiros (`programar_retomada`). No dia, [Vamos retomar] leva ao pagamento da parte dela ou, quando o parceiro paga tudo, aos dados.
- **Quando o parceiro paga tudo,** esta etapa não existe, e o vínculo confirmado faz o papel do pagamento nas regras da terapia que dependem dele: a marcação (que na terapia só acontece com pagamento confirmado ou em conferência), o lembrete de quem parou nos dados ou no horário e a pendência da coordenadora que vem depois desse lembrete.

### 3.3 Dados que faltam

Como na terapia. Quando o parceiro paga tudo, não há pagamento confirmado, então o `dados.abertura` sai na versão que começa em "Agora só faltam uns dados"; e nome e CPF não vêm do checkout do Asaas: o nome foi perguntado no começo da conversa, e a equipe define se o Hamilton precisa de mais alguma coisa dessas pessoas.

### 3.4 Horário e aviso ao terapeuta

- **Quem atende:** os terapeutas da clínica-escola, ou os da ficha, se o parceiro tiver alguma restrição; presencial como na descoberta. Os textos `horario.*` são os da terapia.
- **Quem diz, já no horário, que só pode começar mais tarde:** como na terapia; quando o parceiro paga tudo, sem a frase de que o mês só começa a contar na primeira sessão, porque não há mês a pagar.
- **Aviso ao terapeuta:** `parceiros.paciente_novo` no lugar do `equipe.paciente_novo`, com os mesmos botões, pendência e prazos. O terapeuta precisa saber que a pessoa vem pelo parceiro e quem paga, porque isso muda a conversa sobre pagamento da primeira sessão: quando o parceiro paga tudo, não há o que combinar; quando a pessoa paga uma parte, mensalidade em aberto leva ao desligamento do benefício, pela coordenadora, e não a um combinado com o terapeuta.

### 3.5 Depois da primeira sessão

A sequência da terapia, com duas diferenças:

- **Quando o parceiro paga tudo,** o primeiro contato é `parceiros.pos_sessao`: o `pos_sessao.paciente` sem "com o pagamento", porque a pessoa não pagou nada.
- **NPS:** depois da resposta à primeira pergunta (e da resposta do modelo ao relato, se ela relatou problema), entra `parceiros.nps`, com a lista de 1 a 10; depois, a sequência da terapia segue (continuar ou trocar, fechamentos). Número escrito em vez do toque, o prompt do acompanhamento registra, como as notas. A nota vai para o relatório e não muda quem recebe o pedido de avaliação no Google.

### 3.6 Aos 60 dias

Como na terapia, com os fechamentos sempre na versão sem "na Allos ou fora dela" (`sessenta.fechamento_voltar_sem_frase` e `sessenta.fechamento_comecar_sem_frase`). Quem volta a escrever depois de um fechamento volta para este fluxo, no vínculo (que pode ter mudado), e daí segue sem nova descoberta, com o passo seguinte do parceiro no lugar da apresentação.

### 3.7 Mensalidades da parte da pessoa

Só quando ela paga uma parte: a assinatura no Asaas é do valor da parte dela, e os textos são os da terapia. Mensalidade em aberto segue o aviso da terapia; se a pessoa não regulariza, a coordenadora a desliga do benefício. Na transição para o Asaas, o `migracao_asaas` vai só para os pacientes atuais que pagam uma parte, com o valor dela; quem tem tudo pago pelo parceiro não recebe.

### 3.8 Modo paciente e modo equipe

Como na terapia, com três diferenças:

- a troca de terapeuta segue a regra de quem atende do horário;
- a devolução da primeira mensalidade devolve a parte que a pessoa pagou; quando o parceiro paga tudo, a Sofia diz, com tranquilidade, que não houve cobrança para ela e segue como pedido de troca ou de parar (parar vai para a coordenadora, como na terapia);
- segunda via e troca da forma de pagamento, só para quem paga uma parte.

### 3.9 Fora da sequência

A mensagem de preço da terapia não sai para quem vem por parceiro: a pergunta de valor se responde pela ficha do parceiro, a qualquer momento, com `parceiros.valor` (3.1).

### 3.10 Página de detalhes de parceiros

Para quem vem por parceiro, o link do `aviso.ia` leva a uma versão própria da página de detalhes (`pagina-de-detalhes.md`, a escrever). A da terapia diz coisas que aqui não valem: que a Sofia ajuda a encontrar terapia "aqui na Allos ou em outro lugar" e indica lugares fora, e que quem prefere não falar toca em "Só pelo horário". E não responde o que mais importa para quem vem por um parceiro: se ele fica sabendo.

### 3.11 Voz e garantias

- **Voz:** o prompt de voz do núcleo, a voz da terapia sem o item da frase do trabalho, e a voz de parceiros (`prompts/voz-de-parceiros.md`), que tem precedência sobre o que os prompts da terapia dizem de preço, apresentação, outras opções e lugares fora da Allos.
- **Garantias:** as da terapia que tocam o que este fluxo usa, com as diferenças acima. Além de não ir para o Hamilton nem para o terapeuta, o que a descoberta registrou nunca vai para o parceiro: o relatório usa só números (`relatorio.md`).

---

## 4. Cobrança da parte do parceiro

Fica fora da Sofia. É feita pelo número de pessoas atendidas, nunca por nome. A Sofia e o Hamilton registram, para cada pessoa, o parceiro e a declaração de vínculo; a contagem por parceiro sai daí.

---

## 5. Sistemas

- **Hamilton.** **Muda · Captações:** cada parceiro tem a sua captação, com o link de WhatsApp de texto já preenchido que o código reconhece (**Conferir** com a equipe se funciona na prática). **Novo · Cadastro:** o parceiro e a declaração de vínculo, além do que a terapia registra. Sai a lista inteira de origens no prompt (`{{LISTA_CAPTACOES}}`), com as marcas [PARCERIA/CONVÊNIO] e [MENSALIDADE R$ X] de hoje.
- **Asaas.** **Novo · Preço por parceiro:** o valor da parte da pessoa, quando há.
- **Painel.** **Novo · Parceiros ativos:** a ficha de cada um. **Nova tela:** os relatórios dos parceiros. O link da página de detalhes de parceiros.
- **Meta.** Os modelos da terapia que o fluxo usa, e dois deste fluxo: `paciente_novo_parceiro` (aviso ao terapeuta) e `pos_primeira_sessao_parceiro` (contato depois da primeira sessão, quando o parceiro paga tudo).

---

## 6. Laboratório

Personas para cada caminho: servidor de prefeitura conveniada; morador da cidade que não é servidor; parceiro que a Sofia não conhece; colaborador que paga metade e aceita; colaborador que diz que não consegue pagar a parte dele; quem pede para ser atendido na Clínica Allos ou pede indicação de outro lugar; quem pergunta se a prefeitura ou a empresa vai saber que ele faz terapia; quem quer pular a conversa inicial; quem pergunta o valor no meio da conversa; quem não pode fazer online e não mora em Belo Horizonte; quem pede devolução sem ter pagado nada; quem volta a escrever depois do contato dos 60 dias.
