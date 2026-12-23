# O que mudou na Sofia depois do Paulo

Conferido no GitHub (`PauloHenriqueL/sofia_v2`) em 22/12/2026. O ponto de partida é o último commit do
Paulo, `7dacea4`, de 17/12, às 18h19. Os textos foram comparados um a um entre aquele commit e a
versão de 22/12 às 9h22 (`910ef15`); as mensagens novas foram conferidas na versão no ar (`9281d6e`).

## 1. Resumo

| # | O que mudou | Quando | Situação | Quem decidiu, pelo registro do projeto |
|---|---|---|---|---|
| A | Pedido de nome e idade com mensagem pronta | 18/12 | Substituído na terapia em 22/12 pela demanda 2 | Victor (decisão 37) |
| B | Escolha das clínicas: sessões por vídeo e garantia em negrito | 18/12 | **No ar** | Victor (decisão 37) |
| C | Correção: a idade dita no começo quebrava o "Pra confirmar…" | 18/12 | Substituído em 22/12: a mensagem saiu | Achado nos testes |
| D | Fluxo próprio de parcerias: Profectum, Materlândia e Bela Vista de Minas | 18 a 21/12 | **No ar, mas desligado para o público** | Victor (decisão 38), com documento validado pela Thainá |
| E | Vagas de R$ 200 e R$ 150: a conferência passou de 5 minutos para 60 segundos | 22/12 | **No ar**, pela configuração do painel, sem commit | Thainá |
| F | Demandas da venda (seção 4) | 22/12 | **No ar** desde as 10h46. **Testado no simulador em 22/12; as falhas foram corrigidas em 23/12 (seção 7)** | Thainá |

**Sobre a autoria:** todos os commits depois do Paulo saíram da conta `v-rogana`, do Victor, inclusive os
feitos neste computador. O GitHub, sozinho, não mostra quem pediu cada um.

## 2. Os commits, em ordem

| Data | Commit | O que fez |
|---|---|---|
| 18/12 | `df913f4` | Estudo das parcerias: plano, conversas simuladas e versão sugerida. Só documentos |
| 18/12 | `ee9e313` | Pedido de nome e idade pronto, garantia em negrito e CPF mascarado no resumo |
| 18/12 | `9c00fe1` | Plano de parcerias: fluxo próprio, etapa por etapa. Só documentos |
| 18/12 | `907a655` | O pedido de nome e idade sai uma vez por conversa; correção da idade no resumo |
| 18/12 | `ef38387` | O pedido fica só com a segunda frase; plano de parcerias sem o resumo dos dados |
| 18/12 | `e4f13e8` | Plano de parcerias: ajuste no convite aos colegas. Só documentos |
| 18/12 | `7675b1e` | A escolha das clínicas diz que as sessões são por vídeo |
| 18/12 | `64c2d9b` | **O Paulo juntou os sete commits acima à main** (PR 1) |
| 21/12 | `1afa7a7`, `ab43e23` | Sai o CPF do resumo dos dados (PR 2) |
| 21/12 | `cc55501` | Entra no código o fluxo de parcerias |
| 22/12 | `9281d6e` | Demandas da venda, seção 4 (decisão 40) |

**Commits sem efeito no que está no ar,** para quem olhar o histórico: `2d5d9a4` e `cfbb58f` (21/12)
colocaram e tiraram o CPF por extenso no resumo; `ed126da` e `910ef15` (22/12) colocaram e tiraram o
horário antes do pagamento. Deste último ficaram a migração `0005`, com uma tabela sem uso no banco, e o
registro da decisão 39.

## 3. O que mudou de 18 a 22/12, antes das demandas da venda

### A. Pedido de nome e idade

| Antes | Agora |
|---|---|
| Que bom! Qual o seu nome e a sua idade? *(escrito pela IA)* | Pra gente começar, me conta qual é o seu nome e a sua idade, por favor? *(mensagem pronta)* |

Sai uma vez por conversa. Se a pessoa já disse um dos dois, a IA pergunta só o outro. **Em 22/12, a demanda 2 da
seção 4 tirou essa pergunta do começo da conversa.**

### B. Escolha das clínicas

Vale para as duas versões da mensagem, com e sem vídeos. O resto do texto não mudou.

| Antes | Agora |
|---|---|
| Nas duas, você troca de terapeuta quando quiser. E, se não gostar, é só pedir que a gente devolve a primeira mensalidade. | As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário.<br>**Nas duas, você troca de terapeuta quando quiser. E, se não gostar, é só pedir que a gente devolve a primeira mensalidade.** |

### C. Correção no resumo dos dados

Quem dizia a idade no começo da conversa fazia a mensagem "Pra confirmar…" dar erro. Foi corrigido. Em
22/12, essa mensagem saiu do fluxo.

### D. Parcerias

**Desligado para o público:** o interruptor `parceiros_no_ar` está desligado no painel (conferido em
22/12). Só o simulador e os números de teste entram neste fluxo. Quem chega de verdade por um parceiro
continua indo para a coordenadora.

**O que já muda para todos:** a IA reconhece como parceiro quem diz ter o atendimento pago "todo ou em
parte" por uma prefeitura ou empresa parceira.

**O caminho:** confirma que trabalha no parceiro → aviso de IA e sigilo → apresentação → benefício → dados → horário →
a coordenadora marca, porque o Hamilton ainda não cadastra paciente sem mensalidade. Não há pagamento.

| Parceiro | Modelo |
|---|---|
| Profectum | Desconto em folha: a pessoa paga R$ 100 por mês |
| Prefeitura de Materlândia | O parceiro paga tudo |
| Prefeitura de Bela Vista de Minas | O parceiro paga tudo |

**As mensagens próprias das parcerias:**

