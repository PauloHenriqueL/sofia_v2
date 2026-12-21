# Sofia · parceiros · textos fixos

Do doc de 15/12 (abas Como funciona, Parceiro paga tudo e Desconto em folha), palavra por palavra,
aprovado pela equipe em 18/12 (decisão 38). Onde o fluxo de hoje obriga a mudar, o "Quando" diz
`(adaptado: A#)`, e o motivo está em `docs/parcerias/plano-de-adaptacao.md`, seção 2. O formato é o da terapia (`regras/fluxos/terapia/textos-fixos.md`,
"Como ler cada texto"). Cada versão de um texto da terapia ganhou nome próprio no grupo `parceiros.`,
como pede a convenção do repositório; o texto da terapia não muda.

Valem para os dois modelos. {{parceiro}} vem da ficha ("Profectum", "Prefeitura de Materlândia").

---

## 1. Textos comuns

### `parceiros.apresentacao`

**Quando:** depois da ponte da descoberta, ou logo depois de [Só pelo horário], como na terapia. É a apresentação da terapia sem a última frase da bolha 1, a de quem passa a atender também na Clínica Allos: quem vem por parceiro não ouve falar de Clínica Allos nem de clínica-escola. A bolha 2, a do Google, segue a regra da terapia (sai com o interruptor desligado). Logo depois vem o `parceiros.beneficio` do modelo, no lugar da `decisao.escolha`. O `apresentacao.ver_opcoes` não sai (adaptado: A14).

Bolha 1:

> A Allos é uma associação sem fins lucrativos, com sede em Belo Horizonte, cuja missão é pesquisar o que torna clínicos excelentes. Não só o ensino é gratuito, mas todos os alunos recebem bolsa para estudar, o que nos permite ser exigentes de verdade com quem atende.
>
> Currículo aqui conta pouco: atende quem mostrou, na prática, que atende bem. Nossos processos seletivos têm mais de 300 candidatos por vaga, e contamos com acompanhamento de desempenho e supervisões individuais. Os pacientes e os supervisores avaliam cada terapeuta, e quem é mal avaliado sai da equipe.

Bolha 2:

> Nunca recebemos, de um paciente, uma nota no Google que não fosse 5 estrelas. Dá uma olhada: {{link_google_notas}}

### `parceiros.vinculo`

**Quando:** a ficha pede a confirmação e a pessoa não veio por um link que já diz que ela trabalha lá.
**Botões:** [Sim, trabalho] [Não trabalho]

> Só pra eu confirmar o benefício: você trabalha na {{parceiro}}?

### `parceiros.sem_vinculo`

**Quando:** depois de [Não trabalho], ou quando a pessoa quer o benefício para um familiar ou outra pessoa.
**Botões:** [Quero, sim] [Agora não]
[Quero, sim] tira a conversa do fluxo de parceiros e volta à identificação, que pergunta o que ainda falta para o serviço que a pessoa procura (na terapia, nome, para quem e idade; na neuro, nome), e daí segue do jeito de sempre: terapia, a partir do aviso de IA; avaliação neuropsicológica, pelo fluxo da neuro. Se o serviço não está claro, quem pergunta é o prompt da identificação (adaptado: A7). [Agora não] responde "Tudo bem! Se precisar, é só me chamar aqui." Se a pessoa escrever, responde o prompt da identificação.

> Entendi. Infelizmente, o benefício da {{parceiro}} é só pra quem trabalha lá, então não dá pra oferecer nesse caso. Mas a Allos atende qualquer pessoa fora da parceria, do jeito de sempre. Quer que eu te explique como funciona?

### `parceiros.sigilo`

**Quando:** logo depois do `aviso.ia`, antes do `parceiros.aviso_escolha`. Sem o link no fim: o `aviso.ia`, uma bolha antes, já leva à página de detalhes, que para quem vem por parceiro é a de parceiros (adaptado: A4). No desconto em folha, sai o `parceiros.sigilo_desconto_em_folha` no lugar deste.

> Sobre sigilo: nada do que você me contar aqui, nem do que conversar na terapia, vai pra {{parceiro}}. Uma vez por mês, ela recebe só números de todo mundo junto, como quantas pessoas estão em terapia, quantas sessões aconteceram e a média das avaliações, sem o nome de ninguém.

