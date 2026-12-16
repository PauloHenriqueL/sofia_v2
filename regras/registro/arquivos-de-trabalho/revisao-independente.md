# Revisão independente · pacote da Sofia nova

14 de dezembro de 2026. Revisei os 13 arquivos nas versões das 06:15. A arquitetura, os Fatos e as objeções mudaram entre 05:59 e 06:01, durante a revisão: reli as linhas alteradas, e os números de linha abaixo são dessas versões. O que essas mudanças já resolveram ficou fora da lista (ver o fim).

Categorias: A contradição · B desatualizado · C lacuna para implementar · D fricção ou salvaguarda desproporcional · E regra sem registro de decisão · F linguagem restritiva no prompt · G coisa de hoje que sumiu · H erro de fato ou de conta · I trecho confuso.

Resumo: 61 achados. Por gravidade: 5 altos, 15 médios, 41 baixos. Por categoria: A 13, B 6, C 23, D 1, E 3, F 1, G 6, H 3, I 5.

---

## Gravidade alta

### 1. Pagamento que cai depois de fechada a janela de 24 h não tem como seguir (C · alta)
- **Onde:** `sofia-pagamento-v1.md`, l. 13; `sofia-arquitetura-e-mudancas.md`, l. 106, 198 e 200; `sofia-textos-preco-e-decisao.md`, l. 200.
- **Trecho:** "Assim que o pagamento cair, eu te peço uns dados pro contrato e você escolhe o horário." / "o lembrete de cada etapa e o de quem pagou e não terminou saem antes de a janela fechar."
- **Problema:** pagar pelo link não abre janela no WhatsApp. Quem paga mais de 24 h depois da última mensagem (depois do lembrete das 23 h, no dia do salário; ou, na faixa, até as 21 h do dia seguinte, que pode passar de 24 h) gera a confirmação do Asaas num momento em que a Sofia não pode escrever. Nenhum modelo do paciente (l. 200) cobre "recebi o seu pagamento". A pessoa pagou e fica esperando; o lembrete de "pagou e não terminou" também supõe janela aberta.
- **Correção:** modelo de utilidade (ex.: `pagamento_recebido`: "Oi, {{nome}}! Recebi o seu pagamento. Agora é só conferir uns dados e escolher o horário." [Vamos lá]), usado só com a janela fechada. Conferir se a página de pagamento do Asaas pode voltar ao WhatsApp com texto pronto. Entra na 3.5 e na lista da Meta.

### 2. A coordenadora perde o jeito de voltar a falar com o paciente depois de 24 h (G · alta)
- **Onde:** arquitetura, l. 210; também l. 74, 106, 114 e 235; `sofia-horario-v1.md`, l. 107.
- **Trecho:** "Saem `convite_pesquisa_allos` e `inicio_contato_allos`, que é genérico (...) e cairia em marketing."
- **Problema:** hoje esse modelo, descrito como "Retorno de um contato que a pessoa pediu", é o convite que reabre a conversa quando a janela já fechou. Na Sofia nova a coordenadora continua precisando escrever ao paciente em casos que levam tempo: comprovante do estorno com o convite para a ligação (l. 235), horários do encontro da neuro (l. 74), horário encontrado depois das 3 rodadas ("Ela fala com você por aqui mesmo"), pagamento que não aparece (l. 114), pagou e não terminou (l. 106). O genérico sai e nenhum específico entra.
- **Correção:** modelos de utilidade para os retornos da coordenadora (ao menos estorno feito, horário encontrado, encontro da neuro, pagamento conferido), com botão que reabre a conversa; ou registrar que, nesses casos, ela usa outro canal. Entra na 3.5 e na lista do que falta escrever.

### 3. O Asaas pede nome e CPF para criar o cliente; a ordem pagamento → dados não fecha (C · alta)
- **Onde:** arquitetura, l. 19, 59, 220 e 228.
- **Trecho:** "nesta ordem: pagamento, dados e contrato, horário." / "Cada paciente é um cliente (nome, CPF, contato)." / "Na venda, o código cria o cliente e a assinatura (...) manda o link da primeira cobrança".
- **Problema:** na API do Asaas, criar cliente exige `name` e `cpfCnpj`, e a assinatura (que é por onde vem a oferta do Pix Automático) é criada para um cliente que já existe (docs.asaas.com/reference/criar-novo-cliente e docs.asaas.com/docs/oferta-automática-de-pix-automático-em-assinaturas-via-api). O CPF só é pedido na etapa 10, depois do pagamento. E "cada paciente é um cliente" não bate com "paga quem está conversando, seja ou não o paciente" nem com o link repassado a outra pessoa: o cliente do Asaas é quem paga.
- **Correção:** decisão do Alan, com a equipe: (a) link de pagamento do Asaas em que o pagador preenche nome e CPF na própria página, sem pergunta no WhatsApp (Conferir se aceita assinatura com Pix Automático); ou (b) uma mensagem antes do link pedindo nome completo e CPF de quem vai pagar, que é uma pergunta a mais antes de cobrar. Trocar "Cada paciente é um cliente" por "cada pagador é um cliente, ligado à ficha do paciente". Pôr em "A equipe levanta antes de implementar".

### 4. `vaga_aberta`: falta dizer o que dispara, quantas vagas há e como a reserva segura a vaga (C · alta)
- **Onde:** arquitetura, l. 22 e 164; textos, l. 215 a 221; pagamento, l. 31.
- **Trecho:** "Quando volta a ter vaga na faixa, `vaga_aberta` vai para todos da fila daquela faixa, e quem responde no prazo tem a vaga garantida." / "uma está reservada pra você até amanhã, às 21h".
- **Problema:** (a) a vaga sai das tags, e Prioridade é calculada sozinha pelo Hamilton (l. 164): basta um terapeuta cair abaixo de 50% dos casos para "voltar a ter vaga". Isso contradiz "as vagas abrem em grupo, quando a Allos traz mais gente". (b) Com 20 pessoas na fila e um terapeuta com 3 casos livres, as 20 ouvem que há uma vaga reservada e garantida para cada uma. (c) Nada conta as reservas abertas ("Tem vaga, sim!" e `vaga_aberta` seguram a vaga até as 21 h do dia seguinte), então quem chega agora pode ouvir "Tem vaga" com gente esperando na fila. (d) A l. 31 do pagamento fala em "segurar a vaga", mas não há mecanismo de reserva.
- **Correção:** definir (1) o disparo: ação da equipe no painel ("abrir N vagas na faixa"), quando entra gente pelo processo seletivo ou pelo banco; ou regra automática com capacidade (casos livres dos terapeutas com Prioridade, e com Novato no R$ 150, menos reservas abertas); (2) `vaga_aberta` só sai quando a capacidade cobre a fila inteira, o que mantém verdadeiro "não existe posição na fila"; (3) enquanto houver fila na faixa, quem chega entra nela; (4) cada reserva desconta da capacidade até vencer.