| Quando | Mensagem |
|---|---|
| Confirma se trabalha lá | Só pra eu confirmar o benefício: você trabalha na Profectum?<br>[Sim, trabalho] [Não trabalho] |
| Sigilo, desconto em folha | Sobre sigilo: nada do que você me contar aqui, nem do que conversar na terapia, vai pra Profectum. Uma vez por mês, ela recebe só números de todo mundo junto, como quantas pessoas estão em terapia, quantas sessões aconteceram e a média das avaliações, sem o nome de ninguém. Como a sua parte é descontada no salário, quem faz o desconto lá sabe que você usa o benefício, mas nada do que acontece na terapia. |
| Sigilo, parceiro que paga tudo | Sobre sigilo: nada do que você me contar aqui, nem do que conversar na terapia, vai pra Prefeitura de Materlândia. Uma vez por mês, ela recebe só números de todo mundo junto, como quantas pessoas estão em terapia, quantas sessões aconteceram e a média das avaliações, sem o nome de ninguém. |
| Pode perguntar ou só pelo horário | Pra eu encontrar o terapeuta certo, você pode escolher entre duas opções:<br><br>*Pode perguntar:* você me conta um pouco sobre você, e eu uso isso exclusivamente pra te ajudar a escolher quem vai te atender.<br><br>*Só pelo horário:* você não precisa contar nada. Eu procuro alguém da equipe com horário que bata com o seu e, depois da primeira sessão, te pergunto como foi.<br><br>Qual você prefere?<br>[Pode perguntar] [Só pelo horário] [Não entendi] |
| Apresentação | A Allos é uma associação sem fins lucrativos, com sede em Belo Horizonte, cuja missão é pesquisar o que torna clínicos excelentes. Não só o ensino é gratuito, mas todos os alunos recebem bolsa para estudar, o que nos permite ser exigentes de verdade com quem atende.<br><br>Currículo aqui conta pouco: atende quem mostrou, na prática, que atende bem. Nossos processos seletivos têm mais de 300 candidatos por vaga, e contamos com acompanhamento de desempenho e supervisões individuais. Os pacientes e os supervisores avaliam cada terapeuta, e quem é mal avaliado sai da equipe.<br><br>Nunca recebemos, de um paciente, uma nota no Google que não fosse 5 estrelas. Dá uma olhada: (link) |
| Benefício, desconto em folha | Pela parceria com a Profectum, você faz terapia na Allos por R$ 100 por mês, descontados direto no seu salário a partir do mês da primeira sessão. As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. *Se você não se sentir bem com quem te atender, dá pra trocar sem custo. E, se não gostar, a gente devolve o primeiro mês.*<br><br>Quer começar?<br>[Quero começar] |
| Benefício, parceiro que paga tudo | Pela parceria com a Prefeitura de Materlândia, a sua terapia na Allos é paga por ela: você não paga nada. As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. *Se você não se sentir bem com quem te atender, dá pra trocar.*<br><br>Quer começar?<br>[Quero começar] |
| Pergunta o valor, desconto em folha | Pra você, são R$ 100 por mês, descontados direto no seu salário a partir do mês da primeira sessão. Não tem boleto, Pix nem nenhum outro valor pra pagar. |
| Pergunta o valor, parceiro que paga tudo | Você não paga nada: a sua terapia é paga pela Prefeitura de Materlândia. Não tem mensalidade, boleto nem Pix. |
| Antes de pedir os dados | Agora só faltam uns dados, e aí a gente acha o seu horário. |
| Não trabalha no parceiro | Entendi. Infelizmente, o benefício da Profectum é só pra quem trabalha lá, então não dá pra oferecer nesse caso. Mas a Allos atende qualquer pessoa fora da parceria, do jeito de sempre. Quer que eu te explique como funciona?<br>[Quero, sim] [Agora não] |
| Segue sem o benefício | Tudo bem! Então você segue pela Allos sem o benefício da Profectum: o atendimento fica fora da parceria, e o valor fica por sua conta, como pra qualquer pessoa. Vou te mostrar como funciona. |
| Quer avaliação neuropsicológica | O benefício da Profectum vale só pra terapia. A avaliação neuropsicológica dá pra fazer na Allos do jeito de sempre, fora da parceria, com o valor por sua conta. Vou te mostrar como funciona. |
| Para o terapeuta: paciente novo | Oi, Ana! Aqui é a Sofia, da Allos. Joana Lima vai começar terapia com você, pela parceria com a Profectum. O pagamento é resolvido pela parceria, então não tem nada pra combinar sobre isso. Reservei o seu horário de quarta-feira, às 15h, e a primeira sessão seria na quarta, dia 13. Chama Joana no WhatsApp, pelo (número dela), pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton. Registre todas as sessões no Hamilton, inclusive as que não aconteceram e contam: é por elas que a gente presta contas à Profectum, só em números.<br>[Vou chamar] [Não posso atender] |
| Depois da sessão, nota de 1 a 10 | E, de 1 a 10, o quanto você indicaria a Allos pra alguém que está procurando terapia? 1 é de jeito nenhum, e 10 é com certeza. |
| Convite para colegas | (abertura) Se você conhece algum colega da Profectum pra quem terapia faria bem, é só encaminhar a próxima mensagem: toca e segura nela e escolhe "Encaminhar". Ela fala só do benefício, nada sobre você. |
| Convite para encaminhar, desconto em folha | *Terapia na Allos, pela parceria com a Profectum*<br><br>Quem trabalha na Profectum pode fazer terapia na Allos por R$ 100 por mês, descontados direto no salário, pela parceria entre as duas.<br><br>As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. Quem atende passou por uma seleção com mais de 300 candidatos por vaga, tem supervisão e é avaliado pelos próprios pacientes. E o que se conversa na terapia fica só entre o paciente e quem atende.<br><br>Pra começar, é só chamar a Sofia, a assistente da Allos, por este link: (link) |
| Convite para encaminhar, parceiro que paga tudo | *Terapia na Allos, pela parceria com a Prefeitura de Materlândia*<br><br>Quem trabalha na Prefeitura de Materlândia pode fazer terapia na Allos sem pagar nada, pela parceria entre as duas.<br><br>As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. Quem atende passou por uma seleção com mais de 300 candidatos por vaga, tem supervisão e é avaliado pelos próprios pacientes. E o que se conversa na terapia fica só entre o paciente e quem atende.<br><br>Pra começar, é só chamar a Sofia, a assistente da Allos, por este link: (link) |
| Lembrete ao terapeuta antes do relatório (*) | Oi, Ana! Aqui é a Sofia, da Allos. No dia 22 sai o relatório da Profectum. Confere se todas as sessões de Joana estão registradas no Hamilton, inclusive as que não aconteceram e contam? |
| Relatório pronto, para a coordenação (*) | Relatório da Profectum pronto: 12 pessoas em atendimento, 40 sessões realizadas. Confira e envie. Nota fiscal do mês: R$ (valor). |
| Pergunta sobre sigilo | Da Allos, a Profectum recebe só números de todo mundo junto, uma vez por mês, sem o nome de ninguém. E o que você conversa na terapia fica só entre você e quem te atende. |
| Pergunta sobre sigilo, desconto em folha | Da Allos, a Profectum recebe só números de todo mundo junto, uma vez por mês, sem o nome de ninguém. Como a sua parte é descontada no salário, quem faz o desconto lá sabe que você usa o benefício, mas nada do que acontece na terapia. O que você conversa fica só entre você e quem te atende. |
| E se sair do parceiro | Se um dia você sair da Profectum, o benefício acaba, mas dá pra continuar a terapia na Allos, fora da parceria, do jeito de sempre. |

