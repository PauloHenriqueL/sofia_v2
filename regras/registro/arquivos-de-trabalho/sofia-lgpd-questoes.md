# Sofia · questões de LGPD

**Para que serve.** Este arquivo leva para outra conversa as questões de proteção de dados da Sofia nova, para não misturar o assunto com a refação. Ele se sustenta sozinho: contexto, caminho dos dados, o que já está decidido e as questões em aberto, com recomendação quando há uma. As referências a "arquitetura, seção X" apontam para o documento principal da refação; não é preciso tê-lo para discutir.

**O que se espera da conversa.** Para cada questão, uma decisão, ou "levar a um advogado" quando a resposta depender de contrato ou de uma interpretação que não dá para fechar ali; e o que muda por causa dela (textos, código, Hamilton, painel, contratos). No fim, a lista da seção 7 volta para a conversa principal.

**Critérios do Alan.**

1. Risco jurídico se avalia pela leitura de uma pessoa razoável, não pela mais literal ou desconfiada. O que a lei exige de fato, porém, entra.
2. As decisões de produto da seção 3 não se reabrem, salvo se a lei impedir; nesse caso, dizer o que impede e propor a saída mais próxima.
3. Entre caminhos que a lei permite, vale o que menos atrapalha a pessoa a começar terapia, na Allos ou fora: é a prioridade da Sofia.
4. Quando uma decisão mexe em texto, mostrar o fraseamento real, não só a ideia.

---

## 1. Contexto

**A Allos.** Associação sem fins lucrativos de Belo Horizonte que forma psicólogos de graça e se sustenta pela clínica: a clínica-escola (R$ 250 por mês) e a Clínica Allos (R$ 500 por mês), com faixas menores quando há vaga (R$ 200 e R$ 150, com fila de espera). Os diretores não são remunerados. É formalizada como ICT, com o estatuto já adequado, tem grupo de pesquisa registrado no CNPq e mantém projetos sociais (RAMA e Casa Emanuel).

**A Sofia.** Assistente de WhatsApp da Allos, pela API oficial da Meta, com modelo da OpenAI. Atende quem procura terapia (a venda, do primeiro contato até o horário marcado), quem já está em terapia na Allos (modo paciente) e a equipe (modo equipe). Lê e escreve no Hamilton, o sistema interno da Allos (agenda, perfis e tags dos terapeutas, cadastro dos pacientes, pendências da equipe), e cobra pelo Asaas. O servidor roda no Render. Ela está sendo refeita do zero em dezembro de 2026, e a versão nova vai ao ar de uma vez, depois de testada.

**Como a conversa da venda anda.** Chegada → identificação (nome, idade, o que procura e para quem) → aviso de IA, com os botões [Pode perguntar], [Só pelo horário] e [Não entendi] → descoberta (só depois de [Pode perguntar]) → apresentação → decisão entre as clínicas → objeções ou faixas → pagamento → dados e contrato → horário → depois da primeira sessão → 60 dias. Quando o preço não cabe nem nas faixas, a Sofia indica lugares gratuitos ou baratos fora da Allos; também indica fora por outros motivos (presencial longe da sede, plano de saúde).

**O que ainda não foi escrito e depende desta conversa:** as primeiras mensagens (identificação); o aviso de IA e a explicação do "Não entendi"; a página de detalhes dos dados; o pedido de exclusão; a cláusula de dados do contrato; o texto de autorização das pessoas de confiança.

---

## 2. Por onde os dados passam