### 5. Transição: quem foi cadastrado antes da troca fica sem caminho de cobrança, e a mensagem de migração não existe (C · alta)
- **Onde:** arquitetura, l. 118, 382 e 383.
- **Trecho:** "Quem foi cadastrado antes da troca mantém o combinado antigo (primeira sessão gratuita) e segue com a coordenadora até a primeira sessão." / "Pacientes atuais migram para a assinatura do Asaas (...) no vencimento seguinte, com uma mensagem explicando."
- **Problema:** depois da sessão gratuita, quem acerta a primeira mensalidade? A conversa de cobrança sai (l. 118) e a venda nova cobra antes. A "mensagem explicando" sai fora da janela, então precisa de modelo da Meta, que não está na 3.5; não tem texto, não está nos "Textos que ainda vêm" e depende do CPF no Asaas (achado 3). Acontece no dia da virada, com dinheiro de verdade.
- **Correção:** escrever os dois caminhos: (a) depois da sessão gratuita, a mensagem do pagamento (`sofia-pagamento-v1.md`) por um modelo próprio, ou o link mandado pela coordenadora; (b) modelo `migracao_asaas` para os pacientes atuais, com texto, data de envio e quem responde dúvidas. Incluir na 3.5, na seção 7 e na lista de textos.

---

## Gravidade média

### 6. O contato dos 60 dias não sabe de quem ainda não começou por escolha ou por fila (C · média)
- **Onde:** `sofia-contatos-especificacao.md`, l. 184, 188 a 190, 269 e 298; arquitetura, l. 61 e 308; textos, l. 210.
- **Trecho:** "60 dias depois da descoberta." / "C que não começou | Oferta para começar" / "Se ainda fizer sentido começar, me chama aqui que eu te ajudo a achar alguém, na Allos ou fora dela."
- **Problema:** chegam ao dia 60 sem ter começado, por motivo que a Sofia conhece: quem pagou e só começa mais adiante (o exemplo da l. 308 paga em dezembro e começa em março), quem combinou ser chamado perto de uma data distante e quem está na fila do R$ 200 ou R$ 150, a quem a Sofia disse "Quando a vaga abrir, eu te chamo aqui". Todos caem no grupo C e recebem "Você chegou a começar terapia em algum lugar?" e a oferta para começar, na Allos ou fora. Para quem pagou é absurdo, para quem está na fila contradiz a promessa, e a medida compara o "antes" com um "depois" sem terapia.
- **Correção:** para quem tem `comeca_a_partir_de` ou está numa fila no dia 60, o contato espera: sai 60 dias depois da primeira sessão (se começar na Allos) ou 60 dias depois de sair da fila. Ou um grupo D, com texto próprio.

### 7. [Vamos retomar] só sabe voltar à pergunta das clínicas, e só as objeções marcam retomada (C · média)
- **Onde:** textos, l. 130 a 136; arquitetura, l. 56 e 82; objeções, l. 139.
- **Trecho:** "[Vamos retomar], na venda: > E aí, já se decidiu entre as duas clínicas?"
- **Problema:** a retomada combinada vale para qualquer pedido de ser chamada (l. 82), mas `programar_retomada` só existe no prompt das objeções, e a resposta a [Vamos retomar] só prevê quem parou na decisão e quem já tinha escolhido e só podia começar mais adiante. Quem diz "me chama dia 5, quando cair o salário" na mensagem do pagamento, na pergunta das faixas ou na fila volta a "já se decidiu entre as duas clínicas?", que não é onde parou.
- **Correção:** [Vamos retomar] retoma a pergunta pendente da etapa em que a pessoa pediu (como já é nos 60 dias: "as perguntas seguem de onde pararam"); a pergunta das clínicas fica para quem parou na decisão ou nas objeções. Dizer quais etapas têm `programar_retomada` (pagamento, faixas, fila, neuro).

### 8. Prompts e textos que o pacote pressupõe e que não estão escritos nem na lista do que falta (C · média)
- **Onde:** textos, l. 172 e 232; arquitetura, l. 60, 89, 149, 405 e 410; `passo0-conferencia.md`, l. 202; horário, l. 92 e 117.
- **Trecho:** "a resposta vai para o modelo, pelo prompt das faixas" / "Faixas, lista externa, pagamento, dados e horário já estão escritos."
- **Problema:** (a) o prompt das faixas (resposta escrita no lugar do botão; como a fila funciona) está na 3.3 como novo, mas não está nos "Textos que ainda vêm" (l. 410) nem no "O que ainda falta escrever" do passo 0 (l. 202, que também não tem a neuro, já incluída na arquitetura). (b) Pela 2.3 (l. 89), tudo o que a pessoa digita é lido pelo "modelo da etapa", mas não há prompt para pagamento, dados e horário, e o horário depende dele ("o modelo parte dela", "uma pergunta a mais, no máximo"). (c) O texto dos dados não está escrito: só existe a primeira frase ("Recebi o seu pagamento..."); faltam os campos (seção 8), a idade de quem procura para si, a lista da origem e a versão do menor.
- **Correção:** acrescentar à l. 410 e ao passo 0: prompt das faixas; prompt (ou regra única) das etapas de texto fixo para respostas escritas (pagamento, dados, horário); texto dos dados, depois da lista final de campos.