### `parceiros.aviso_escolha`

**Quando:** logo depois do `parceiros.sigilo`, no lugar do `aviso.escolha` da terapia. É o `aviso.escolha` sem "a melhor opção e": para quem vem por parceiro há uma opção só (adaptado: A3). Depois de [Não entendi], o `aviso.nao_entendi` da terapia, como está.
**Botões:** [Pode perguntar] [Só pelo horário] [Não entendi]

> Pra eu encontrar o terapeuta certo, você pode escolher entre duas opções:
>
> *Pode perguntar:* você me conta um pouco sobre você, e eu uso isso exclusivamente pra te ajudar a escolher quem vai te atender.
>
> *Só pelo horário:* você não precisa contar nada. Eu procuro alguém da equipe com horário que bata com o seu e, depois da primeira sessão, te pergunto como foi.
>
> Qual você prefere?

### `parceiros.so_terapia`

**Quando:** quem tem direito procura avaliação neuropsicológica, para si ou para outra pessoa (`mudar_caminho` com `outro_servico`), em qualquer etapa. Em seguida, o fluxo da neuro, do jeito de sempre. O benefício da terapia continua valendo, se ela quiser depois.

> O benefício da {{parceiro}} vale só pra terapia. A avaliação neuropsicológica dá pra fazer na Allos do jeito de sempre, fora da parceria, com o valor por sua conta. Vou te mostrar como funciona.

### `parceiros.sem_beneficio`

**Quando:** a pessoa pediu outra opção de terapia (Clínica Allos, outro valor, outro lugar), ouviu que pela parceria o atendimento é este e confirmou que quer seguir sem o benefício (`seguir_sem_beneficio`). Em seguida, a `decisao.escolha` da terapia (hoje, `decisao.escolha_sem_videos`, decisão 26) e a venda normal dali em diante: a apresentação ela já viu, e a descoberta, se houve, vale. Sem o `apresentacao.ver_opcoes` (adaptado: A14).

> Tudo bem! Então você segue pela Allos sem o benefício da {{parceiro}}: o atendimento fica fora da parceria, e o valor fica por sua conta, como pra qualquer pessoa. Vou te mostrar como funciona.

### `parceiros.dados_abertura`

**Quando:** depois de [Quero começar]. Sem etapa de pagamento: os dados vêm direto. É a 1ª bolha do `dados.abertura` (versão dos parceiros) do doc. A 2ª bolha do doc ("Me passa o seu nome completo e a sua idade?") é, palavra por palavra, o `dados.abertura_nome_e_idade` da terapia, que sai em seguida; quando a pessoa já disse a idade, sai o `dados.abertura_so_nome` (decisão 34). Em seguida, os textos de dados e de horário da terapia (adaptado: A1).

> Agora só faltam uns dados, e aí a gente acha o seu horário.

### `parceiros.paciente_novo`

**Quando:** no lugar do `equipe.paciente_novo`, junto com `horario.reservado`, para o terapeuta. **Modelo da Meta:** `paciente_novo_parceiro`. Com a frase que o `equipe.paciente_novo` ganhou depois do doc, antes da frase do registro (adaptado: A2). {{quem chamar}} segue a regra do `equipe.paciente_novo`.
**Botões:** [Vou chamar] [Não posso atender]

> Oi, {{nome}}! Aqui é a Sofia, da Allos. {{Paciente}} vai começar terapia com você, pela parceria com a {{parceiro}}. O pagamento é resolvido pela parceria, então não tem nada pra combinar sobre isso. Reservei o seu horário de {{quarta-feira}}, às {{15h}}, e a primeira sessão seria {{na quarta, dia 16}}. Chama {{quem chamar}} no WhatsApp, pelo {{telefone}}, pra se apresentar e confirmar. Se não der pra começar já nesse dia, vocês combinam a melhor data, e você atualiza no Hamilton. Registre todas as sessões no Hamilton, inclusive as que não aconteceram e contam: é por elas que a gente presta contas à {{parceiro}}, só em números.

### `parceiros.pos_sessao`

**Quando:** no lugar do `pos_sessao.paciente`, depois da primeira sessão. **Modelo da Meta:** `pos_primeira_sessao_parceiro`.
**Botões:** [Tudo certo] [Teve, sim]