| # | Momento | O que entra | Para quê | Onde fica e quem vê |
|---|---|---|---|---|
| 1 | Primeira mensagem e identificação, **antes do aviso de IA** | Número de WhatsApp; nome; o que procura e para quem; a idade, só quando é para outra pessoa (a de quem procura para si fica para os dados, depois do pagamento); o que a pessoa escrever, que pode já trazer saúde | Entender o pedido e seguir | Modelo (OpenAI); banco da Sofia |
| 2 | Aviso de IA e escolha | O toque em [Pode perguntar], [Só pelo horário] ou [Não entendi] | Registrar a escolha | Banco da Sofia |
| 3 | Descoberta (só depois de [Pode perguntar]) | O que a traz; terapia anterior; o que faz questão em quem atende, inclusive restrições (ex.: não ser atendida por homem); o que seria bom; sinais (pressa, preço perguntado, outro serviço); quando fala por outra pessoa, quem é, a idade e se ela sabe e topa. Quando a terapia é para quem escreve: nota geral (1 a 10), formulação confirmada pela pessoa e nota do problema (1 a 10) | Ajudar a escolher (entre as clínicas, nas objeções, em quem atende); ponto de partida da comparação dos 60 dias | Modelo; banco da Sofia. **Não vai para o terapeuta nem para o cadastro do Hamilton** |
| 4 | Decisão, objeções e faixas | Objeção, argumento usado, faixa que cabe no bolso, condição (presencial, plano de saúde) | Ajudar a escolher; eventos do funil | Modelo; banco; painel |
| 5 | Fila das faixas de R$ 200 e R$ 150 | Nome, WhatsApp, faixa, datas de entrada e saída | Avisar quando abrir vaga | Banco; painel |
| 6 | Indicação fora da Allos | DDD (escolhe os lugares; a Sofia nunca afirma a cidade a partir dele); a cidade, quando a pessoa diz; lugares e pessoas indicados | Indicar ajuda fora; aos 60 dias, saber se deu certo | Banco; planilha da lista de fora |
| 7 | Pagamento | Nome, CPF e contato no Asaas; forma de pagamento; situação da cobrança | Cobrar | Asaas. A Sofia não vê dado de cartão: o pagamento é feito na página do Asaas ou no app do banco |
| 8 | Dados e contrato | Dados do contrato (lista final ainda a levantar com a equipe). Quando a terapia é para outro adulto: quem o terapeuta chama primeiro e, se for o paciente, o WhatsApp dele | Contrato, nota fiscal, cadastro | Hamilton; Asaas |
| 9 | Horário | Dias e períodos em que a pessoa pode; horário escolhido | Marcar | Hamilton (horário reservado) |
| 10 | Aviso ao terapeuta | Nome de quem chamar, WhatsApp, horário reservado; nada da descoberta | O terapeuta chama a pessoa pelo WhatsApp dele, se apresenta e confirma | Terapeuta; pendência no Hamilton; coordenadora e supervisor, se ele não responder em 24 h |
| 11 | Depois da primeira sessão | Confirmação do terapeuta de que a sessão aconteceu; o que o paciente responder | Saber como foi; pedir avaliação no Google só a quem manteve o terapeuta e não relatou problema | Banco; terapeuta |
| 12 | Aos 60 dias (só quando a terapia é para quem escreve) | As duas notas de novo; situação no Hamilton; se faz terapia fora; se o mais importante mudou; se melhorou; motivo da saída, nas palavras da pessoa. Para quem recebeu indicações de fora: por qual delas começou | Conferir o encaminhamento; pedir indicação ou avaliação, conforme o caso; pesquisa; revisão da lista de fora | Banco |
| 13 | Crise, a qualquer momento | O que a pessoa disse | Protegê-la | Coordenadora e quem estiver disponível pelo Hamilton |
| 14 | Devolução | Pedido e protocolo; na ligação, o motivo, com uma categoria | Devolver e entender a insatisfação | Coordenadora; análise semanal (a categoria) |
| 15 | Mensalidade em aberto (uma semana depois do vencimento) | Situação da cobrança | A equipe corre atrás; a Sofia não cobra | Terapeuta, supervisor e coordenadora, juntos |
| 16 | Análise semanal | Eventos do funil (números, sem o texto da descoberta) e dados dos terapeutas | Achar gargalos, argumentos que funcionam e clínicos com dados piores | Coordenadora; supervisores (sobre os próprios supervisionados) |
| 17 | Tags dos terapeutas | Homem/Mulher, abordagem, atende presencial, atende na Clínica Allos, não atende X, poucos horários, prioridade, novato; casos combinados | Escolher quem atende; abrir vagas nas faixas | Hamilton |
| 18 | Pessoas de confiança | Nome, contato, cidade ou DDD, se autorizou | Indicar ajuda fora | Planilha; quem recebe a indicação |
| 19 | Áudio | A voz da pessoa, transcrita | Ler o que ela disse | Serviço de transcrição (conferir qual) |

