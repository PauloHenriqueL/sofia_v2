# Sofia · medida e contatos de acompanhamento

**Para a equipe.** O que o sistema envia, quando e para quem, nos três momentos que envolvem a medida: a descoberta, o contato depois da primeira sessão e o contato dos 60 dias. O que o modelo escreve está nos prompts `sofia-descoberta.md` e `sofia-acompanhamento.md`. Os nomes de ferramentas, campos e modelos são provisórios.

## 1. Visão geral

### Quando a Sofia procura o paciente

1. Na conversa da venda, que inclui a descoberta.
2. Depois da primeira sessão, uma vez só, quando a equipe confirma que ela aconteceu.
3. Aos 60 dias da descoberta, só quando a terapia é para quem escreve. Para quem ainda esperava para começar, 60 dias depois da primeira sessão ou da saída da fila (seção 4).

Depois de uma troca de terapeuta, não há novo contato depois da sessão, e o contato dos 60 dias não tem outro lembrete além do previsto aqui: assim, a pessoa não recebe mensagens demais. A Sofia também inicia contato na retomada combinada, no aviso de vaga aberta nas faixas, no aviso de pagamento recebido com a janela fechada e no Pix do mês (arquitetura, seção 3.2). Em qualquer momento, ela responde a quem a procura.

### O que se mede

Só quando a terapia é para quem escreve. Quando é para outra pessoa, não há notas nem contato dos 60 dias: a conversa cuida só do encaminhamento e da venda.

- **Nota geral:** de 1 (muito mal) a 10 (muito bem), como a pessoa tem se sentido na última semana. No começo da descoberta e aos 60 dias.
- **Formulação:** o que trouxe a pessoa, dito pela Sofia e confirmado por ela, no fim da descoberta.
- **Nota do problema:** de 1 (nada) a 10 (muito), quanto aquilo afetou a pessoa na última semana. No fim da descoberta e aos 60 dias.
- **Formulação nova:** aos 60 dias, se o mais importante trabalhado na terapia foi outra coisa, com a nota de agora e a nota de como estava dois meses antes.

Serve para saber como a pessoa está: onde estava, onde chegou e se começou terapia, na Allos ou fora. O encaminhamento se confere logo depois da primeira sessão. Nada disso vai para o terapeuta.

### Regras que valem em tudo

- O texto das perguntas de nota é idêntico antes e depois. Mudá-lo quebra a comparação.
- As notas aceitam toque numa lista de 1 a 10 ou número digitado. Sem número, o campo fica vazio e o fluxo segue.
- Pergunta não respondida não é repetida.
- Se a pessoa para no meio de um contato, o fluxo espera; se ela voltar a escrever, ele continua de onde parou. Não há mensagem para retomar.
- Mensagens que a Sofia inicia (modelos da Meta) só saem entre 9h e 21h; fora disso, esperam até as 9h.
- Crise segue o protocolo dos prompts, em qualquer momento.

### Modelos para aprovar na Meta

São quatro: três para o paciente e um para a equipe, o da confirmação da sessão. Os outros modelos da equipe estão no documento da arquitetura (seção 3.5): um por assunto, porque modelo genérico, que só abre a janela, a Meta trata como venda e cobra muito mais. Os do paciente usam o primeiro nome de quem escreve como única variável e não citam nada do que a pessoa contou, porque aparecem na tela bloqueada. O de depois da primeira sessão serve também para quem escreve por outra pessoa.

1. `confirmacao_primeira_sessao`, para terapeuta, supervisor e coordenadora (seção 3):
   > Oi, {{nome}}! Aqui é a Sofia, da Allos. Ainda não tenho a confirmação da primeira sessão de {{paciente}} com {{terapeuta}}, marcada para {{data e hora}}. Ela aconteceu?

   Botões: [Aconteceu] [Não aconteceu] [Foi remarcada]

   Para o próprio terapeuta, {{terapeuta}} é "você". Se a janela com aquela pessoa já estiver aberta, a pergunta vai direto, sem o modelo.