### 9. "Toda a equipe da Clínica Allos também atende aqui" não bate com o perfil "só Clínica Allos" (A · média)
- **Onde:** textos, l. 43; `sofia-fatos-da-allos.md`, l. 31 (fato 13); arquitetura, l. 163; contatos, l. 365; `hamilton-tags.md`, l. 12.
- **Trecho:** "Toda a equipe da Clínica Allos também atende aqui" / "em que clínica atende (Clínica Allos, clínica-escola ou as duas)"
- **Problema:** se o perfil admite quem atende só na Clínica Allos (arquitetura) ou trata as clínicas como exclusivas (contatos: "Clínica Allos ou clínica-escola"), a decisão e o fato 13 ficam falsos. A tag "Atende na Clínica Allos" ("pode receber casos da Clínica Allos") supõe o contrário: todos na clínica-escola, alguns também na Clínica Allos. E o fato 13 ("Atende toda a equipe da Clínica Allos e também...") pode ser lido como a clínica atendendo a equipe.
- **Correção:** perfil com duas opções ("clínica-escola" e "clínica-escola e Clínica Allos"), igual à tag; contatos alinhado. Fato 13: "Na clínica-escola atendem toda a equipe da Clínica Allos e também...". Se houver quem atenda só na Clínica Allos, trocar "Toda a equipe" por algo verdadeiro.

### 10. Regras que os Fatos mandam para os prompts não estão em nenhum prompt (G · média)
- **Onde:** Fatos, l. 118.
- **Trecho:** "É regra de uso, não fato, e fica nos prompts: (...) supervisão citada uma vez por conversa; a Sofia não indica a melhor abordagem; (...) As descrições de cada abordagem são referência do prompt".
- **Problema:** nem a descoberta, nem as objeções, nem a lista da voz (arquitetura, l. 149) têm "supervisão uma vez", "não indica a melhor abordagem" ou as descrições (TCC, psicanálise, humanista, Gestalt, junguiana, sistêmica, que hoje estão na base, seção 3b, com a resposta a "Qual é a melhor pra mim?"). Com "nada é herdado sem estar escrito" (l. 13), somem. "O que é TCC?" vira "não sei com certeza" e talvez chamada à coordenadora (objeções, l. 59).
- **Correção:** pôr as duas regras na lista da voz (3.3) e decidir onde ficam as descrições (bloco de referência nas objeções e na descoberta), ou tirá-las da frase dos Fatos.

### 11. As regras de escrita de hoje que funcionam não estão na lista da voz (G · média)
- **Onde:** arquitetura, l. 13 e 149.
- **Trecho:** "Nada é herdado sem estar escrito aqui. O roteiro de hoje (`roteiro.txt`) (...) não são fonte de nada".
- **Problema:** a 3.3 leva para a voz os limites de hoje ("O que você NÃO faz" e "Assunto que não é da Allos"), mas não as regras de "Como você fala", que corrigiram erros reais: não presumir o gênero antes de saber o nome; sem emoji; nunca escrever raciocínio ou nota sobre a pessoa (já aconteceu); responder todas as perguntas da mensagem; "terapia", e não "conversa" ou "papo"; "associação sem fins lucrativos", e não "ONG"; "estagiário de psicologia", e não "terapeuta não formado"; sem termos internos ("cadastro", "escalar"); apresentar-se uma vez por conversa; resposta curta a cortesia depois do fechamento. Pela l. 13, quem escrever a voz não pode buscá-las no roteiro.
- **Correção:** listar na 3.3 quais dessas regras ficam, ou autorizar "Como você fala" como fonte só para a voz.

### 12. Projeto e prefeitura: três caminhos de hoje ficaram sem saída (G · média)
- **Onde:** arquitetura, l. 52 e 113.
- **Trecho:** "A Sofia confirma o vínculo (...) e, quando o parceiro paga tudo, não fala de valor nenhum." / "Saem (...) `prefeitura` (vira projeto)".
- **Problema:** o roteiro de hoje trata (a) prefeitura fora da lista ou não identificada: chama a coordenadora; (b) vínculo não confirmado (mora na cidade, é parente): explica que é para servidores e oferece o atendimento normal; (c) quem tem direito: servidores, não moradores nem familiares. Na nova, o motivo `prefeitura` sai e nenhum dos três está escrito; também some o registro do vínculo declarado (`vinculo_parceria`).
- **Correção:** projeto não identificado → `outro`, com resumo; vínculo não confirmado → atendimento normal, sem constrangimento; quem tem direito → campo da configuração do projeto; vínculo declarado → registrado no cadastro.

### 13. Projeto custeado pelo parceiro esbarra em "marcação só com pagamento confirmado" (A · média)
- **Onde:** arquitetura, l. 52, 59 e 135; horário, l. 35; textos, l. 19 e 23.
- **Trecho:** "marcação só com pagamento confirmado pelo Asaas" / "{{Paciente}} vai começar terapia com você e já pagou a primeira mensalidade."
- **Problema:** quem vem por projeto pago inteiro pelo parceiro não passa pelo Asaas; pela garantia do código, nunca chega ao horário. A etapa 9 não diz que é pulada, o aviso ao terapeuta afirma que a pessoa pagou, e a mensagem de preço ("A mensalidade é R$ 250...") sai para quem não deveria ouvir valor.
- **Correção:** 3.2: "marcação só com pagamento confirmado pelo Asaas ou com projeto custeado"; etapa 9: projeto custeado pula o pagamento; aviso ao terapeuta sem "já pagou" nesse caso; a configuração do projeto diz quais textos fixos trocam (preço, decisão, pagamento).

### 14. Depois do [Vou chamar], nada acompanha se a primeira sessão foi marcada (C · média)
- **Onde:** horário, l. 22, 39 e 78; arquitetura, l. 108 e 183.
- **Trecho:** "O prazo de 24 horas continua contando até o toque no aviso." / "a chama para se apresentar e confirmar, no prazo combinado (seção 1, Marcação)".
- **Problema:** o toque em [Vou chamar] encerra o prazo, e a pendência fica sem prazo e sem próximo nível (a 3.1 diz que toda pendência tem os dois). Se o terapeuta não chama, a pessoa espera até reclamar (o atalho só serve a quem escreve). Sem data registrada, a confirmação de 2 h depois da sessão não dispara, e o pós-sessão e o pedido do Google não acontecem. A "seção 1, Marcação" da l. 183 não define prazo nenhum.
- **Correção:** prazo e nível depois do toque (ex.: sem data da primeira sessão registrada em 3 dias, ou até o horário reservado, vai para a coordenadora e o supervisor); sem data registrada, a confirmação usa o horário reservado. Corrigir a l. 183.