---

## 3. O que já está decidido

Decisões de produto. Não se reabrem, salvo impedimento legal.

1. O terapeuta não recebe o que a pessoa contou na descoberta, e o cadastro do Hamilton não guarda o que a descoberta registrou.
2. A análise semanal lê números (eventos do funil), não o texto da descoberta.
3. A descoberta é opcional: quem toca em [Só pelo horário] pula a descoberta e a medida. Notas e contato dos 60 dias existem só quando a terapia é para quem escreve.
4. A Sofia usa o que a pessoa conta para ajudá-la a escolher (entre as clínicas, nas objeções, em quem atende) e, aos 60 dias, para saber como ela está em comparação com antes, inclusive quando ela não ficou na Allos.
5. A Sofia não coleta contato de indicados: pedir indicação é lembrar a pessoa de passar o contato da Allos a quem ela conhece.
6. Na marcação, a Sofia reserva o horário e passa o contato da pessoa ao terapeuta, que a chama pelo WhatsApp dele; a mensagem de confirmação avisa a pessoa disso.
7. Menor de idade procurando terapia para si: a Sofia pede que o responsável entre em contato.
8. O DDD serve para escolher lugares, nunca para afirmar onde a pessoa mora.
9. Fila das faixas: só o necessário, com prazo, e a pessoa sai quando quiser. Quem não começa quando a vaga abre sai da fila e não é procurado de novo.
10. Das pessoas de confiança, só é indicado quem autorizou.
11. A devolução da primeira mensalidade sempre acontece. Em crise, a Sofia avisa a coordenadora e quem estiver disponível.
12. A Sofia nunca cobra o paciente: mensalidade em aberto vai para a equipe.

---

## 4. Questões em aberto

### A. Aviso, consentimento e base legal

**1. Base legal da descoberta.** Na descoberta, a pessoa conta o que a traz, diz o que faz questão em quem atende e dá duas notas de 1 a 10: é dado de saúde, dado sensível (art. 5º, II). Ela chega lá por escolha, depois do aviso de IA.

- Decidir: consentimento (art. 11, I) ou tutela da saúde (art. 11, II, f, que só vale em procedimento feito por profissional ou serviço de saúde).
- Recomendação: consentimento. A descoberta já é opcional, e o desenho já pede a escolha. A tutela da saúde fica como apoio para o que a pessoa conta por conta própria fora da descoberta (questão 4), e a proteção da vida (art. 11, II, e), para crise (questão 19). Consequência: desistir precisa ser simples (questões 21 e 22).

**2. O toque como consentimento, e o registro dele.** O consentimento para dado sensível precisa ser específico e destacado, para finalidades específicas (art. 11, I), e cabe à Allos provar que o obteve (art. 8º, § 2º).

- Decidir: se o toque em [Pode perguntar], logo depois do aviso, basta; o que o aviso precisa dizer para isso (o que é coletado, para quê, por quem, inclusive a OpenAI, fora do Brasil, e como desistir); e o que se registra.
- Recomendação: basta, com o essencial na própria mensagem (o link leva aos detalhes, não ao essencial) e com o registro de número, data e hora, botão tocado e versão do texto do aviso (o código do texto fixo e a versão), para provar o que a pessoa leu.

**3. O que vem antes do aviso.** A identificação (nome, idade, o que procura e para quem) já passa pelo modelo e vem antes do aviso de IA. E a primeira mensagem da pessoa muitas vezes já traz saúde ("tô com crise de ansiedade, queria terapia"). Isso vai para a OpenAI antes de ela saber que fala com uma IA.

- Decidir:
  - A) A primeira mensagem da Sofia já diz, numa frase, que ela é uma inteligência artificial e que a conversa passa pela OpenAI, fora do Brasil; o aviso completo fica onde está.
  - B) O aviso completo passa para o começo.
  - C) Fica como está, com a tutela da saúde cobrindo as primeiras mensagens.
- Recomendação: A. É honesto desde a primeira linha e mantém a escolha onde ela faz sentido, depois de a Sofia entender o que a pessoa procura. Muda o texto da identificação, que ainda não foi escrito.