2. `pos_primeira_sessao`:
   > Oi, {{nome}}! Aqui é a Sofia, da Allos. Vi que a primeira sessão aconteceu e queria saber se eu e a equipe fizemos tudo certo até aqui. Teve algum problema comigo, com o pagamento, com a marcação ou com demora pra te responderem?

   Botões: [Tudo certo] [Teve, sim]

3. `sessenta_dias`, para os três grupos (seção 4):
   > Oi, {{nome}}! Aqui é a Sofia, a assistente virtual da Allos. Faz dois meses que a gente conversou, e eu fiquei de voltar pra saber como você está. No geral, de 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana?

   Sem botões: com mais de três, o WhatsApp mostra só os dois primeiros, que seriam o 1 e o 2. A pessoa responde com o número. A pergunta é idêntica à da descoberta.

4. `sessenta_dias_lembrete`, 3 dias depois, para quem não respondeu. Não repete a pergunta: diz que é a última vez e por que a Allos pergunta.
   > Oi, {{nome}}! Aqui é a Sofia, da Allos. Prometo que é a última vez que te escrevo sobre isso. Saber como você está ajuda a gente a melhorar o atendimento pra quem chega depois. São só algumas perguntas rápidas. Você topa ajudar?

   Botões: [Topo ajudar] [Prefiro não]

Todas as outras mensagens deste documento vão dentro da janela de 24 horas aberta pela resposta da pessoa e não precisam de aprovação. A exceção é a retomada combinada, cujo modelo está em `sofia-textos-preco-e-decisao.md`.

## 2. Descoberta

### Dependência do passo anterior

O passo anterior registra se a terapia é para quem escreve ou para outra pessoa.

### O que o sistema faz

1. Quando a terapia é para quem escreve, logo depois do toque em "Pode perguntar", envia a nota geral, com a lista de 1 a 10:
   > Combinado. Pra começar: no geral, de 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana?

2. O modelo conduz a conversa.

3. Quando o modelo chama `confirmar_formulacao`, envia o texto com os botões [É isso] [Não é bem isso]. "É isso" registra a formulação. "Não é bem isso" devolve a vez ao modelo.

4. Com a formulação registrada, pelo botão ou por `registrar_formulacao`:
   - se a terapia é para quem escreve, envia a nota do problema, com a lista:
     > De 1 (nada) a 10 (muito), quanto isso te afetou nessa última semana?
   - se é para outra pessoa, devolve a vez ao modelo, que escreve a ponte.

5. Quando o modelo chama `enviar_ponte`, envia a ponte e, em seguida, a apresentação. Quando a terapia é para quem escreve, a ponte avisa que a Sofia volta de vez em quando para saber como a pessoa está (prompt da descoberta).

Quando a terapia é para outra pessoa, não há nota geral, nota do problema, aviso nem contato dos 60 dias.

### Registro

Além dos campos da conversa (`motivo`, `terapia_anterior`, `obrigatorio`, `comeca_a_partir_de`, `preferencias`, `paciente`, `sinais`, `ponte`):

- `para_quem`: para quem escreve ou para outra pessoa
- `nota_geral_antes`
- `formulacao` e `formulacao_status`: confirmada de primeira, confirmada na segunda, palavras da pessoa ou não feita
- `nota_problema_antes`
- `aviso_60_dias`: sim quando a ponte foi enviada para quem procura terapia para si (a ponte carrega o aviso)
- `data_descoberta`

## 3. Depois da primeira sessão

### Para quem

Todo mundo cuja primeira sessão na Allos a equipe confirmou: quem conversou na descoberta, quem foi só pelo horário e quem escreve por outra pessoa. Uma vez só: depois de uma troca de terapeuta, não há novo contato. Quando a terapia é para outro adulto e o terapeuta chamou o próprio paciente, o contato é com o paciente, que foi quem esteve na sessão (revisão de 14 de dezembro).

### Confirmação da sessão