(*) O texto existe, mas a rotina que o envia ainda não foi feita. Também ficaram de fora o relatório do
dia 22, a captação das parcerias no Hamilton e a página de detalhes.

### E. Tempo da conferência da vaga

Depois do "Me dá uns minutinhos pra eu ver se tem vaga nesse valor.", a resposta sai em cerca de 1 minuto. Eram 5.
Mudou só o valor na configuração do painel; nenhuma mensagem mudou.

## 4. As demandas da venda, em detalhe

| # | Demanda |
|---|---|
| 1 | A IA não fala a mais nem manda mensagem quebrada |
| 2 | Nome e idade só depois do pagamento, sem "Pra confirmar…" |
| 3 | Menor de 18 anos: avisa do termo, pede o responsável e segue |
| 4 | Presencial: a coordenadora acha o terapeuta pelo painel |
| 5 | R$ 200 e R$ 150: uma conferência de vaga por vez |
| 6 | Aviso de 15 minutos para quem não pagou |
| 7 | Simulador com o papel do terapeuta |
| 8 | Aviso ao terapeuta sobre o termo do menor, enviado à Meta |

**Não muda:** a ordem da venda (paga e depois escolhe o horário), a apresentação da Allos, as clínicas, os
preços e as respostas às objeções. Nomes, datas e horários abaixo são exemplos.

### 1. A IA não fala a mais nem manda mensagem quebrada

Achado conversando com a Sofia no simulador, em 22/12.

| Problema | O que aconteceu | Como fica |
|---|---|---|
| Fala depois da mensagem pronta | Depois de uma mensagem pronta, ela emendou sozinha: "Qual é o WhatsApp de quem vai fazer a terapia, com DDD?" | Depois da mensagem pronta, espera a pessoa |
| Mensagem quebrada | Mandou uma mensagem que era só `{` | Mensagem sem letra, número ou emoji não sai |
| Apresentação repetida | "Oi! Aqui é a Sofia, assistente virtual da Allos." duas vezes | Só na primeira vez |
| CPF pedido de novo | Pediu o nome depois de receber o CPF, que é apagado por segurança, e a pessoa teve que mandar outra vez | Com o nome já dito, gera o pagamento na hora |
| Português errado | "Me passa o nome completo de a sua filha?" | "Me passa o nome completo da sua filha?" |

### 2. Nome e idade só depois do pagamento, sem "Pra confirmar…"

- **Pedido:** fazer menos perguntas no começo e não pedir para a pessoa conferir o que ela acabou de escrever.
- **Como era:** a Sofia pergunta nome e idade no começo e, depois do pagamento, manda "Pra confirmar: Joana Lima, 29 anos. Está tudo certo?".
- **Como fica:** o começo vai direto para o aviso de IA. O nome completo vem junto com o CPF, e a idade, depois do pagamento. Se a pessoa errou algo, é só escrever a correção.

| Quando | Mensagem | |
|---|---|---|
| Escolheu a forma de pagar, e a terapia é para ela | Pra eu gerar o seu pagamento, me passa o seu nome completo e o CPF? | **Nova** |
| Já disse o nome completo antes | Pra eu gerar o seu pagamento, me passa o seu CPF? | Já existia |
| A terapia é para outra pessoa | Pra eu gerar o seu pagamento, me passa o nome completo e o CPF de quem vai pagar? | Já existia |
| Pagou, e a terapia é para ela | Recebi o seu pagamento. Pra eu completar o seu cadastro, qual é a sua idade? | **Nova** |
| Pagou, e a terapia é para outra pessoa | Recebi o seu pagamento. Pra eu completar o cadastro, me passa o nome completo e a idade de quem vai fazer a terapia? | **Nova** |

**Saem:** "Pra gente começar, me conta qual é o seu nome e a sua idade, por favor?" (na terapia) e as três versões do "Pra confirmar…".