### 15. Quem cancela a assinatura quando a pessoa para? (C · média)
- **Onde:** Fatos, l. 52 (fato 29); arquitetura, l. 109 e 234.
- **Trecho:** "Não tem fidelidade: avisou, a cobrança para" / "O resto (parar, remarcar, reclamar) continua indo para a coordenadora."
- **Problema:** só a devolução cancela a assinatura (l. 234). Para quem para, ninguém cancela a assinatura nem a autorização do Pix Automático; o Asaas segue cobrando e, no V+7, terapeuta, supervisor e coordenadora recebem "mensalidade em aberto" de quem já saiu. O fato 29 promete que a cobrança para.
- **Correção:** quando o vínculo é encerrado no Hamilton, por qualquer motivo, o código cancela a assinatura (ou a coordenadora, no mesmo passo). Escrever na 3.6 e no modo paciente.

### 16. Não há lembrete para quem para na identificação, no aviso de IA ou na descoberta (C · média)
- **Onde:** arquitetura, l. 107.
- **Trecho:** "Nas outras etapas, também um lembrete só, no mesmo horário da segunda retomada, com o texto de cada etapa".
- **Problema:** há texto de lembrete para decisão, objeções, caminho do valor, pagamento e pagou-e-não-terminou. Não há para quem some na identificação, no aviso (sem tocar em botão) ou no meio da descoberta, as primeiras etapas da lista "na ordem em que se perdem pacientes". A descoberta está "pronta", sem lembrete. Hoje existe o lembrete geral ("A gente começou a conversar e acabou ficando pelo caminho...").
- **Correção:** escrever o lembrete dessas três etapas (ou decidir que não há) e pôr na lista do que falta.

### 17. Menor que só aparece nos dados: falta como entram o responsável, o aceite e o contato (C · média)
- **Onde:** arquitetura, l. 60 e 192; horário, l. 43; Fatos, l. 41 (fato 20).
- **Trecho:** "se ela mostrar um menor de idade, os dados e o contrato passam a ser do responsável (seção 3.4)" / "{{quem chamar}} é o paciente ou, se for menor de idade, o responsável."
- **Problema:** quem conversa e já pagou é o adolescente. A 3.4 só tem um "Conferir". Não está dito quem informa nome, CPF e WhatsApp do responsável, como ele aceita o contrato (fato 20: consentimento dos pais) nem qual número o terapeuta chama: o aviso diz "o responsável", e o número dele nunca foi pedido.
- **Correção:** nos dados, para menor: nome, CPF e WhatsApp do responsável; o link do contrato vai para o responsável (o adolescente repassa, como no pagamento); o terapeuta chama o número do responsável.

### 18. A ideia "mesmo que fora da Allos" vai para a voz sem o limite que a acompanha (A · média)
- **Onde:** arquitetura, l. 138 e 149 (fim); objeções, l. 28 e 43.
- **Trecho:** "E vão para a voz as duas frases (...): o trabalho da Sofia é ajudar a escolher a melhor opção, mesmo que fora da Allos" / objeções: "não diz com palavras suas que ajuda a escolher mesmo fora da Allos, a não ser que ela pergunte".
- **Problema:** a garantia "no máximo duas vezes" (l. 138) depende de o modelo não dizer a ideia com palavras próprias. O limite está só nas objeções (e numa versão do acompanhamento). Com a frase na voz, o modelo da descoberta, do modo paciente ou da neuro recebe a ideia como descrição do trabalho, sem o limite, e pode dizê-la fora da conta.
- **Correção:** a linha da voz que leva a frase leva também o limite ("essa ideia chega à pessoa pelos textos fixos; você não a diz com palavras suas, a não ser que ela pergunte").

### 19. Confirmação da sessão: "o registro no Hamilton não basta", ou basta? (A, com D · média)
- **Onde:** contatos, l. 102, 106, 110 e 345.
- **Trecho:** "O registro no Hamilton não basta. Antes de qualquer contato com o paciente, a Sofia confirma pelo WhatsApp" / "recebe se, nesses três dias, ninguém respondeu à Sofia nem registrou no Hamilton" / "Registro de sessão, para saber se a pendência de confirmação foi resolvida por ali."
- **Problema:** o mesmo arquivo diz que o Hamilton não basta e que o registro no Hamilton resolve. Se o terapeuta já marcou no Hamilton que a sessão aconteceu, perguntar de novo pelo WhatsApp é trabalho a mais e um modelo da Meta pago à toa. A l. 102 ("cuja primeira sessão (...) o terapeuta confirmou") contradiz os três níveis, em que qualquer um confirma.
- **Correção:** "Se o Hamilton já registra que a sessão aconteceu, a pergunta não sai; o 'não basta' vale enquanto o Hamilton registrar a sessão antes de ela acontecer (Conferir da 3.4)". Na l. 102: "a equipe confirmou".

### 20. Quem volta a escrever vai para a apresentação ou retoma de onde parou? (A · média)
- **Onde:** arquitetura, l. 83, 98 e 111; contatos, l. 303.
- **Trecho:** "quem já fez a descoberta e não está em terapia na Allos vai direto para a apresentação" / "permite retomar uma conversa dias depois do ponto em que parou".
- **Problema:** a regra da 2.2 alcança qualquer pessoa que fez a descoberta, inclusive quem parou ontem no pagamento ou nas faixas, e a devolve à apresentação e à decisão. A 3.1 e o reconhecimento dizem que ela retoma pelo estado. A especificação limita a regra a "depois de um fechamento" (60 dias).
- **Correção:** na l. 83: "depois de um fechamento dos 60 dias, ou de X dias sem conversa (sugestão: 30); antes disso, retoma da etapa em que parou".

---

## Gravidade baixa