Se o Hamilton já registra que a sessão aconteceu, a pergunta não sai. Enquanto ele só registrar a sessão marcada, o registro não basta: antes de qualquer contato com o paciente, a Sofia confirma pelo WhatsApp que a sessão aconteceu, pelo modelo `confirmacao_primeira_sessao` (seção 1), que já traz a pergunta e os botões. A pergunta vai para até três pessoas, uma depois da outra, sem repetir para ninguém:

1. **Terapeuta:** recebe duas horas depois do horário marcado e tem 24 horas para responder.
2. **Supervisor do terapeuta:** recebe se o terapeuta não respondeu em 24 horas, e tem três dias, porque nem sempre fala com o supervisionando todo dia.
3. **Coordenadora da clínica** (hoje, a Thainá): recebe se, nesses três dias, ninguém respondeu à Sofia nem registrou no Hamilton.

Qualquer resposta, de qualquer um dos três, resolve a pendência:

- "Aconteceu":
  > Obrigada!

  O paciente recebe `pos_primeira_sessao`.

- "Não aconteceu":
  > O que houve?

  O modelo do modo equipe lê a resposta e responde com as próprias palavras:
  - sessão já remarcada: segue como "Foi remarcada", pedindo a data se faltar, e a coordenadora não é avisada;
  - sessão que aconteceu, afinal: segue como "Aconteceu";
  - qualquer outro caso, inclusive remarcação ainda sem data: registra, fecha em poucas palavras e chama a coordenadora da clínica (arquitetura, seção 3.5), a não ser que tenha sido ela a responder. Na dúvida, trata como não resolvida. O paciente não recebe o contato de acompanhamento.

- "Foi remarcada":
  > Pra que dia e horário ficou?

  Quando a resposta é a data:
  > Obrigada! Confirmo de novo depois desse horário.

  Se vier outra coisa, o modelo do modo equipe responde e pergunta a data de novo; sem data, segue a mesma regra do [Não aconteceu]. Com a data, a confirmação recomeça duas horas depois do novo horário, de novo pelo terapeuta.

- Resposta escrita no lugar de um botão (por exemplo, "aconteceu sim"): o modelo do modo equipe registra, e o fluxo segue.

O paciente só recebe o contato depois de "Aconteceu".

### Sequência com o paciente

1. Modelo `pos_primeira_sessao`, com os botões [Tudo certo] [Teve, sim].

2. Se "Teve, sim":
   > O que aconteceu?

   A resposta ao relato é do modelo, que pode chamar a coordenadora da clínica.

3. Para todo mundo:
   > E sobre o atendimento com [nome do terapeuta]: quer continuar ou prefere conhecer outra pessoa da equipe? Dá pra trocar a qualquer momento, agora ou mais pra frente.

   Botões: [Quero continuar] [Quero trocar]

4. Fechamento:
   - Quer continuar e respondeu "Tudo certo":
     > Que bom! Se puder, deixa uma avaliação da Allos no Google. Isso ajuda quem ainda está escolhendo onde fazer terapia: [link]
     >
     > E qualquer coisa, é só me chamar aqui.
   - Quer continuar e relatou problema:
     > Que bom! Qualquer coisa, é só me chamar aqui.
   - Quer trocar: o modelo conduz a troca e passa para a escolha do novo horário.

Se a pessoa não responder ao modelo `pos_primeira_sessao`, nada mais é enviado.

### Registro

- `sessao_confirmada`: aconteceu, não aconteceu ou remarcada
- `confirmada_por`: terapeuta, supervisor ou coordenadora
- `motivo_nao_aconteceu` e `nova_data`
- `problema_processo`: sim, não ou sem resposta
- `problema_descricao` e `problema_atrapalha_agora`
- `decisao_terapeuta`: continuar, trocar ou sem resposta
- `o_que_quer_diferente`
- `pedido_google_enviado`: sim ou não
- `data_contato_pos_sessao`

## 4. Aos 60 dias

### Para quem

Todo mundo com `aviso_60_dias` igual a sim, tenha comprado ou não. Quem escreveu por outra pessoa nunca entra aqui.