### 3. Menor de 18 anos

- **Pedido:** uma regra só para qualquer idade, sem importar quem escreve. Quem pede o termo é o terapeuta.
- **Como era:** criança com menos de 11 anos vai para a coordenadora, e a conversa para quando o menor procura para si.
- **Como fica:** a Sofia avisa do termo, pede o nome completo do responsável e segue. Se o menor não quer dar o nome, ou diz que os pais não podem saber, ela não insiste e chama a coordenadora.

| Quando | Mensagem | |
|---|---|---|
| O próprio menor escreve | Só um aviso: como você tem menos de 18 anos, um responsável precisa assinar um termo de autorização. Me passa o nome completo de um responsável? | **Nova** |
| Outra pessoa escreve por ele | Só um aviso: como Rafael tem menos de 18 anos, um responsável precisa assinar um termo de autorização. Me passa o nome completo do responsável? Se for você, pode mandar o seu. | **Nova** |
| Para o terapeuta, junto com o aviso de paciente novo | Um aviso sobre Rafael Lima: o paciente é menor de idade, tem 15 anos, e o responsável informado foi Cláudia Lima. Antes da primeira sessão, você precisa pedir o termo de autorização assinado. | **Nova** |

### 4. Presencial

- **Pedido:** dificultar o presencial. A Sofia não sabe quem pode atender na sede, então quem acha é a coordenadora.
- **Como era:** a Sofia procura sozinha entre os terapeutas marcados como presencial no Hamilton.
- **Como fica:** ela tenta o online uma vez. Se a pessoa insistir, junta os dias, a clínica, o nome e a idade e abre um pedido no painel. A coordenadora escolhe terapeuta, dia e hora e toca em **Enviar** ou **Não achei**. A pessoa só paga depois de aceitar o horário.
- **O horário não fica preso** até ela pagar. Se alguém ocupar antes, o pedido volta para a coordenadora.

| Quando | Mensagem | |
|---|---|---|
| Pediu presencial | O nosso atendimento é online, por vídeo. Uma revisão de 47 estudos, com mais de 3.500 pessoas, comparou terapia por vídeo e presencial e quase não encontrou diferença no resultado. Presencial, a gente só tem na sede, em Belo Horizonte, com poucos horários, e costuma ter fila. Pode ser online?<br>[Pode ser online] [Prefiro presencial] | **Nova** |
| Insistiu | Entendi. O presencial é só na nossa sede, na Rua Rio Negro, 1048, no Barroca, em Belo Horizonte. São poucos horários, costuma ter fila, e quem vê se tem terapeuta disponível lá é a coordenadora da clínica. Em que dias e horários daria pra ir até a sede? Por exemplo: "terça ou quinta, à noite". | **Nova** |
| Disse os dias, e o pedido foi para a coordenadora | Passei os seus horários pra coordenadora da clínica. Se ela achar um terapeuta pra você na sede, eu te chamo aqui. Só não consigo te dizer se vai ter, nem quando. Se quiser começar logo, dá pra ser online, no horário que servir melhor.<br>[Começar online] [Vou esperar] [Opções fora da Allos] | **Nova** |
| Vai esperar | Combinado. Se mudar de ideia, é só me escrever, que a gente começa online. | **Nova** |
| A coordenadora achou | Boa notícia! A coordenadora da clínica achou um horário presencial pra você, na nossa sede (Rua Rio Negro, 1048, no Barroca): quarta-feira, às 15h, com a Ana. Serve pra você? Se não der, me diz outros dias, que eu passo pra ela.<br>[Serve] [Prefiro online] | **Nova** |
| A coordenadora não achou | A coordenadora da clínica procurou, e agora não tem terapeuta disponível na sede nos seus horários. Dá pra começar online, no horário que servir melhor, ou continuar na fila do presencial. Se preferir, te mostro opções fora da Allos.<br>[Começar online] [Continuar na fila] [Opções fora da Allos] | **Nova** |
| Já pagou, e a coordenadora ainda procura | Recebi o seu pagamento. A coordenadora da clínica ainda está procurando o seu horário na sede, e eu te chamo aqui assim que tiver resposta. Se preferir, dá pra começar online ou receber o seu dinheiro de volta.<br>[Vou esperar] [Começar online] [Quero a devolução] | **Nova** |
| Aceitou o horário, e falta pagar | Pra começar, é só pagar a primeira mensalidade, de R$ 250. E, se não gostar, a gente devolve. | **Nova** |
| Pagou, e o horário já foi ocupado | O seu pagamento caiu, e a sua vaga está garantida. Só que aquele horário já foi preenchido. Vamos escolher outro: em que dias e períodos costuma ficar melhor? | **Nova** |

### 5. R$ 200 e R$ 150

- **Como era:** pedir a vaga de novo enquanto a Sofia confere fazia o "Tem vaga, sim!" sair várias vezes.
- **Como fica:** uma conferência por vez. Pedir de novo repete só "Me dá uns minutinhos…". Pedir o outro valor troca a conferência. Nenhuma mensagem muda.
- **Tempo da conferência:** passou de 5 minutos para 60 segundos em 22/12, pelo painel. **Isso já está no ar.**

### 6. Aviso de 15 minutos

- **Pedido:** não deixar a conversa esfriar quando a pessoa não paga.
- **Como era:** só existe o lembrete do dia seguinte, que continua.
- **Como fica:** 15 minutos depois da última mensagem dela, uma vez só, conforme onde parou.