**4. O que a pessoa conta fora da descoberta.** Quem toca em [Só pelo horário] continua falando com o modelo: o que ela escreve nas objeções, nas dúvidas e nos dados vai para a OpenAI do mesmo jeito. Vale também para quem escreve em vez de tocar e para o modo paciente.

- Decidir: a base para dado de saúde contado por conta própria fora da descoberta; e como o aviso diz, sem assustar, que a conversa toda passa pela IA e que [Só pelo horário] só faz a Sofia não perguntar o que traz a pessoa.

**5. Finalidade: a promessa "exclusivamente".** O prompt da descoberta diz que o que a pessoa conta serve exclusivamente para ajudá-la a escolher a melhor opção e quem da equipe vai atendê-la. Os usos reais são cinco: (a) ajudar a escolher (entre as clínicas, nas objeções, em quem atende); (b) a comparação dos 60 dias, para saber se o encaminhamento deu certo; (c) pesquisa: a comparação entre quem fica na Allos e quem vai para fora; (d) a revisão dos lugares indicados fora da Allos; (e) números na análise semanal, sem o texto. A finalidade precisa ser informada e específica (art. 6º, I; art. 8º, § 4º; art. 9º).

- Decidir: o fraseamento do aviso de IA, da abertura do prompt da descoberta e da resposta quando a pessoa pergunta o que acontece com o que contou; e a página de detalhes (questão 26).
- Recomendação: tirar o "exclusivamente" e dizer os usos em linguagem simples, algo como: ajudar você a escolher; saber, daqui a uns dois meses, como você está; e, sem o seu nome, pesquisa para a Allos indicar melhor.

**6. Pesquisa como base própria.** A LGPD tem base para estudo feito por órgão de pesquisa (art. 7º, IV; art. 11, II, c), inclusive para dado sensível sem consentimento quando indispensável, com anonimização sempre que possível. Entra na definição a pessoa jurídica sem fins lucrativos que tenha pesquisa na missão ou no estatuto (art. 5º, XVIII). A Allos é ICT, com estatuto adequado, e a definição de ICT no Marco Legal de CT&I tem requisito parecido. Ela também tem grupo de pesquisa no CNPq.

- Decidir: se a Allos se apoia nessa base para os usos (c) e (d) da questão 5; e o que "anonimização sempre que possível" quer dizer na prática (quem vê o dado com nome, quando ele é anonimizado, o que se publica).
- Recomendação: sim, com o dado identificado acessível só a quem faz a análise e resultados sempre agregados.

**7. Revisão da lista de fora com o que a pessoa conta aos 60 dias.** Quem recebeu indicações de fora ouve, aos 60 dias, as mesmas perguntas de quem está na Allos e, se começou, "Foi por uma das indicações que eu te fiz?", com os nomes dos lugares e das pessoas como opções. Isso liga o caminho de saúde da pessoa a um profissional ou instituição com nome e serve para avaliar os lugares para quem vem depois, não para ela. A triagem como tutela da saúde cobre o que serve à própria pessoa; a avaliação dos lugares, não.

- Recomendação (da conversa principal): base de pesquisa (questão 6), com dado agregado e sem nome; a abertura do contato dos 60 dias funciona como transparência. Os profissionais do banco de pessoas de confiança precisam saber disso quando autorizam (questão 25).

**8. O contato dos 60 dias.** Quem fez a descoberta para si é procurado aos 60 dias, inclusive quem não ficou na Allos. O aviso vem na ponte, no fim da descoberta, e, para quem recebeu indicações de fora, numa mensagem própria ("daqui a uns dois meses eu te escrevo perguntando se conseguiu começar e como foi").

- Decidir: se isso basta como base na LGPD e como opt-in do WhatsApp (questão 32); como a pessoa diz que não quer; e o que a Sofia faz então.

**9. Terapia para outro adulto.** Quem marca para outro adulto conta quem ele é, a idade e se ele sabe e topa e, se preferir que o terapeuta chame o paciente direto, passa o WhatsApp dele. É dado de terceiro, dado por outra pessoa. A terapia depende do consentimento do adulto; se ele não quiser, vale a devolução.

- Decidir: a base para receber o número do paciente de quem marcou; o que acontece com os dados dele se não quiser começar (recomendação: apagar); e o cuidado com o que quem marca conta sobre a saúde dele (sem notas nesse caso, mas a pessoa pode contar).