### Quando

60 dias depois da descoberta. Para quem, nesse dia, ainda espera para começar por um motivo que a Sofia conhece (pagou e começa mais adiante, combinou de ser chamada perto de uma data, está na fila do R$ 200 ou do R$ 150), o contato espera: sai 60 dias depois da primeira sessão, se a pessoa começar na Allos, ou 60 dias depois de ela sair da fila sem começar (revisão de 14 de dezembro).

### Situação no Hamilton, consultada no dia

- **A:** em terapia na Allos.
- **B:** começou na Allos e não está mais em terapia lá, por qualquer motivo. Nesta versão, alta antes dos 60 dias não é tratada à parte.
- **C:** não começou na Allos.

### Abertura

Para os três grupos, `sessenta_dias` (seção 1), que já traz a primeira pergunta. A resposta é a nota geral (pergunta 1 abaixo).

### Se a pessoa não responder ou adiar

- Sem resposta em 3 dias: `sessenta_dias_lembrete`, uma vez só.
- [Topo ajudar]:
  > Obrigada! No geral, de 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana?

  Com a lista de 1 a 10. Depois, as perguntas seguem a partir da 2.
- [Prefiro não]:
  > Tudo bem, obrigada mesmo assim. Se precisar de alguma coisa, é só me chamar aqui.

  Encerra.
- Sem resposta ao lembrete: encerra.
- Recusa por escrito ("não quero responder", "não me mande mais isso"): encerra do mesmo jeito. Quem recusa, por botão ou por escrito, não recebe mais mensagens deste contato (resultado da LGPD, Q8).
- Se a pessoa disser que agora não pode, a Sofia pergunta quando pode chamar, como na venda ([Amanhã] [Semana que vem] [Mês que vem]), e no dia usa o modelo da retomada combinada. [Vamos retomar] segue as perguntas de onde pararam.

### Perguntas

1. Nota geral, para todos. Vai na abertura, ou depois do [Topo ajudar]:
   > No geral, de 1 (muito mal) a 10 (muito bem), como você tem se sentido nessa última semana?

2. Se houve formulação na descoberta: a formulação no passado, escrita pelo modelo, seguida de:
   > De 1 (nada) a 10 (muito), quanto isso te afetou nessa última semana?

3. Situação da terapia:
   - B:
     > Você continuou a terapia em outro lugar?

     Botões: [Continuei] [Não continuei]
   - C:
     > Você chegou a começar terapia em algum lugar?

     Botões: [Comecei] [Não comecei]

     Para quem recebeu indicações fora da Allos, depois de [Comecei]:
     > Foi por uma das indicações que eu te fiz?

     Opções: os nomes das indicações que a pessoa recebeu (lugares ou pessoas) e [Outro lugar]. A resposta serve para rever a lista de fora.
   - A pula esta pergunta.

4. Se houve formulação e a pessoa fez alguma terapia (A, B, ou C que começou):
   > Pensando na terapia: o mais importante que você trabalhou foi aquilo que te trouxe, ou outra coisa?

   Botões: [Foi aquilo] [Outra coisa]

   Se "Outra coisa":
   > O que foi?

   O modelo formula e pede confirmação. Depois:
   > De 1 (nada) a 10 (muito), quanto isso te afetou nessa última semana?

   > E dois meses atrás, quando a gente conversou: de 1 (nada) a 10 (muito), quanto isso te afetava?

5. Motivo da saída, só para B:
   > Se puder, me escreve aqui o que fez você parar a terapia com a gente. Pode ser curtinho.

   Botão: [Prefiro não dizer]

   A resposta escrita é do modelo, que registra sem comentar. Se o que a pessoa contou pede resposta, o modelo responde e ele mesmo fecha, agradecendo e oferecendo ajuda para voltar; nesse caso, o fechamento fixo não sai. Quando a pessoa só deu o motivo, o fechamento fixo segue. O botão segue direto para o fechamento. A pergunta vem depois das notas para não mexer nelas.