### 21. "Nenhum nome de pessoa da equipe" e o nome do terapeuta nas mensagens (A · baixa)
- **Onde:** arquitetura, l. 145; horário, l. 13; contatos, l. 149.
- **Trecho:** "nenhum nome de pessoa da equipe nos prompts nem nos textos para paciente".
- **Problema:** ao pé da letra, ou como filtro de saída (como o `sem_nome_da_equipe` de hoje), tira o nome do terapeuta das mensagens em que ele precisa aparecer ("Reservei com {{a Ana}}", "o atendimento com [nome do terapeuta]").
- **Correção:** "exceto o nome do terapeuta da própria pessoa, que entra por marcador nos textos do horário e do pós-sessão".

### 22. Quem pagou e só começa em meses: a marcação segura o horário do terapeuta até lá? (C · baixa)
- **Onde:** arquitetura, l. 61; horário, l. 94 a 103.
- **Trecho:** "a Sofia registra a data, diz que o mês dela só começa a contar na primeira sessão, e a marcação segue".
- **Problema:** a lista curta não diz que parte de `comeca_a_partir_de`; e, se a marcação é agora para março, o horário semanal do terapeuta fica preso por meses, e o aviso diz "a primeira sessão seria {{na quarta, dia 17}}".
- **Correção:** a lista começa na data registrada; decidir se a marcação acontece agora ou perto da data (ex.: retomada duas semanas antes).

### 23. Os Fatos entregam os preços ao modelo, e a 3.2 diz que o modelo nunca escreve preço (A · baixa)
- **Onde:** Fatos, l. 7, 30, 31 e 43; arquitetura, l. 73 e 132.
- **Trecho:** "O modelo recebe só a seção 'Fatos', com os marcadores trocados pelos valores do painel." / "preço e faixa só saem por texto fixo, nunca escritos pelo modelo".
- **Problema:** com os números no prompt, a garantia vira só instrução; nada no código impede o modelo de escrevê-los.
- **Correção:** versão dos Fatos para o modelo sem números ("o valor da mensagem de preço"), ou checagem de saída que barre "R$" em texto do modelo.

### 24. Por quanto tempo "o valor que a pessoa viu" vale? (C · baixa)
- **Onde:** arquitetura, l. 134 e 426; textos, l. 6.
- **Trecho:** "o valor que a pessoa viu fica valendo para ela, mesmo que o painel mude".
- **Problema:** sem prazo, quem viu R$ 250 e volta um ano depois mantém o preço antigo. O art. 30 vincula a oferta como foi feita, e a oferta pode ter validade.
- **Correção:** definir a validade (sugestão: 60 dias depois do primeiro preço mostrado, o que cobre a retomada "mês que vem" e a volta depois dos 60 dias); depois, vale o painel, com a decisão mostrada de novo.

### 25. Mensagem de lista para os horários; o aprovado é botão (B · baixa)
- **Onde:** arquitetura, l. 211; horário, l. 103 e 113.
- **Trecho:** "Mensagem de lista (até 10 opções), para a nota de 1 a 10 e para os horários." / "toque único (botões, e não lista que precisa abrir)".
- **Correção:** na l. 211, só "para a nota de 1 a 10"; horários com botões, até 3.

### 26. Regra de urgência sem lugar na ordem aprovada (A · baixa)
- **Onde:** arquitetura, l. 61 e 104; horário, l. 103; descoberta, l. 115.
- **Trecho:** "Quem disse que é urgente vê primeiro os horários mais próximos."
- **Problema:** a ordem aprovada (restrições fortes, fracas, disponibilidade do terapeuta, impressão da descoberta; "a mesma ordem escolhe os 3 horários") não tem urgência, e nenhum campo a registra (`sinais` tem "pressa", que é outra coisa; quem vai "Só pelo horário" não tem descoberta).
- **Correção:** o Alan decide: tirar a frase, ou pôr "data mais próxima" na ordem para quem disse que é urgente, com campo próprio.

### 27. "É fácil achar horário" vale para o online; o presencial tem poucas vagas (A · baixa)
- **Onde:** descoberta, l. 44; objeções, l. 61; arquitetura, l. 105 e 149; Fatos, l. 38 (17) e 58 (32).
- **Trecho:** "a equipe é grande, e é fácil achar um horário que sirva" / fato 32: "com o atendimento online, praticamente sempre há um horário" / l. 105: "Restrição forte, como presencial, já se resolve antes, nas objeções."
- **Problema:** os prompts tiram a condição do fato 32. Para quem mora em BH e só faz presencial, "é fácil" não tem base (fato 17), e a l. 105 está errada: as objeções só resolvem o presencial fora do alcance da sede.
- **Correção:** nos prompts, "com o atendimento online"; para presencial em BH, o fato 17, sem "é fácil"; corrigir a l. 105.

### 28. O regional da faixa de até R$ 100 sai só pelo DDD; no presencial, o lugar dito vence (A · baixa)
- **Onde:** arquitetura, l. 23 e 26; objeções, l. 103 e 162.
- **Trecho:** "um regional pelo DDD do número" / "pelo lugar que a pessoa disse ou, sem isso, pelo DDD".
- **Correção:** a regra do lugar dito vale também para o regional da faixa de até R$ 100.

### 29. As listas de fora não olham a idade (C · baixa)
- **Onde:** `sofia-lista-de-fora-v2.md`, l. 7, 8 e 56; textos, l. 174 a 182.
- **Trecho:** "Menos de 14 anos: nada na lista (a Allos atende a partir dos 11)."
- **Problema:** para paciente de 11 a 13 anos (idade conhecida quando a terapia é para outra pessoa), a mensagem diz "Separei três lugares que provavelmente cabem no seu bolso" e manda o APOIAR (a partir de 14) e a ABPBE (18 ou mais), que não o atendem.
- **Correção:** filtrar pela idade e, sem lugar que sirva, usar o texto de "nenhuma opção".

### 30. Datas de exemplo com o dia da semana errado (H · baixa)
- **Onde:** horário, l. 13, 31, 35, 64 e 97 a 99.
- **Trecho:** "Quarta, 15h, a partir de 17/12" / "Quinta, 19h, a partir de 18/12" / "Sábado, 10h, a partir de 20/12" / "nesta quarta, dia 17".
- **Problema:** em dezembro de 2026, 16/12 é quarta, 17/12 é quinta, 18/12 é sexta e 20/12 é domingo. Exemplos viram casos de teste, e o erro é justamente o de data que a 3.2 quer evitar. Na l. 64, "Ontem avisei" só é certo com 24 h exatas: se o aviso foi direto, com a janela do terapeuta aberta, depois das 21 h, o modelo de 24 h depois espera até as 9 h e o "ontem" vira anteontem.
- **Correção:** 16/12 (quarta), 17/12 (quinta), 19/12 (sábado); "ontem" escrito pelo código, conforme a data do aviso.