**10. Menores de idade.** Quem é menor e procura terapia para si é orientado a pedir que o responsável entre em contato, mas já contou nome, idade e às vezes o que o traz. Quando o responsável marca para uma criança ou um adolescente, o que ele conta é dado do menor, tratado no melhor interesse dele (art. 14; o Enunciado CD/ANPD nº 1/2023 admite as bases dos arts. 7º e 11, desde que prevaleça esse interesse).

- Decidir: o que se guarda da conversa do menor que não seguiu (recomendação: apagar, ficando só a contagem no funil); e se há cuidado a mais quando a terapia é para menor.

### B. Para onde os dados vão

**11. OpenAI.** A conversa toda passa por ela, fora do Brasil: transferência internacional (art. 33).

- Conferir: o contrato de tratamento de dados (DPA) da OpenAI e se ele traz as cláusulas-padrão da ANPD (Resolução CD/ANPD nº 19/2024). Sem elas, a transferência pode se apoiar no consentimento específico e em destaque, com informação prévia do caráter internacional (art. 33, VIII), que o aviso precisaria cumprir e que não cobre o que vem antes dele (questão 3).
- Conferir também: a configuração da conta. Pelo que sei, a OpenAI não treina modelos com dados da API por padrão e os guarda por até 30 dias para monitorar abuso, com retenção zero para casos aprovados; conferir o que vale hoje. E quem transcreve os áudios.

**12. Meta.** Toda mensagem passa pela API do WhatsApp, com servidores fora do Brasil.

- Conferir: os termos de tratamento de dados da Meta para a API (a Meta como operadora) e onde os dados ficam. Entra no registro das operações e na página de detalhes.

**13. Render e Hamilton.** O servidor da Sofia roda no Render.

- Conferir: a região do servidor e do banco de dados da Sofia, o contrato de tratamento de dados do Render e onde o Hamilton está hospedado. Fora do Brasil, vale a mesma questão da transferência.

**14. Asaas.** O Asaas recebe nome, CPF e contato de cada paciente (arquitetura, seção 3.6).

- Conferir: o papel do Asaas (operador na cobrança; controlador nas obrigações próprias, como prevenção à fraude) e o contrato.

**15. Onde a lista de fora vai morar.** A planilha com as instituições e as pessoas de confiança (nome, contato, cidade, autorização) hoje é uma planilha no Claude.

- Decidir: onde ela fica em produção e quem tem acesso.

### C. Quem vê o quê, dentro da Allos

**16. Acesso ao que a descoberta registrou.** Já decidido: o terapeuta não recebe, o cadastro do Hamilton não guarda e a análise semanal só lê números.

- Decidir: quem vê as conversas e o resumo do estado no painel (a coordenadora, ao assumir uma conversa; a diretoria; a TI); e se o acesso fica registrado.
- Recomendação: a coordenadora e quem assume conversas; os demais, só com motivo e com registro.

**17. O contato do paciente no WhatsApp do terapeuta.** Na marcação, a Sofia passa o contato da pessoa ao terapeuta, que a chama pelo número dele, como já acontece hoje. O contato e a conversa ficam no celular pessoal de cada terapeuta.

- Decidir: orientação ou termo para os terapeutas (sigilo, o que não fazer com o contato, o que fazer quando o atendimento acaba).

**18. Dados da equipe.** O Hamilton guarda as tags dos terapeutas (tabela da seção 2, linha 17) e os casos combinados; a análise semanal aponta à coordenadora e aos supervisores os clínicos com dados piores.

- Decidir: um aviso interno para a equipe (o que se registra, para quê, quem vê) e a base (contrato ou legítimo interesse).

**19. Crise.** A Sofia avisa a coordenadora e quem estiver disponível pelo Hamilton. A base é a proteção da vida (art. 11, II, e).

- Decidir: o conteúdo mínimo do alerta, só o necessário para agir.

### D. Guarda, exclusão e direitos