6. Fechamento, na seção seguinte.

### Melhorou

Melhorou quem subiu na nota geral e desceu na nota do problema. Manter a nota conta como não melhorar: em dois meses, o esperado é alguma melhora mesmo sem tratamento, porque quem procura terapia costuma chegar num momento ruim. Se o mais importante foi outra coisa, vale a nota nova (como estava dois meses antes comparado com agora) no lugar da nota do problema original. Só entra na conta a nota que tem antes e depois; se nada puder ser comparado, conta como não melhorou.

### Fechamento

| Situação | Mensagem |
|---|---|
| A que melhorou, ainda sem pedido de avaliação | Pedido de avaliação |
| A que melhorou, já com pedido de avaliação | Pedido de indicação |
| A que não melhorou | Oferta de troca |
| B que não continuou | Oferta para voltar |
| B que continuou fora, ou C que começou fora | Agradecimento |
| C que não começou | Oferta para começar |

Pedido de avaliação:
> Obrigada! Que bom saber que você está melhor.
>
> Uma última coisa: se puder, deixa uma avaliação da Allos no Google contando como foi a sua experiência. Isso ajuda quem ainda está escolhendo onde fazer terapia: [link]
>
> E qualquer coisa, é só me chamar aqui.

Pedido de indicação:
> Obrigada! Que bom saber que você está melhor.
>
> Uma última coisa: se você conhece alguém pra quem terapia faria bem, conversa com essa pessoa. Se ela quiser, é só passar o nosso número. A gente nunca pede o contato de ninguém, pra respeitar a privacidade das pessoas.
>
> E qualquer coisa, é só me chamar aqui.

Oferta de troca:
> Obrigada! E lembra: qualquer coisa que você precisar, inclusive trocar de terapeuta, é só me chamar aqui. Falando direto comigo, as coisas andam mais rápido.

Oferta para voltar:
> Obrigada! Se quiser voltar pra terapia, me chama aqui que eu te ajudo a achar alguém, na Allos ou fora dela.

Para quem já ouviu duas vezes que a Sofia ajuda mesmo fora da Allos (regra das duas vezes, `sofia-textos-preco-e-decisao.md`):
> Obrigada! Se quiser voltar pra terapia, me chama aqui que eu te ajudo a achar alguém.

Agradecimento:
> Obrigada! Que bom saber que você achou um lugar pra fazer terapia. Se precisar de alguma coisa, é só me chamar aqui.

Oferta para começar:
> Obrigada! Se ainda fizer sentido começar, me chama aqui que eu te ajudo a achar alguém, na Allos ou fora dela.

Para quem já ouviu duas vezes:
> Obrigada! Se ainda fizer sentido começar, me chama aqui que eu te ajudo a achar alguém.

Quem volta a escrever depois de um fechamento, já fez a descoberta e não está em terapia na Allos vai direto para a apresentação, com o que contou já registrado; a Sofia só confirma, numa frase, se ainda é aquilo que a traz (arquitetura, seção 2.2).

### Registro

- `nota_geral_depois` e `nota_problema_depois`
- `situacao_hamilton`: A, B ou C
- `terapia_fora`: sim, não ou não se aplica
- `mais_importante`: aquilo ou outra coisa
- `nova_formulacao`, `nova_nota_agora` e `nova_nota_antes`
- `melhorou`: sim ou não
- `motivo_saida` (palavras da pessoa) e `motivo_saida_categoria`: terapeuta, valor, horário, já estava melhor, outro ou não disse
- `indicacao_usada`: qual das indicações de fora, outro lugar ou não se aplica
- `pedido_final`: avaliação, indicação ou nenhum
- `resposta_contato`: respondeu, adiou e respondeu, sem interesse ou sem resposta
- `data_contato_60_dias`

## 5. Pedidos de avaliação e indicação