> Oi, {{nome}}! Aqui é a Sofia, da Allos. Vi que a primeira sessão aconteceu e queria saber se eu e a equipe fizemos tudo certo até aqui. Teve algum problema comigo, com a marcação ou com demora pra te responderem?

### `parceiros.nps`

**Quando:** depois da resposta ao `parceiros.pos_sessao`, antes do `pos_sessao.continuar`. Com a lista de 1 a 10.

> E, de 1 a 10, o quanto você indicaria a Allos pra alguém que está procurando terapia? 1 é de jeito nenhum, e 10 é com certeza.

### `parceiros.convite`

**Quando:** no lugar dos pedidos de avaliação no Google e de indicação, que não saem para quem vem por parceiro. Depois da primeira sessão, no lugar do `pos_sessao.fechamento_google` (quer continuar e respondeu [Tudo certo]), com a abertura "Que bom!". Aos 60 dias, no lugar do `sessenta.fechamento_avaliacao` e do `sessenta.fechamento_indicacao` (em terapia e melhorou), com a abertura "Obrigada! Que bom saber que você está melhor.". Logo depois vai o `parceiros.convite_colegas` do modelo, numa bolha só. Os outros fechamentos dos 60 dias são os da terapia, nas versões sem a frase de ajudar fora da Allos.

> {{abertura}} Se você conhece algum colega da {{parceiro}} pra quem terapia faria bem, é só encaminhar a próxima mensagem: toca e segura nela e escolhe "Encaminhar". Ela fala só do benefício, nada sobre você.

### `parceiros.lembrete_registro`

**Quando:** dia 17, às 9h, para cada terapeuta com paciente de parceiro. **Modelo da Meta:** `lembrete_registro_parceiro`.

> Oi, {{nome}}! Aqui é a Sofia, da Allos. No dia 22 sai o relatório da {{parceiro}}. Confere se todas as sessões de {{pacientes}} estão registradas no Hamilton, inclusive as que não aconteceram e contam?

### `parceiros.pendencia_relatorio`

**Quando:** no dia 22, às 9h, abre uma pendência para a coordenação, que fecha em "Enviado" (onde ela abre, no Hamilton ou no painel da Sofia, é o A13). Não vai para a pessoa nem para o parceiro.

> Relatório da {{parceiro}} pronto: {{n}} pessoas em atendimento, {{sessões}} sessões realizadas. Confira e envie. Nota fiscal do mês: R$ {{valor}}.

### Motivo no chamado para a coordenadora

| Quando | {{motivo}} |
|---|---|
| `parou_na_marcacao_com_tudo_pago_pelo_parceiro_parceiros` · quem tem o vínculo confirmado e parou nos dados ou no horário, depois do lembrete; o nome é o que o código já usa (adaptado: A17) | veio pela parceria com {{parceiro}} e parou antes de terminar a marcação |

---

## 2. Parceiro paga tudo

O parceiro paga a terapia inteira. A Sofia nunca fala de valor, nem do que o parceiro paga à Allos, e a pessoa não passa por etapa de pagamento. Hoje: Prefeitura de Materlândia e Prefeitura de Bela Vista de Minas.

### `parceiros.beneficio_paga_tudo`

**Quando:** logo depois da `parceiros.apresentacao`, no lugar da `decisao.escolha`. Uma bolha. A garantia vai em negrito, sem mudar as palavras, como a da `decisao.escolha` (adaptado: A19).
**Botões:** [Quero começar]. Se a pessoa escrever em vez de tocar, responde o prompt das objeções, na versão de parceiros.

> Pela parceria com a {{parceiro}}, a sua terapia na Allos é paga por ela: você não paga nada. As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. *Se você não se sentir bem com quem te atender, dá pra trocar.*
>
> Quer começar?

### `parceiros.valor_paga_tudo`

**Quando:** a pessoa pergunta se paga alguma coisa, em qualquer etapa (`enviar_valores`).

> Você não paga nada: a sua terapia é paga pela {{parceiro}}. Não tem mensalidade, boleto nem Pix.

### `parceiros.convite_colegas_paga_tudo`

**Quando:** logo depois do `parceiros.convite`, numa bolha só, escrita pra ser encaminhada: fala com quem vai receber e não diz nada sobre quem encaminha. {{link_captacao}} é o link de captação da ficha, que já leva o texto que identifica o parceiro.