### 31. `online_funciona` diz mais do que a revisão (H · baixa)
- **Onde:** objeções, l. 236.
- **Trecho:** "Uma revisão de 47 estudos, com mais de 3.500 pessoas, comparou terapia por vídeo e presencial".
- **Problema:** no resumo de Fernandez e colegas (2021), os 47 estudos entre grupos (3.564 pessoas) comparam o vídeo com o presencial e com lista de espera; nem todos são vídeo contra presencial. A conclusão (diferença desprezível em relação ao presencial) está certa.
- **Correção:** "Uma revisão de 2021 juntou dezenas de estudos e quase não encontrou diferença de resultado entre terapia por vídeo e presencial."

### 32. Fato 31: "então não há reembolso por convênio" pode ser falso (H · baixa)
- **Onde:** Fatos, l. 54.
- **Problema:** não ter vínculo com plano não impede o reembolso de quem tem plano com livre escolha; depende do plano e de quem atende ter CRP. A frase leva a concluir que nunca há reembolso.
- **Correção:** "A Allos não tem vínculo com plano de saúde. Reembolso depende do plano de cada pessoa." Confirmar com o Alan.

### 33. O fato 30 promete nota fiscal; a arquitetura ainda não sabe se ela sai fácil (A · baixa)
- **Onde:** Fatos, l. 53; arquitetura, l. 406; objeções, l. 202.
- **Trecho:** "A Allos emite nota fiscal para quem pedir." / "Nota fiscal: se sai fácil."
- **Correção:** confirmar antes de ir ao ar; sem confirmação, o fato espera.

### 34. A seção 9 manda a apresentação dizer algo que não está nos Fatos (E · baixa)
- **Onde:** arquitetura, l. 429; Fatos, l. 3.
- **Trecho:** "a apresentação diz que todos passam pela mesma seleção e têm supervisão".
- **Problema:** nenhum fato diz que todos os que atendem passaram pela seleção, e para professores e supervisores pode não ser verdade. Não há registro dessa decisão.
- **Correção:** confirmar com o Alan; se for verdade, vira fato; se não, "quem atende na clínica-escola passou pela seleção".

### 35. [Tô ciente] sem resposta (C · baixa)
- **Onde:** arquitetura, l. 322 a 324.
- **Correção:** escrever, no padrão do [Vou ver] (lembrar como a pendência se resolve), ex.: "Combinado. Quando o pagamento cair, a pendência fecha sozinha."

### 36. [Foi remarcada] sem data fica sem saída (C · baixa)
- **Onde:** contatos, l. 125 e 128 a 133.
- **Problema:** em [Não aconteceu], remarcação sem data chama a coordenadora; em [Foi remarcada], se a resposta não é data, "o modelo do modo equipe responde" e nada mais.
- **Correção:** a mesma regra nos dois; ou, mais leve, a Sofia pergunta a data de novo em 3 dias e só então chama a coordenadora.

### 37. O modelo "Chamado para a coordenadora" não lista todos os chamados (C · baixa)
- **Onde:** arquitetura, l. 205.
- **Problema:** faltam horário que não bate depois de 3 rodadas, [Não posso atender], "ninguém me chamou", problema ou conduta no pós-sessão e no motivo da saída, dúvida que pesa na decisão (objeções, l. 59), parar, remarcar e reclamar do modo paciente, e adulto que não sabia ou não topou. Como o modelo é "específico, já com o conteúdo", o texto que vem precisa cobrir todos.
- **Correção:** completar a lista ou dizer que o motivo entra como variável.

### 38. "Pagou e não terminou": quando vira pendência? (C · baixa)
- **Onde:** arquitetura, l. 106; horário, l. 119.
- **Trecho:** "sem resposta, vira pendência da coordenadora".
- **Correção:** dizer o prazo (ex.: sem resposta até 24 h depois do lembrete).

### 39. "Costuma andar bem rápido" depende de quem entra por último (A · baixa)
- **Onde:** textos, l. 204; arquitetura, l. 357, 420 e 434.
- **Trecho:** "'Costuma andar bem rápido' é verdade enquanto a Allos resolver a fila com frequência (...) A análise semanal mostra a espera das filas".
- **Problema:** a análise semanal "entra por último", então no lançamento não há histórico nem vigia da frase. E o ponto da LGPD pede fila "com prazo", sem prazo máximo definido.
- **Correção:** até a análise existir, alguém confere a espera toda semana (ou a frase sai); definir o prazo máximo na fila.

### 40. Frase do Google: interruptor e conferência sem lugar nem dono (C · baixa)
- **Onde:** arquitetura, l. 427; 3.7 (l. 243) e 3.8.
- **Trecho:** "um interruptor no painel tira a frase na hora, e alguém confere as avaliações uma vez por mês".
- **Correção:** pôr o interruptor na 3.7 e o responsável na 3.8.

### 41. O modo paciente manda "remarcar" para a coordenadora; o fato 27 diz que é direto com o terapeuta (D · baixa)
- **Onde:** arquitetura, l. 109; Fatos, l. 50.
- **Correção:** "remarcar: a Sofia diz que é direto com o terapeuta (fato 27) e só chama a coordenadora se a pessoa não conseguir falar com ele".

### 42. O pós-sessão de adulto marcado por outro adulto vai para quem marcou (C · baixa)
- **Onde:** contatos, l. 37 e 149; horário, l. 55.
- **Problema:** com [Chamar {{paciente}}], o adulto tem número próprio, mas "quer continuar ou prefere conhecer outra pessoa?" vai para quem marcou, que não decide por ele.
- **Correção:** nesse caso, o contato pós-sessão vai para o paciente.

### 43. Criança com menos de 11 anos que só aparece na descoberta (C · baixa)
- **Onde:** descoberta, l. 78 e 121.
- **Problema:** a idade do paciente "entra no mapa" se não apareceu, mas `mudar_caminho` só tem `outro_servico` e `menor_de_idade`.
- **Correção:** acrescentar `menor_11`, ou dizer que o código confere a idade registrada antes de cobrar.