- O pedido de avaliação no Google vai logo depois da primeira sessão para quem quis continuar com o terapeuta e não relatou problema.
- Aos 60 dias, quem está em terapia na Allos e melhorou recebe um pedido: avaliação, se ainda não recebeu; indicação, se já recebeu. Isso cobre quem relatou problema, quem trocou de terapeuta e quem não respondeu depois da primeira sessão.
- Ninguém recebe os dois pedidos no mesmo contato, e ninguém recebe o pedido de avaliação logo depois de relatar um problema.
- A indicação não pede o contato de ninguém: lembra a pessoa de conversar com quem pode se beneficiar.

Por que assim: a política do Google proíbe pedir avaliação só a quem teve boa experiência. Adiar o pedido de quem relatou problema, em vez de excluir, mantém o pedido para quem ficou. A regra "melhorou" deixa sem pedido de avaliação quem não o recebeu no começo e não melhorou; isso foi aceito.

## 6. Limites conhecidos

- Quem foi só pelo horário, ou escreveu por outra pessoa, não tem contato dos 60 dias. Se relatou problema, trocou de terapeuta ou não respondeu depois da primeira sessão, fica sem pedido de avaliação.
- Quem saiu no meio da descoberta, antes do aviso dos 60 dias, não recebe o contato dos 60 dias.
- Alta antes dos 60 dias não é tratada à parte: entra no grupo B e não recebe pedido.

## 7. Hamilton

Tudo o que estes fluxos pedem do Hamilton, para a equipe conferir item por item. Onde o item já existe, basta confirmar que funciona como descrito; onde não existe, é mudança.

### O que a Sofia precisa ler

- Data e hora da primeira sessão de cada paciente, e a data nova quando ela é remarcada.
- Terapeuta de cada paciente, com o WhatsApp dele.
- Supervisor de cada terapeuta, com o WhatsApp dele.
- WhatsApp da coordenadora da clínica.
- Nome do paciente.
- Registro de sessão, para saber se a pendência de confirmação foi resolvida por ali.
- Situação de cada paciente no dia 60: em terapia na Allos, saiu da Allos ou não começou.
- Horários dos terapeutas, para achar alguém disponível agora numa crise.

### Ligação que precisa existir

Cada conversa da Sofia (o número de quem escreve) ligada ao cadastro do paciente no Hamilton, inclusive quando quem escreve não é o paciente. Sem isso, não dá para achar o terapeuta da primeira sessão nem saber a situação no dia 60.

### O que conferir no funcionamento atual

- Se a primeira sessão só é registrada depois de acontecer, como a equipe descreveu em agosto.
- Se a remarcação feita pelo terapeuta atualiza a agenda no Hamilton.
- Se a quebra de vínculo é registrada sempre, e logo, quando o paciente sai.
- Se dá para distinguir "não começou" (cadastro sem nenhuma sessão, ou sem cadastro) de "saiu".
- Se os horários de disponibilidade dos terapeutas estão atualizados o bastante para a crise.
- Se o supervisor de cada terapeuta e o WhatsApp de terapeutas e supervisores já estão cadastrados e atualizados.

### Do resto da refação (já decidido, no documento da arquitetura)

- Horários livres por terapeuta, para a Sofia oferecer depois do pagamento.
- Em qual clínica cada terapeuta atende: clínica-escola, ou clínica-escola e Clínica Allos.
- Tags dos terapeutas, para filtrar condições, ordenar preferências e abrir as vagas das faixas: Homem/Mulher, abordagem, atende presencial, atende na Clínica Allos, não atende X, poucos horários, prioridade e novato (arquitetura, seção 3.4, e `hamilton-tags.md`).

## 8. O que falta

- Resolver com a equipe os itens da seção 7.
- Aprovar na Meta os quatro modelos desta especificação, junto com os da arquitetura.
- Página de detalhes dos dados (o link do aviso de IA) mencionando o contato dos 60 dias, também para quem não fica na Allos.
- Consulta ao CRP-MG sobre o pedido de avaliação, junto com os outros pontos da arquitetura (seção 9).
- Rever, depois desta versão, o tratamento de alta antes dos 60 dias.