| Quando | Mensagem | |
|---|---|---|
| Não escolheu como pagar | Pra garantir a sua vaga, falta só o pagamento. Como prefere pagar?<br>[Pix Automático] [Pix todo mês] [Cartão] | **Nova** |
| Não mandou o CPF | Pra eu gerar o pagamento, falta só o CPF de quem vai pagar. | **Nova** |
| Recebeu o link e não pagou | Ainda não recebi a confirmação do seu pagamento. Se precisar, o link está aqui: (link) | **Nova** |
| O mesmo, no Pix Automático, seguido do código para copiar | Ainda não recebi a confirmação do seu pagamento. Se precisar, o Pix está aqui embaixo. | **Nova** |

### 7. Simulador com o papel do terapeuta

- **Pedido:** testar de verdade, no painel.
- **Como fica:** o botão **Abrir como terapeuta de teste** mostra os avisos que o terapeuta receberia, com o texto e os botões. Nada sai para um WhatsApp de verdade, e as vagas de teste não ocupam as reais.

### 7a. Falhas no pagamento, achadas na revisão

| Problema | Como ficou |
|---|---|
| Se o Hamilton falhasse uma vez, a Sofia parava de conferir o pagamento, e quem pagou só era visto ao escrever | A conferência continua até o pagamento aparecer |
| Quem dizia "já paguei" ficava sem conferência se o Hamilton falhasse naquela hora | A coordenadora é avisada |
| Com a vaga de R$ 200 ou R$ 150 vencida, a pessoa mandava o CPF e ficava sem resposta | A Sofia confere a vaga de novo |

### 8. Mensagem enviada à Meta

O WhatsApp exige aprovação para a Sofia puxar conversa com o terapeuta. O aviso do termo do menor de idade foi enviado em 22/12 e está em análise. **Até ser aprovado e marcado no painel, ele não sai para o terapeuta.**

## 5. O fluxo inteiro, como está no ar

### Caminho 1: terapia online, para si

As respostas da pessoa são exemplos.

| Quem | Mensagem | |
|---|---|---|
| Joana | Oi | |
| Sofia | Oi! Aqui é a Sofia, assistente virtual da Allos. Como posso te ajudar? | Já existia |
| Joana | queria fazer terapia | |
| Sofia | Antes de seguir: eu sou uma inteligência artificial. Como a Allos leva a sério os seus dados, você tem a opção de não me contar nada sensível. Os detalhes estão aqui: (link) | Já existia |
| Sofia | Pra eu encontrar o terapeuta certo, você pode escolher entre duas opções:<br><br>*Pode perguntar:* você me conta um pouco sobre você, e eu uso isso exclusivamente pra te ajudar a escolher a melhor opção e quem vai te atender.<br><br>*Só pelo horário:* você não precisa contar nada. Eu procuro alguém da equipe com horário que bata com o seu e, depois da primeira sessão, te pergunto como foi.<br><br>Qual você prefere?<br>[Pode perguntar] [Só pelo horário] [Não entendi] | Já existia |
| Joana | [Só pelo horário] | |
| Sofia | A Allos é uma associação sem fins lucrativos, com sede em Belo Horizonte, cuja missão é pesquisar o que torna clínicos excelentes. Não só o ensino é gratuito, mas todos os alunos recebem bolsa para estudar, o que nos permite ser exigentes de verdade com quem atende.<br><br>Currículo aqui conta pouco: atende quem mostrou, na prática, que atende bem. Nossos processos seletivos têm mais de 300 candidatos por vaga, e contamos com acompanhamento de desempenho e supervisões individuais. Os pacientes e os supervisores avaliam cada terapeuta: quem é mal avaliado sai da equipe, e quem acumula boas avaliações passa a atender também na Clínica Allos.<br><br>Nunca recebemos, de um paciente, uma nota no Google que não fosse 5 estrelas. Dá uma olhada: (link) | Já existia |
| Sofia | Quer ver as opções e os valores?<br>[Quero ver as opções] | Já existia |
| Joana | [Quero ver as opções] | |
| Sofia | Você pode escolher entre duas clínicas:<br><br>*Clínica Allos* · R$ 500 por mês, uns R$ 120 por sessão<br>Aqui você garante que quem te atende é professor, supervisor ou um dos mais bem avaliados pelos pacientes entre os estagiários e os alunos da nossa pós-graduação.<br><br>*Clínica-escola* · R$ 250 por mês, uns R$ 60 por sessão<br>Toda a equipe da Clínica Allos também atende aqui, junto com os estagiários e os alunos da pós que passaram há pouco pelo processo seletivo. Por isso, eles ainda não acumularam avaliações suficientes pra entrar lá.<br><br>As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário.<br>*Nas duas, você troca de terapeuta quando quiser. E, se não gostar, é só pedir que a gente devolve a primeira mensalidade.*<br><br>Pra começar, qual faz mais sentido pra você?<br>[Clínica Allos] [Clínica-escola] [Opções fora da Allos] | Mudou em 18/12 |
| Joana | [Clínica-escola] | |
| Sofia | Pra começar, é só pagar a primeira mensalidade, de R$ 250. Assim que o pagamento cair, você escolhe o horário. E, se não gostar, a gente devolve. | Já existia |
| Sofia | Como prefere pagar? No Pix Automático, você autoriza uma vez – no app do banco – e os próximos meses saem sozinhos. Dá pra cancelar quando quiser, pelo próprio app.<br>[Pix Automático] [Pix todo mês] [Cartão] | Já existia |
| Joana | [Cartão] | |
| Sofia | Pra eu gerar o seu pagamento, me passa o seu nome completo e o CPF? | **Nova** |
| Joana | Joana Lima, (CPF) | |
| Sofia | Aqui está o link: (link). Nos próximos meses, a cobrança cai sozinha no cartão. | Já existia |
| | *O pagamento cai* | |
| Sofia | Recebi o seu pagamento. Pra eu completar o seu cadastro, qual é a sua idade? | **Nova** |
| Joana | 29 | |
| Sofia | Agora vamos achar o seu horário. Em que dias e períodos costuma ficar melhor pra você? Por exemplo: "terça ou quinta, à noite". | Já existia |
| Joana | quarta à tarde | |
| Sofia | Achei estes horários pra você:<br>1. Quarta, 14h, a partir de 13/01<br>2. Quarta, 15h, a partir de 13/01<br>3. Quarta, 16h, a partir de 13/01<br><br>Se nenhum der, é só me falar, que eu busco outras opções.<br>[Quarta, 14h] [Quarta, 15h] [Quarta, 16h] | Já existia |
| Joana | [Quarta, 15h] | |
| Sofia | Reservei com a Ana o horário de quarta-feira, às 15h, que ela tem livre na agenda. Já passei o seu contato pra ela, e ela vai te chamar no WhatsApp, pelo número dela, pra se apresentar e confirmar com você. Se não der pra começar já nesta quarta, dia 13, vocês combinam a melhor data. | Já existia |
| Sofia, para o terapeuta | Oi, Ana! Aqui é a Sofia, da Allos. Joana Lima vai começar terapia com você e já pagou a primeira mensalidade. Reservei o seu horário de quarta-feira, às 15h, e a primeira sessão seria nesta quarta, dia 13. Chama Joana no WhatsApp, pelo (número dela), pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton.<br>[Vou chamar] [Não posso atender] | Já existia |
| Terapeuta | [Vou chamar] | |
| Sofia, para o terapeuta | Combinado. Depois de combinar a primeira sessão com Joana, me conta aqui o dia que ficou, ou marca no Hamilton. | Já existia |