### 44. Troca de terapeuta de quem paga faixa (C · baixa)
- **Onde:** arquitetura, l. 22 e 109.
- **Trecho:** "Os casos de cada faixa vão só para esses terapeutas." / "trocar de terapeuta (vai para a escolha de horário...)".
- **Correção:** decidir se a troca segue Prioridade (e Novato) e o que acontece se não houver terapeuta com a tag (ex.: coordenadora).

### 45. Limiares da análise semanal sem registro de decisão (E · baixa)
- **Onde:** arquitetura, l. 343 e 350.
- **Trecho:** "só com 20 usos ou mais" / "pelo menos 8 pacientes (...) intervalo de 90%".
- **Problema:** não aparecem no passo 0 nem nos blocos de avaliação.
- **Correção:** marcar como proposta, para aprovar quando a análise entrar.

### 46. Aviso de IA na neuro sem decisão registrada, e nenhum aviso para quem não procura atendimento (E · baixa)
- **Onde:** arquitetura, l. 53 e 77; passo 0, l. 236.
- **Problema:** a neuro de hoje não tem aviso; a regra nova não tem registro (a decisão 7 é "o fluxo de hoje"). Estágio, parceria e imprensa conversam com a IA sem aviso.
- **Correção:** levar à conversa da LGPD.

### 47. "Só para quem aceitou o contato dos 60 dias": ninguém aceita (I · baixa)
- **Onde:** arquitetura, l. 23; textos, l. 184; lista de fora, l. 36, 80, 100 e 127; contatos, l. 95.
- **Problema:** a ponte só avisa; o campo é `aviso_60_dias`.
- **Correção:** "só para quem recebeu o aviso dos 60 dias na ponte (`aviso_60_dias`)".

### 48. "Conte a ela" pode ser a coordenadora (I · baixa)
- **Onde:** objeções, l. 59.
- **Trecho:** "chame a coordenadora com a pergunta e conte a ela que alguém da equipe vai responder por ali".
- **Correção:** "e diga à pessoa que alguém da equipe vai responder por ali".

### 49. "Exclusivamente" e, na frase seguinte, outro uso (I · baixa)
- **Onde:** descoberta, l. 5.
- **Trecho:** "serve exclusivamente para ajudá-la a escolher (...) inclusive as duas notas, que servem para saber, daqui a dois meses, como ela está".
- **Correção:** "serve para ajudá-la a escolher a melhor opção e quem vai atender e, daqui a dois meses, saber como ela está" (sujeito à conversa da LGPD).

### 50. "Logo no começo", mas o aviso vem depois da identificação (I · baixa)
- **Onde:** arquitetura, l. 24, 47 e 53.
- **Problema:** a substância já está na conversa da LGPD (`sofia-lgpd-questoes.md`, l. 87); aqui, só a frase da seção 1, que diz outra ordem.
- **Correção:** "Depois da identificação, a Sofia diz..." (ou a ordem que a LGPD decidir).

### 51. "Conversa" não está definida (I · baixa)
- **Onde:** arquitetura, l. 136 a 138; objeções, l. 3 e 73.
- **Problema:** "nenhum argumento se repete na conversa" e "o pitch acontece uma vez por conversa", ao lado de "contando todas as conversas": quem volta depois de um mês recebe o pitch de novo?
- **Correção:** definir (sugestão: por pessoa, enquanto a venda está aberta; recomeça depois de um fechamento ou de 30 dias).

### 52. Linguagem restritiva onde a descrição basta (F · baixa)
- **Onde e correção:**
  - descoberta, l. 11: "Nunca insista: se a resposta não trouxer um número, siga sem ele." → "Se a resposta não trouxer um número, siga sem ele." (a l. 28 já diz isso).
  - descoberta, l. 60: "Nenhuma expressão aparece duas vezes na mesma conversa" → "As expressões e a forma das mensagens variam, como numa conversa de verdade."
  - acompanhamento, l. 31: "Só responda se ela contou algo que pede resposta." → "Quando ela conta algo que pede resposta, responda; senão, registre e deixe o fechamento seguir."

### 53. Marcadores e "texto fixo de hoje" (B · baixa)
- **Onde:** arquitetura, l. 73 e 244; Fatos, l. 30 e 72.
- **Trecho:** "Muda · `{{PRECO_CLINICA_ALLOS}}`: deixa de dizer 'só psicólogos formados'" / "pelo texto fixo de hoje".
- **Problema:** hoje `{{PRECO_CLINICA_ALLOS}}` é só o número (o "só psicólogos formados" está no texto da base), e os Fatos usam nomes novos (`mensalidade_clinica_allos`, `sessao_clinica_allos`...) que a arquitetura não lista. E o valor da neuro hoje é "Referência (não cole literal, varie)", com "Quer que eu marque?", que a Sofia nova não faz.
- **Correção:** tabela de marcadores na 3.7 (nome novo e o que substitui); l. 73: "texto fixo novo, a partir da referência de hoje".

### 54. Referências e restos de versões (B · baixa)
- horário, l. 109: cita "arquitetura, seção 3.1" para o nome da coordenadora; a regra está na 3.2 (l. 128 e 145).
- textos, l. 188: a frase sobre o R$ 150 está no meio da faixa de até R$ 100.
- contatos, l. 89: os campos da descoberta não têm `comeca_a_partir_de` (descoberta, l. 112).
- passo 0, l. 202: "O que ainda falta escrever" sem a neuro e sem as faixas (achado 8).

### 55. A lista de fora mistura versões recusadas e aprovadas (B · baixa)
- **Onde:** lista de fora, l. 3, 19 a 46, 85 e 110.
- **Trecho:** "Status: proposta enviada, esperando aprovação."
- **Problema:** a arquitetura manda buscar ali os textos do presencial e do plano (l. 26), mas o arquivo ainda traz a primeira versão, com IPq e PROVE, que saíram (l. 85), sem marca de superada.
- **Correção:** marcar as seções antigas como superadas, ou pôr os textos aprovados num bloco limpo no topo.