**20. Prazos de guarda.** Precisam de prazo: (a) as conversas inteiras, no banco da Sofia; (b) o que a descoberta registrou, de quem está em terapia na Allos, de quem foi para fora e de quem não seguiu; (c) a fila das faixas (já decidido: só o necessário, com prazo, e a pessoa sai quando quiser); (d) contrato e pagamento, que têm obrigação legal; (e) os eventos do funil. Há uma troca a pesar: quem volta a escrever vai direto à apresentação, com o que contou já registrado, sem refazer a descoberta, e o contato dos 60 dias precisa dos dados até lá; depois disso, a pesquisa só precisa de dado anonimizado.

- Decidir: cada prazo e o que acontece no fim (apagar ou anonimizar).
- Para a implementação: os registros técnicos do servidor (logs) não guardam o texto das mensagens.

**21. Pedido de exclusão e outros direitos.** A pessoa pode pedir confirmação, acesso, correção, exclusão e informação sobre com quem os dados são compartilhados, e pode revogar o consentimento (art. 18), com prazo de resposta (art. 19).

- Decidir: como pedir; quem cuida e em quanto tempo; o que se apaga e o que fica (contrato e pagamento, por obrigação legal; pesquisa, anonimizada); e o efeito no contato dos 60 dias.
- Recomendação: basta escrever para a Sofia, que reconhece o pedido, responde com um texto fixo e cria uma pendência no Hamilton para quem cuida disso.

**22. Desistir só da descoberta.** Alguém pode querer seguir em terapia e apagar o que contou na descoberta.

- Recomendação: pode; para essa pessoa, some só a comparação dos 60 dias.

**23. Decisão automatizada.** A Sofia escolhe quem atende pelas restrições, preferências e impressão da descoberta. A pessoa tem direito de pedir revisão de decisão tomada só por tratamento automatizado que afete os interesses dela (art. 20).

- Conferir: se a troca de terapeuta, que já existe, e o pedido de falar com uma pessoa bastam; e se a página de detalhes precisa dizer isso.

### E. Governança e documentos

**24. Encarregado.** Quem é, e o contato dele na página de detalhes e no site (art. 41; Resolução CD/ANPD nº 18/2024).

- Conferir: o regime simplificado para agentes de pequeno porte (Resolução CD/ANPD nº 2/2022) não vale para tratamento de alto risco, e dado de saúde com tecnologia nova pode entrar nesse critério.

**25. Autorização das pessoas de confiança.** A aba "Pessoas de confiança" da planilha tem a caixa "Autorizou": só é indicado quem a tem marcada.

- Decidir: o texto da autorização (ser indicado pela Sofia, com nome e contato; e saber que a Allos pergunta, aos 60 dias, se a pessoa começou e como foi, para rever a lista); como registrar; como desistir.
- Recomendação: duas colunas novas na planilha, "Data da autorização" e "Como autorizou".

**26. Página de detalhes dos dados.** O conteúdo já listado na arquitetura (seção 3.9): o que é processado e por quem; para quê, inclusive a pesquisa e a revisão dos lugares indicados fora; que o terapeuta não recebe; o contato dos 60 dias, que vale também para quem não fica na Allos; por quanto tempo fica guardado; como pedir para apagar.

- Acrescentar: a base de cada uso; os operadores e a transferência internacional (OpenAI, Meta, hospedagem, Asaas); os direitos; o contato do encarregado.
- Escrever junto com o aviso (questões 2 a 5).

**27. Contrato terapêutico.** Uma cláusula de dados que diga o mesmo que a página de detalhes. O contrato já precisa dizer o mesmo que os Fatos da Allos sobre pagamento, faltas, devolução e parar.

**28. Registro das operações e relatório de impacto.** O registro das operações é obrigatório (art. 37); o relatório de impacto, a ANPD pode exigir (art. 38), e dado sensível tratado com IA é o caso típico. A seção 2 deste arquivo é o começo do registro.

- Decidir: se o relatório de impacto sai antes da troca.

**29. Incidente de segurança.** Quem faz o quê se houver vazamento, inclusive a comunicação à ANPD e às pessoas (art. 48; Resolução CD/ANPD nº 15/2024).

- Mínimo para a implementação: acesso restrito ao banco e ao painel, chaves fora do código e logs sem conteúdo (questão 20).

### F. Fora da LGPD, mas no mesmo assunto: a política do WhatsApp