> *Terapia na Allos, pela parceria com a {{parceiro}}*
>
> Quem trabalha na {{parceiro}} pode fazer terapia na Allos sem pagar nada, pela parceria entre as duas.
>
> As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. Quem atende passou por uma seleção com mais de 300 candidatos por vaga, tem supervisão e é avaliado pelos próprios pacientes. E o que se conversa na terapia fica só entre o paciente e quem atende.
>
> Pra começar, é só chamar a Sofia, a assistente da Allos, por este link: {{link_captacao}}

---

## 3. Desconto em folha

A pessoa paga a parte dela descontada no salário, e o parceiro paga o resto à Allos. A Sofia fala só da parte da pessoa, nunca do que o parceiro paga. A autorização e o desconto são com o parceiro: não há link, Pix, boleto nem cartão. Hoje: Profectum.

### `parceiros.beneficio_desconto_em_folha`

**Quando:** logo depois da `parceiros.apresentacao`, no lugar da `decisao.escolha`. Uma bolha. A garantia vai em negrito, sem mudar as palavras, como a da `decisao.escolha` (adaptado: A19).
**Botões:** [Quero começar]. Se a pessoa escrever em vez de tocar, responde o prompt das objeções, na versão de parceiros.

> Pela parceria com a {{parceiro}}, você faz terapia na Allos por R$ {{valor}} por mês, descontados direto no seu salário a partir do mês da primeira sessão. As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. *Se você não se sentir bem com quem te atender, dá pra trocar sem custo. E, se não gostar, a gente devolve o primeiro mês.*
>
> Quer começar?

### `parceiros.sigilo_desconto_em_folha`

**Quando:** no lugar do `parceiros.sigilo`, quando o modelo de pagamento da ficha é desconto em folha: logo depois do `aviso.ia`, antes do `parceiros.aviso_escolha`. É o `parceiros.sigilo` com a frase do argumento `sigilo_parceiro_desconto_em_folha` depois de "sem o nome de ninguém.", porque o `parceiros.sigilo` sozinho levaria a pessoa a concluir que ninguém no parceiro sabe que ela usa o benefício (achado 5 da seção 5.7 do plano). Montado só com frases já aprovadas, sem palavra nova. (a revisar na implementação)

> Sobre sigilo: nada do que você me contar aqui, nem do que conversar na terapia, vai pra {{parceiro}}. Uma vez por mês, ela recebe só números de todo mundo junto, como quantas pessoas estão em terapia, quantas sessões aconteceram e a média das avaliações, sem o nome de ninguém. Como a sua parte é descontada no salário, quem faz o desconto lá sabe que você usa o benefício, mas nada do que acontece na terapia.

### `parceiros.valor_desconto_em_folha`

**Quando:** a pessoa pergunta quanto paga, em qualquer etapa (`enviar_valores`).

> Pra você, são R$ {{valor}} por mês, descontados direto no seu salário a partir do mês da primeira sessão. Não tem boleto, Pix nem nenhum outro valor pra pagar.

### `parceiros.convite_colegas_desconto_em_folha`

**Quando:** logo depois do `parceiros.convite`, numa bolha só, escrita pra ser encaminhada: fala com quem vai receber e não diz nada sobre quem encaminha. {{link_captacao}} é o link de captação da ficha, que já leva o texto que identifica o parceiro. Sem a devolução do primeiro mês: ela vale na conversa com a pessoa (benefício e objeções), mas não vai na mensagem que circula entre colegas (Victor, 18/12).

> *Terapia na Allos, pela parceria com a {{parceiro}}*
>
> Quem trabalha na {{parceiro}} pode fazer terapia na Allos por R$ {{valor}} por mês, descontados direto no salário, pela parceria entre as duas.
>
> As sessões são semanais, de 50 minutos, por chamada de vídeo, sempre no mesmo dia e horário. Quem atende passou por uma seleção com mais de 300 candidatos por vaga, tem supervisão e é avaliado pelos próprios pacientes. E o que se conversa na terapia fica só entre o paciente e quem atende.
>
> Pra começar, é só chamar a Sofia, a assistente da Allos, por este link: {{link_captacao}}