### 56. Fatos: dependências incompletas (B · baixa)
- **Onde:** Fatos, l. 122 a 131.
- **Problema:** faltam fato 17 → textos do presencial ("Na Allos, o presencial é só na sede"); fato 31 → texto do plano; fatos 26 e 28 → pagamento (bolha 2); fato 32 → descoberta ("Restrições práticas") e voz.

### 57. A Casa Emanuel está no fato que vai ao modelo (B · baixa)
- **Onde:** Fatos, l. 16 e 111.
- **Problema:** a condição ("o nome só vai ao ar com a autorização dela") está só na parte da equipe; o fato 4 vai ao modelo com o nome.
- **Correção:** nome fora da versão do modelo até a autorização, ou a condição escrita no próprio fato.

### 58. Respostas da base de hoje que sumiram sem decisão (G · baixa)
- **Onde:** base de hoje, "Por que é mensal e não pago por sessão?" e "Links oficiais"; Fatos sem nenhum dos dois, nem em "O que não entra".
- **Problema:** "por que mensal?" é objeção comum, e a resposta de hoje (horário reservado, previsibilidade, ninguém falta para economizar) não tem lugar; site e Instagram também não.
- **Correção:** fato novo sobre a mensalidade e links no painel, ou registrar que saem.

### 59. Modo equipe: partes do pedido de férias de hoje (G · baixa)
- **Onde:** arquitetura, l. 149 (modo equipe).
- **Problema:** estão as datas, a conversa com o supervisor e o aviso aos pacientes; faltam, do `terapeuta.md`, "outros assuntos vão para a coordenação", mudar ou desistir de um pedido e consultar os pedidos já feitos.
- **Correção:** listar os três.

### 60. O critério da Clínica Allos aparece de três jeitos (A · baixa)
- **Onde:** textos, l. 40; objeções, l. 227; Fatos, l. 26 e 30; arquitetura, l. 254.
- **Trecho:** "mais bem avaliados pelos pacientes" / "Os supervisores e os pacientes avaliam" / "que acumularam boas avaliações".
- **Correção:** depois da decisão da 3.8, um texto só (de preferência o do fato).

### 61. Retomada no fim de semana: o dia pedido ou a segunda-feira? (C · baixa)
- **Onde:** textos, l. 116 e 117.
- **Trecho:** "Dia escrito pela pessoa: esse dia." / "Nunca no fim de semana: passa para a segunda-feira."
- **Correção:** "nunca no fim de semana, a não ser que a própria pessoa peça".

---

## O que conferi e achei consistente

1. Contas de preço: R$ 250 dá R$ 62,50 ou R$ 50 por sessão ("uns R$ 60"); R$ 500, R$ 125 ou R$ 100 ("uns R$ 120"); R$ 200, R$ 50 ("uns R$ 50"); R$ 150, R$ 37,50 ou R$ 30 ("uns R$ 35"); R$ 100, "até R$ 25". Iguais na arquitetura, nos textos, nas faixas e no painel.
2. Tarifas do Asaas: R$ 15,44, R$ 7,97, R$ 6,47 e R$ 4,98 no cartão; percentuais; R$ 99,50, R$ 199 e R$ 398 por mês no Pix. Aprovação direta de 1 em 634, cerca de 0,16%.
3. Horários das retomadas (tabela de 9h, 14h, 23h30 e 2h) e regra das 18h; lembretes no horário da segunda retomada; modelos entre 9h e 21h; tabela de alertas da análise semanal (bate com um intervalo de Wilson de 90%).
4. Regra das duas vezes: todo texto fixo com a ideia "mesmo fora da Allos" tem versão sem ela (segunda retomada, resposta a [Opções fora da Allos], fechamento escrito, lembrete das objeções, fechamentos dos 60 dias).
5. Botões e destinos: decisão, retomadas, lembretes (a), (b) e (c), fila, `vaga_aberta`, pagamento, horário, confirmação da sessão e contatos têm destino; botões dentro de 20 caracteres, com a exceção já tratada do [Chamar {{paciente}}].
6. Sequência do valor (`custo_de_nao_fazer`, `quem_paga_valoriza`, `tabela_honorarios`, fechamento), filtro do banco no caminho do valor e versão do fechamento por caminho: iguais na arquitetura, nas objeções e nos textos.
7. Fluxo da neuro igual ao roteiro de hoje (laudo, 6 a 10 sessões, encontro de apresentação, não reconvidar, `neuro_reuniao`, valor sem negociação).
8. Confirmação da sessão (2 h; terapeuta 24 h; supervisor 3 dias; coordenadora), medida (mesmas pontas antes e depois; regra de "melhorou") e pedidos de avaliação e indicação: iguais na arquitetura, na especificação e no acompanhamento.
9. Tags: as mesmas oito, com as mesmas definições, na arquitetura, em `hamilton-tags.md`, na especificação e no horário.
10. Referências legais: CDC arts. 30, 31, 37 § 2º, 39 IV e 49; Código de Ética arts. 2º (o e l), 7º, 9º e 20 (d, e, f); LGPD arts. 5º XVIII, 6º I e III, 7º IV e 11 II c. A frase da ANS (sessões sem limite desde 2022, com pedido médico) confere com o Idec. Estudos do banco (Flückiger 2018, Arkes e Blumer 1985, Waber 2008, Wood 2016, Shu e Carlson 2014) batem com o que conheço; Fernandez 2021 tem a ressalva do achado 31 (resumo em ifp.nyu.edu).
11. Caminhos de hoje que continuam cobertos: estágio e formação, crise, transcrição de áudio, anexo e comprovante, reconhecimento pelo telefone, limites gerais ("O que você NÃO faz", assunto fora da Allos), retomada depois da coordenadora, trava contra robô, pedido de férias.
12. Nenhum texto para paciente traz "R$ 160", "Menos de 5%", "menos de R$ 50", "100% online" ou "primeira sessão gratuita".

## Resolvidos durante a revisão (mudanças das 05:59 às 06:01)

Estavam na versão que li primeiro e não estão mais: a 3.2 mandava todo arquivo para a equipe, sem a exceção do comprovante; a 3.1 ainda tinha "com a semana de folga" e o prazo "de hoje" do terapeuta; a neuro faltava nos "Textos que ainda vêm"; o valor da neuro era escrito pelo modelo.