A política de mensagens comerciais do WhatsApp foi atualizada em 23 de setembro de 2026 (lida em 13 de dezembro). Três pontos tocam a Sofia.

**30. CPF pela conversa.** A política proíbe pedir que a pessoa compartilhe "personal ID card numbers, or other sensitive identifiers", e o Asaas exige o CPF do cliente.

- Conferir: se o CPF pode ser pedido na própria página de pagamento do Asaas, ou num formulário, e não na conversa. Mexe na etapa de dados e contrato, cuja lista final de dados a equipe ainda levanta.

**31. Informação de saúde.** A política veda usar o WhatsApp para telemedicina, ou para pedir ou mandar informação de saúde, quando a regulação local impede que ela vá para sistemas sem requisitos reforçados.

- Conferir: se alguma norma brasileira, inclusive do CFP, impede isso numa conversa de triagem e venda como a da Sofia.

**32. Opt-in e caminho para uma pessoa.** A empresa só pode procurar quem deu o número e deu permissão, confirmando que quer receber mensagens dela depois. E atendimento automatizado precisa de um caminho rápido, claro e direto para um humano.

- Conferir: se o que a Sofia tem basta como opt-in para as mensagens que ela inicia (vaga aberta na faixa, depois da primeira sessão, 60 dias, lembretes); e se o pedido de falar com uma pessoa, que vai para a coordenadora, precisa aparecer no aviso ou na página.

---

## 5. Textos e partes do sistema que dependem destas decisões

1. Primeira mensagem da identificação (questão 3). Não escrita.
2. Aviso de IA e explicação do "Não entendi" (questões 2 a 5 e 11). Não escritos.
3. Prompt de voz: o que a Sofia é e faz, o que faz com o que a pessoa conta, o que fazer com pedido de exclusão (questões 5 e 21). Não escrito.
4. Prompt da descoberta: a abertura e a resposta quando a pessoa pergunta o que acontece com o que contou (questão 5). Escrito; muda.
5. Ponte da descoberta, que avisa dos 60 dias (questão 8). Escrita pelo modelo, pela regra do prompt.
6. Mensagem sobre o contato dos 60 dias para quem recebeu indicações de fora, e a pergunta "Foi por uma das indicações que eu te fiz?" (questões 7 e 8). Escritas.
7. Pedido de exclusão: texto fixo e ferramenta (questões 21 e 22). Novos.
8. Página de detalhes dos dados (questão 26). Nova.
9. Cláusula de dados do contrato (questão 27). Nova.
10. Autorização das pessoas de confiança e colunas da planilha (questão 25). Novas.
11. Etapa de dados e contrato: lista final dos dados e onde o CPF é pedido (questão 30).
12. Código: registro do consentimento, prazos de guarda com exclusão automática, logs sem conteúdo, pendência dos pedidos sobre dados (questões 2, 20, 21 e 29).
13. Painel e Hamilton: quem vê o quê e registro de acesso (questão 16).
14. Orientação aos terapeutas e aviso interno à equipe (questões 17 e 18).

---

## 6. Referências

Listadas de memória, salvo a política do WhatsApp: conferir números e redação.

- LGPD (Lei nº 13.709/2018): arts. 5º (II e XVIII), 6º, 7º, 8º, 9º, 11, 14, 16, 18, 19, 20, 33, 37, 38, 41, 46 e 48.
- ANPD: Resolução CD/ANPD nº 2/2022 (agentes de pequeno porte); nº 15/2024 (incidentes); nº 18/2024 (encarregado); nº 19/2024 (transferência internacional e cláusulas-padrão); Enunciado CD/ANPD nº 1/2023 (crianças e adolescentes).
- Marco Legal de CT&I (Lei nº 10.973/2004, art. 2º, V): definição de ICT.
- Política de mensagens comerciais do WhatsApp (whatsappbusiness.com/policy), atualizada em 23 de setembro de 2026.

---

## 7. O que levar de volta para a conversa principal

1. A decisão de cada questão, com o número dela.
2. Os textos que mudam, com o fraseamento proposto.
3. O que depende de advogado, de contrato ou de terceiros (OpenAI, Meta, Render, Asaas), para a lista "Fora do sistema" da arquitetura.