**Se a pessoa toca em [Pode perguntar],** a Sofia conversa sobre o que a trouxe antes da apresentação. Essa parte não tem mensagem fixa e não muda.

**Se ela não quer pagar antes de conhecer,** a resposta continua sendo pela Allos:

| Assunto | Mensagem |
|---|---|
| Devolução | No pior caso, você não gosta, me fala aqui e recebe de volta a primeira mensalidade, sem prazo e sem precisar se explicar. |
| Troca de terapeuta | E, se o problema for com o terapeuta, você troca quando quiser, sem custo: é só escolher outro horário, com outra pessoa da equipe. |
| Quem atende | Na Allos, quem recebe avaliações ruins dos supervisores e dos pacientes sai da equipe, e quem acumula boas avaliações passa a atender também na Clínica Allos. Na clínica-escola, além dessas pessoas, atende quem foi aprovado há pouco na nossa seleção e ainda tem poucas avaliações. |

### Caminho 2: outras formas de pagar

| Quando | Mensagem | |
|---|---|---|
| [Pix todo mês] | Aqui está o link: (link). Nos próximos meses, eu te mando o Pix aqui, no dia do vencimento. O pagamento se confirma sozinho, sem você precisar mandar comprovante. | Já existia |
| [Pix Automático], depois do QR e do código para copiar | Na hora de pagar, o app do banco vai pedir pra você autorizar os próximos meses. O pagamento se confirma sozinho, sem você precisar mandar comprovante. | Já existia |

### Caminho 3: não pagou, ou disse que pagou

| Quando | Mensagem | |
|---|---|---|
| 15 minutos, com o link | Ainda não recebi a confirmação do seu pagamento. Se precisar, o link está aqui: (link) | **Nova** |
| No dia seguinte, sem escolher a forma | Oi, Joana! Falta só você escolher como prefere pagar a primeira mensalidade, de R$ 250.<br>[Pix Automático] [Pix todo mês] [Cartão] | Já existia |
| No dia seguinte, com o link | Oi, Joana! O link da primeira mensalidade continua aqui: (link). Assim que o pagamento cair, você já escolhe o horário. | Já existia |
| Disse "já paguei", e não apareceu | O seu pagamento ainda não apareceu por aqui. Se não aparecer, a coordenadora da clínica confere e fala com você. Enquanto isso, vamos seguindo. | Já existia |
| O pagamento caiu dias depois | Oi, Joana! Aqui é a Sofia, da Allos. Recebi o seu pagamento. Agora só faltam uns dados, e aí a gente acha o seu horário.<br>[Vamos lá] | Já existia |

Quem diz "já paguei" segue para a idade e o horário, e a coordenadora confere se o pagamento não aparecer.

### Caminho 4: terapia para outro adulto

Igual ao caminho 1 até o pagamento.

| Quem | Mensagem | |
|---|---|---|
| | *O pagamento cai* | |
| Sofia | Recebi o seu pagamento. Pra eu completar o cadastro, me passa o nome completo e a idade de quem vai fazer a terapia? | **Nova** |
| Joana | Rafael Lima, 45 | |
| Sofia | Pra se apresentar, o terapeuta pode chamar Rafael direto ou falar primeiro com você. O que você prefere?<br>[Chamar Rafael] [Falar comigo] | Já existia |
| Joana | [Chamar Rafael] | |
| Sofia | Qual é o WhatsApp de Rafael? | Já existia |
| Joana | (número dele) | |
| Sofia | Agora vamos achar o horário de Rafael. Em que dias e períodos costuma ficar melhor? Por exemplo: "terça ou quinta, à noite". | Já existia |
| | *Lista e escolha, como no caminho 1* | |
| Sofia | Reservei com a Ana o horário de quarta-feira, às 15h, que ela tem livre na agenda. Já passei pra ela o contato de Rafael, e ela vai chamar Rafael no WhatsApp, pelo número dela, pra se apresentar e confirmar o horário. Se não der pra começar já nesta quarta, dia 13, os dois combinam a melhor data. | Já existia |

### Caminho 5: menor de idade

Igual ao caminho 1 até o pagamento.

| Quem | Mensagem | |
|---|---|---|
| Sofia | Recebi o seu pagamento. Pra eu completar o seu cadastro, qual é a sua idade? | **Nova** |
| Rafael | 15 | |
| Sofia | Só um aviso: como você tem menos de 18 anos, um responsável precisa assinar um termo de autorização. Me passa o nome completo de um responsável? | **Nova** |
| Rafael | Cláudia Lima, minha mãe | |
| Sofia | Agora vamos achar o seu horário. Em que dias e períodos costuma ficar melhor pra você? Por exemplo: "terça ou quinta, à noite". | Já existia |
| | *Lista, escolha e reserva, como no caminho 1. O terapeuta recebe o aviso de paciente novo e, em seguida:* | |
| Sofia, para o terapeuta | Um aviso sobre Rafael Lima: o paciente é menor de idade, tem 15 anos, e o responsável informado foi Cláudia Lima. Antes da primeira sessão, você precisa pedir o termo de autorização assinado. | **Nova** |

### Caminho 6: presencial

| Quem | Mensagem | |
|---|---|---|
| Joana | vocês atendem presencial? | |
| Sofia | O nosso atendimento é online, por vídeo. Uma revisão de 47 estudos, com mais de 3.500 pessoas, comparou terapia por vídeo e presencial e quase não encontrou diferença no resultado. Presencial, a gente só tem na sede, em Belo Horizonte, com poucos horários, e costuma ter fila. Pode ser online?<br>[Pode ser online] [Prefiro presencial] | **Nova** |
| Joana | [Prefiro presencial] | |
| Sofia | Entendi. O presencial é só na nossa sede, na Rua Rio Negro, 1048, no Barroca, em Belo Horizonte. São poucos horários, costuma ter fila, e quem vê se tem terapeuta disponível lá é a coordenadora da clínica. Em que dias e horários daria pra ir até a sede? Por exemplo: "terça ou quinta, à noite". | **Nova** |
| Joana | quarta à tarde | |
| | *Se faltar, ela escolhe a clínica* | |
| Sofia | Me passa o seu nome completo e a sua idade? | Já existia |
| Joana | Joana Lima, 29 | |
| Sofia | Passei os seus horários pra coordenadora da clínica. Se ela achar um terapeuta pra você na sede, eu te chamo aqui. Só não consigo te dizer se vai ter, nem quando. Se quiser começar logo, dá pra ser online, no horário que servir melhor.<br>[Começar online] [Vou esperar] [Opções fora da Allos] | **Nova** |
| Joana | [Vou esperar] | |
| Sofia | Combinado. Se mudar de ideia, é só me escrever, que a gente começa online. | **Nova** |
| | *No painel, a coordenadora escolhe Ana, quarta, 15h, e toca em Enviar* | |
| Sofia | Boa notícia! A coordenadora da clínica achou um horário presencial pra você, na nossa sede (Rua Rio Negro, 1048, no Barroca): quarta-feira, às 15h, com a Ana. Serve pra você? Se não der, me diz outros dias, que eu passo pra ela.<br>[Serve] [Prefiro online] | **Nova** |
| Joana | [Serve] | |
| Sofia | Pra começar, é só pagar a primeira mensalidade, de R$ 250. E, se não gostar, a gente devolve. | **Nova** |
| Sofia | Como prefere pagar? No Pix Automático, você autoriza uma vez – no app do banco – e os próximos meses saem sozinhos. Dá pra cancelar quando quiser, pelo próprio app.<br>[Pix Automático] [Pix todo mês] [Cartão] | Já existia |
| Joana | [Cartão] | |
| Sofia | Pra eu gerar o seu pagamento, me passa o seu CPF? | Já existia |
| Joana | (CPF) | |
| Sofia | Aqui está o link: (link). Nos próximos meses, a cobrança cai sozinha no cartão. | Já existia |
| | *O pagamento cai* | |
| Sofia | Reservei com a Ana o horário de quarta-feira, às 15h, que ela tem livre na agenda. Já passei o seu contato pra ela, e ela vai te chamar no WhatsApp, pelo número dela, pra se apresentar e confirmar com você. Se não der pra começar já nesta quarta, dia 13, vocês combinam a melhor data. | Já existia |
| Sofia, para o terapeuta | Oi, Ana! Aqui é a Sofia, da Allos. Joana Lima vai começar terapia com você e já pagou a primeira mensalidade. Reservei o seu horário de quarta-feira, às 15h, presencial, na sede, e a primeira sessão seria nesta quarta, dia 13. Chama Joana no WhatsApp, pelo (número dela), pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton.<br>[Vou chamar] [Não posso atender] | Já existia |

### Caminho 7: não cabe no bolso

| Quem | Mensagem | |
|---|---|---|
| Joana | [Opções fora da Allos] | |
| Sofia | Claro. Meu trabalho é te ajudar a escolher a melhor opção pra você, mesmo que seja fora da Allos. Pra eu te indicar o lugar certo, preciso entender o motivo: o que te fez querer procurar fora? | Já existia |
| Joana | é o valor | |
| | *A Sofia fala do valor da terapia. Essa parte não muda* | |
| Sofia | Se, pensando bem, a clínica-escola fizer sentido pra você, é só tocar nela. Se não, vou só te perguntar a faixa de preço que cabe no seu bolso, e te mostro as outras opções.<br>[Clínica-escola] [Quero outras opções] | Já existia |
| Joana | [Quero outras opções] | |
| Sofia | Tudo bem. Qual dessas faixas cabe no seu bolso? Por sessão, dá uns R$ 50, R$ 35 ou até R$ 25.<br>[R$ 200 por mês] [R$ 150 por mês] [Até R$ 100 por mês] | Já existia |
| Joana | [R$ 200 por mês] | |
| Sofia | Me dá uns minutinhos pra eu ver se tem vaga nesse valor. | Já existia |
| | *Cerca de 1 minuto depois, com vaga* | |
| Sofia | Tem vaga, sim! Na clínica-escola, fica R$ 200 por mês pra você. Nessa faixa, às vezes forma fila, porque a procura é maior do que a gente consegue atender. No seu caso, você não vai precisar esperar. | Já existia |
| Sofia | Pra começar, é só pagar a primeira mensalidade, de R$ 200. Assim que o pagamento cair, você escolhe o horário. E, se não gostar, a gente devolve. | Já existia |
| Sofia | A vaga nesse valor fica reservada pra você até amanhã, às 21h. | Já existia |
| Sofia | Como prefere pagar? No Pix Automático, você autoriza uma vez – no app do banco – e os próximos meses saem sozinhos. Dá pra cancelar quando quiser, pelo próprio app.<br>[Pix Automático] [Pix todo mês] [Cartão] | Já existia |
| | *Segue como no caminho 1* | |

**Sem vaga nesse valor:**

| Quem | Mensagem | |
|---|---|---|
| Sofia | Agora não tem vaga nesse valor. A procura por essa faixa é maior do que a gente consegue atender de uma vez, então forma fila, mas ela costuma andar bem rápido. Você já entra nela e só paga quando a sua vaga abrir. Aí eu te chamo aqui. Se preferir começar logo, no valor normal da clínica-escola, R$ 250 por mês, não tem fila.<br>[Fico na fila] [R$ 250, sem fila] [Opções fora da Allos] | Já existia |
| Joana | [Fico na fila] | |
| Sofia | Combinado. Quando a vaga abrir, eu te chamo aqui. | Já existia |

## 6. Fora do código

**Meta, em 22/12:** seis modelos de mensagem foram enviados para análise. Só um é usado pelas demandas da seção 4:

| Modelo | Uso |
|---|---|
| `paciente_menor_de_idade` | **Usado na demanda 3** |
| `confirmar_horario`, `pode_chamar`, `pode_chamar_em_conferencia`, `horario_liberado`, `pagamento_recebido_horario` | Sem uso hoje |

A Meta mudou o `confirmar_horario` para marketing, e foi pedida a revisão da categoria.

## 7. Testes no simulador, em 22/12

Doze conversas escritas à mão, com a IA de verdade, o Hamilton e o Asaas no modo de teste. Os pagamentos foram por cartão.

| Caso | Resultado |
|---|---|
| Terapia para si, do início ao aviso do terapeuta | Funcionou |
| A mãe paga | Funcionou, com a falha 4 |
| Paciente de 15 anos: responsável e aviso do termo ao terapeuta | Funcionou, com a falha 1 no caminho |
| Terapia para o marido | Funcionou |
| Vaga de R$ 200 e de R$ 150: resposta em até 2 minutos, sem repetir | Funcionou até a forma de pagar; pagamento não feito |
| Aviso de 15 minutos sem pagar, e "já paguei" sem o pagamento aparecer | Funcionou |
| Presencial: pedido, coordenadora acha no painel, pessoa aceita e paga | Funcionou, com a falha 6 |
| Pagou enquanto o presencial é procurado, e pede a devolução | Funcionou |
| Terapeuta não pode atender | Funcionou: a coordenadora é avisada |
| Profectum | Foi até a escolha do horário; daí em diante, a coordenadora marca, porque o Hamilton ainda não cadastra paciente sem mensalidade |

### Falhas encontradas, corrigidas em 23/12

Conferidas com a IA imitada. Falta ver a Sofia respondendo com a IA de verdade nas falhas 1, 2, 3 e 5.

| # | Gravidade | O que acontecia | Como ficou |
|---|---|---|---|
| 1 | Alta | A pessoa tocava num horário que acabou de ser ocupado, e a Sofia dizia "vou seguir com esse horário", sem reservar | A IA fica sabendo que o horário não foi reservado e quais ainda restam, e pede outro |
| 2 | Média | Depois do link, "dá pra trocar pra cartão?" recebia "Você prefere Clínica Allos ou clínica-escola?" | A pessoa troca a forma de pagar: a Sofia pede o CPF de novo e manda outro link |
| 3 | Média | Uma dúvida antes de ver os valores fazia a Sofia perguntar "Qual das duas opções?", sem ter mostrado nenhuma | Antes dos valores, ela responde e pergunta se a pessoa quer ver as opções |
| 4 | Média | Quando outra pessoa pagava, a Sofia pedia nome e idade sem dizer que recebeu o pagamento | Ela diz que recebeu. Três textos novos, juntando frases aprovadas, **a revisar** pela equipe |
| 5 | Baixa | "Vocês atendem presencial?" na primeira mensagem recebia só "Como posso te ajudar?" | Ela responde à pergunta e mostra as opções |
| 6 | Baixa | No presencial, a confirmação do horário para a pessoa não dizia que é na sede | Sai "às 15h, presencial, na sede" |
| 7 | Baixa | A Sofia oferecia 25/12, Natal, como primeira data | Feriado nacional passa para a semana seguinte |

**Não testado:** Pix, pagamento das vagas de R$ 200 e R$ 150, Clínica Allos, "Não achei" no presencial, entrevista até o fim e envio pelo WhatsApp de verdade.

## 8. O que falta

1. Testar com a IA de verdade as falhas 1, 2, 3 e 5 da seção 7, e a equipe revisar os três textos da falha 4.
2. A Meta aprovar o aviso do menor de idade, e a equipe marcá-lo no painel.
3. Ainda não começou: cadastro de mais de uma pessoa e reconhecer a Profectum no meio da conversa.
