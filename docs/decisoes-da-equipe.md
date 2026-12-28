# Decisões da equipe (Victor) sobre o pacote do Alan

O pacote do Alan está em `regras/`. Onde uma decisão abaixo muda o pacote, vale a decisão.
Os textos e prompts em `regras/` já são a versão que a Sofia usa hoje (com as mudanças de
copy que o Victor fez); o Alan também pode mudar mensagens direto em `regras/`.

A revisão dos 89 itens "a revisar na implementação" (aprovados pelo Victor em 15/12/2026)
está em `docs/revisao-dos-89-itens.md`.

---

## Decisões de 16/12/2026 (projeto novo)

1. **A Sofia nova é um projeto novo, do zero** (`PauloHenriqueL/sofia_v2`): backend, banco,
   painel e endereços próprios. Nada do código, das telas ou das regras da Sofia de hoje é
   herdado. Ficam só o **Hamilton** (banco e portas) e o **Asaas pelo Hamilton**.
2. **O Asaas só pelo Hamilton.** A Sofia nova nunca fala com o Asaas direto (`docs/asaas.md`).
3. **Textos:** entra a versão que a Sofia usa hoje (já em `regras/`). Não há trava de edição no
   pacote: o Alan vai mudar algumas mensagens.
4. **Texto fixo sai exatamente como está no arquivo, numa mensagem só** (com os botões, se
   houver). Nunca é quebrado em bolhas pela linha em branco: essa divisão vale só para a fala
   do modelo. (No teste de 16/12, a escolha do aviso de IA saiu em três mensagens.)
5. **A pessoa nunca fica sem resposta.** Se a resposta do modelo depois de uma ferramenta vier
   sem texto, o código faz uma última chamada sem ferramentas. (No teste de 16/12, a Sofia
   gravou a nota "1" e não respondeu.)
6. **Faixa de R$ 150:** a mensagem mostra "uns R$ 35" por sessão, como no texto do Alan; o
   valor por sessão vem do painel e nunca é calculado. A mensalidade cobrada é R$ 150.
7. **Preços no painel, pela regra do Alan:** preços das clínicas e das faixas editáveis, com o
   valor por sessão ao lado; os textos usam os marcadores; o valor que a pessoa viu vale 60
   dias.
8. **Neuro: a Sofia não fala o valor** (A16). Quando a pessoa pergunta, sai o texto fixo
   `neuro.valor`, escrito pelo Victor em 16/12: "Você pode verificar diretamente com a
   coordenadora do núcleo: {{contato_coordenadora_neuro}}". O marcador é o WhatsApp da
   coordenadora da neuro, editável no painel, sem o nome dela (o nome da coordenadora não chega
   ao paciente). O valor não chega à Sofia de jeito nenhum: o marcador `valor_avaliacao_neuro`
   não existe, e a frase do valor saiu do Fato 23 (pedido do Victor, 16/12).
9. **Devolução:** a Sofia chama a coordenadora com o protocolo (estorno no Asaas, assinatura
   cancelada, comprovante); o prazo da ligação depois do estorno pode ficar vazio no painel.
10. **Sem testes automáticos.** O teste é real: o Alan conversando com a Sofia.
11. **Git:** tudo direto na `main`, sem branch.
12. **Copy é dado, não código: o modelo escolhe *qual* mensagem sai; o código escreve a
    mensagem.** Um texto fixo sai exatamente como está em `regras/`, sem dividir, cortar,
    resumir ou reescrever; só os marcadores (`{{nome}}`, valores, links e prazos do painel) são
    trocados, e quem troca é o código. Pedir ao modelo (prompt ou skill) não garante isso. Como
    o código garante:
    1. **Fonte única.** Os textos ficam só em `regras/`, cada um com o nome do pacote (ex.:
       `aviso.escolha`); nenhum texto de copy dentro do código. Quem muda um texto é o Alan ou
       o Victor, editando o arquivo; nem o código nem o Claude Code mudam texto.
    2. **O modelo pede pelo nome, nunca pelo texto.** Onde o caminho é previsível, a máquina de
       etapas manda o texto sem o modelo. Onde o modelo escolhe, a ferramenta recebe só o
       **nome**, de uma lista fechada com os textos permitidos naquela etapa. O modelo não
       preenche marcador.
    3. **Dois tipos de mensagem, dois caminhos de envio.** *Texto fixo:* uma citação do arquivo
       = uma mensagem do WhatsApp, com os botões exatos do arquivo; não passa pela divisão em
       bolhas nem pelas garantias que cortam texto (decisão 4). *Fala do modelo:* passa pelas
       garantias de saída e é dividida em bolhas. A única função que envia texto fixo recebe o
       nome e os valores dos marcadores; nenhuma função aceita texto livre no lugar dele.
    4. **Conferência no envio.** Antes de mandar, o texto montado é comparado com o do arquivo
       (com os marcadores trocados); se for diferente, não sai e a equipe é avisada. Cada
       mensagem enviada guarda o nome do texto e a versão do arquivo, e o painel mostra
       "texto fixo: <nome>".
    5. **Conferência ao ligar.** O sistema não sobe se um nome usado pelo código não existe em
       `regras/`, se falta marcador, se um botão passa de 20 caracteres ou se um texto com
       botões passa de 1024 caracteres (limite do WhatsApp). Nada é cortado para caber: vira
       pergunta ao Victor.
    6. **O modelo não imita texto fixo.** Fala livre que repete ou parafraseia um trecho grande
       de um texto fixo é trocada pelo texto verdadeiro, pelo nome, ou cortada.

    **Versões de um texto** (ex.: "quando a terapia é para outra pessoa, 'sobre você' vira
    'sobre a pessoa'"): cada versão existe escrita, com nome próprio; se não estiver escrita, é
    pergunta ao Victor, e o código não gera a variação.
13. **Número de WhatsApp: o mesmo da Sofia de hoje, só na troca** (o `WHATSAPP_PHONE_NUMBER_ID`
    do `.env` já é ele). A construção vai de 16/12 até **sexta, 18/12, à noite**; a troca é no
    **fim de semana (19–20/12)**, quando pouca gente usa a Sofia, e quem faz é o Victor: o
    webhook do número sai da Sofia antiga e passa para a nova. Não há repasse antes: até a
    troca, a Sofia nova não recebe nada pelo número (a Meta entrega cada mensagem a um
    endereço só). O prazo vale no lugar do "tudo entra junto, com calma" de
    `regras/implementacao/troca.md`.
14. **Região: Frankfurt.** O serviço web e o banco da Sofia nova são criados no Render em
    Frankfurt (a região não muda depois). A configuração da OpenAI segue como está (A4).
15. **Teste só depois da troca.** O Alan não testa a Sofia nova antes: o teste é no fim de
    semana, já pelo número. Tudo precisa estar pronto até sexta, 18/12, à noite.
16. **Sem cobrança de verdade por enquanto.** O Hamilton continua no sandbox do Asaas (sem
    chave de produção). O fluxo de pagamento é construído inteiro, sempre pelo Hamilton, e
    depois da troca a Sofia manda o link do sandbox a quem chega ao pagamento, paciente real
    ou não (decisão do Victor, 16/12). O pagamento de teste é confirmado no painel do sandbox
    (`docs/asaas.md`). Ligar a produção depois é só configuração no Hamilton.
17. **Modelos da Meta depois do fim de semana,** quando o Alan aprovar os textos. O código usa
    os nomes de `regras/implementacao/modelos-meta.md`; o que depende de um modelo ainda não
    aprovado não sai.
18. **O que a Sofia antiga faz: regra geral.** Se o pacote do Alan não fala de uma função, ela
    não é trazida da Sofia antiga e não existe na nova. Em detalhe:
    - **Lembrete a quem parou de responder:** a Sofia nova faz, como o pacote manda (núcleo,
      "Lembrete a quem parou de responder").
    - **Pesquisa:** só o que o pacote tem (contatos de acompanhamento e dos 60 dias); a pesquisa
      da Sofia antiga para.
    - **Cobrança dos pacientes antigos:** para (no lugar do que `troca.md`, "Transição", previa).
    - **Stripe:** para.
    - **Lembretes de agenda aos terapeutas:** param, embora o pacote dissesse "fica". As
      pendências da equipe do pacote (núcleo, "Pendências") são outra coisa e são construídas.
    - **Pedido de férias dos terapeutas:** está no pacote ("Fica"), então é construído.
    - **Aceite do encaminhamento assistido e conversa de cobrança:** não estão no pacote, não
      existem.
    - **Painel:** a coordenadora vê o histórico das conversas da Sofia nova e pode assumir
      qualquer uma. O histórico da Sofia antiga não é trazido.
    - **Na troca,** os agendadores de fora que chamam `/tasks/*` da Sofia antiga são
      desligados.

19. **Render em Frankfurt aprovado** (serviço web Starter e o Postgres pago mais barato), no
    endereço `*.onrender.com`. O webhook da Meta só muda na troca.
20. **Hamilton de produção desde a construção** (`hamilton-v2`), com os dados de produção. A
    terapeuta de teste é a Amanda Soares Alves (terapeuta 88, usuária `amandasa`): toda marcação
    de teste (construção e testes do Alan) vai para ela. O painel tem a lista de números de teste;
    conversa de número de teste só marca com a terapeuta de teste. Depois do pagamento no sandbox,
    o cadastro e a marcação seguem normais. Nada de dado real de paciente em log, commit ou print
    continua valendo.
21. **Tela de pendências no painel da Sofia nova,** para a coordenadora: os chamados, as
    pendências que a Sofia abriu, o pedido de férias e quem pagou e só pode começar mais tarde.
    Nesse último caso (não há rota no Hamilton para mudar o vencimento), a coordenadora assume a
    conversa no painel e resolve. A data da primeira sessão é a que a Sofia marcou.
22. **Pedido de férias entra,** porque está no pacote (`fluxos/terapia/prompts/equipe.md`): fica
    no banco da Sofia e aparece nas pendências do painel.
23. **Prompts e textos fixos editáveis no painel.** A configuração permite mudar qualquer prompt e
    qualquer texto fixo da Sofia. O pacote em `regras/` é o ponto de partida; o que a equipe salva
    no painel vale por cima dele, com histórico. As garantias da decisão 12 continuam: o modelo
    nunca muda texto, o texto sai exatamente como está (no painel ou no arquivo), e o painel
    recusa salvar um texto com botão acima de 20 caracteres, texto com botões acima de 1024 ou
    marcador desconhecido.
24. **Neuro e parceiros sem prompt por enquanto.** O Victor escreve os prompts (e os textos de
    parceiros) e põe pelo painel. Até lá, quem chega a esses fluxos vai para a coordenadora;
    quando o prompt existir no painel, o fluxo passa a funcionar sem mudar código.
25. **Faltou texto para um caso durante a construção:** o caso vai para a coordenadora e a falta
    é anotada em `regras/implementacao/duvidas.md`; a construção não para.
26. **Valores do painel:** `link_detalhes` = `/privacidade` da Sofia nova (página
    `docs/pagina-de-privacidade.html`); `link_google` e `link_google_notas` =
    https://maps.app.goo.gl/Be5jaFoqM29zAAY5A; `link_tabela_honorarios` e `link_crp` =
    https://site.cfp.org.br/servicos/tabela-de-honorarios/; `contato_coordenadora_neuro` =
    31 7400-2976. Não há mais playlist: a frase dos vídeos fica desligada.
27. **Indicações fora da Allos:** como estão no copy do Alan, sem recomendar pelo DDD.
28. **Sem aprovação do protótipo:** as telas valem quando passam no Playwright (desktop e
    celular), conferidas pelo revisor.
29. **Painel com login por pessoa,** criado pelo administrador, e registro de todo acesso a uma
    conversa. **Notificação com som no celular** da coordenadora (web push) entra.
30. **Na troca,** quem estava no meio de uma conversa com a Sofia antiga chega sem histórico: a
    Sofia nova reconhece pelo Hamilton ou começa pela identificação. Paciente antigo com dúvida
    de pagamento (Stripe) vai para a coordenadora.
31. **Indicações fora da Allos sem o DDD** (D-005): a Sofia não recomenda lugar pelo DDD da
    pessoa. Só saem as versões com a cidade (`_cidade`), quando a pessoa disse onde está; sem a
    cidade, o modelo pergunta. Na faixa até R$ 100, o item regional só entra com a cidade dita.
32. **Textos que faltavam** (D-001 a D-003): o Claude escreveu, a pedido do Victor, seguindo o
    padrão do Alan; cada um diz no "Quando" que foi escrito assim. Parceiros fica para depois
    (D-004).
33. **Copy sai pelo código; o modelo só fala onde não há copy** (gabarito da conversa,
    `docs/construcao/gabarito-carla.md`):
    - **Ordem da identificação:** vale a do gabarito, nome e idade antes de "pra você ou pra
      outra pessoa?". No prompt do Alan mudou só a ordem.
    - **Argumentos:** o modelo vê o texto de cada um, como o prompt das objeções diz, e escolhe
      pelo identificador; quem manda o texto, exato, é o código. O par de argumentos do gabarito
      não é obrigatório.
    - **Instruções do sistema** em `regras/nucleo/prompts/sistema.md`, escritas pelo Claude: o
      modelo diz o que a pessoa procura (`o_que_procura`) e, enquanto ela não disse, o código
      manda `identificacao.abertura` (na primeira mensagem) ou `identificacao.opcoes` (depois);
      resposta a objeção que o banco responde, se vier sem argumento ou sem a pergunta com os
      botões, é refeita uma vez (`refazer_com_argumento`).
    - **"Vocês atendem?"**, sem dizer o quê, recebe `identificacao.opcoes`.
34. **Nome completo nos dados, com a idade já dita** (16/12, Paulo): o pedido fica só com o
    nome, em texto próprio: "Me passa o seu nome completo?" (`dados.abertura_so_nome`, para si)
    e "Me passa o nome completo de {{paciente}}?" (`dados.abertura_outra_pessoa_so_nome`).
35. **A coordenadora põe a Sofia em qualquer etapa da venda** (17/12, Victor): na tela da
    conversa, o "Trocar" da célula Etapa devolve a conversa à Sofia na etapa escolhida, e ela
    retoma na hora pela abertura da etapa (os mesmos textos fixos de quando chega lá sozinha;
    antes, `conversa.sofia_de_volta`, se a conversa estava com a coordenadora). Na identificação
    nada sai: o que a pessoa já tinha dito é apagado e a Sofia pergunta do zero na próxima
    mensagem. Só no modo venda; modo e fluxo não se trocam à mão (o fluxo vai junto com a
    etapa). Uma etapa só fica impedida quando a Sofia quebraria ou diria algo falso (pagamento
    sem clínica escolhida, dados sem pagamento, horário sem dados). Quem já pagou não volta à
    identificação nem às etapas da venda, para não ser cobrado de novo. O "Devolver à Sofia"
    continua como era: devolve na etapa em que estava, sem falar.
36. **Textos novos por etapa, criados no painel** (17/12, Victor): a equipe cria um texto novo
    (`novo.<nome>`), com botões opcionais, e o liga a uma ou mais etapas da venda, com um "quando
    usar". Nessas etapas a Sofia escolhe o texto pelo nome, quando a situação bate com o "quando
    usar", e o código manda o texto exato (o caminho dos argumentos, decisão 33). As garantias
    das decisões 12 e 23 valem igual. Tirar o texto de todas as etapas é como desligá-lo.
37. **Ajustes na venda da terapia** (18/12, Victor, pelas conversas de teste no painel):
    - **Pedido de nome e idade:** sai o "Que bom! Qual o seu nome e a sua idade?" escrito pelo
      modelo; entra o texto fixo `identificacao.nome_e_idade` ("Pra gente começar, me conta qual é o seu nome e a sua idade, por favor?"),
      que o modelo escolhe pelo nome na identificação, como os textos novos da decisão 36, com a
      apresentação, a resposta curta ou o acolhimento na fala antes dele. Quando a pessoa já disse
      um dos dois, o modelo pergunta só o outro, com palavras dele. O pedido pronto sai uma vez
      por conversa. A primeira versão começava com "Com certeza, posso te ajudar com isso!"; nos
      testes do laboratório (18/12), essa frase só encaixava no pedido simples, e o Victor ficou
      com a segunda.
    - ~~**CPF no resumo dos dados**~~ (retirado em 21/12, pela coordenação, para não contradizer a página de privacidade): o resumo dos dados volta
      a ser só nome e idade (`dados.resumo`); sai o `dados.resumo_com_cpf` e a Sofia não guarda
      CPF nenhum, nem mascarado. Fica o `pagador_e_paciente`, que deixa os dados aproveitarem o
      nome completo de quem pagou, quando é a própria pessoa.
    - **A garantia em negrito:** na `decisao.escolha` e na `_sem_videos`, "Nas duas, você troca
      de terapeuta quando quiser. E, se não gostar, é só pedir que a gente devolve a primeira
      mensalidade." vai em negrito, sem mudar as palavras.
    - **O online na escolha das clínicas** (pelos testes do laboratório): na `decisao.escolha` e na
      `_sem_videos`, logo antes da garantia, "As sessões são semanais, de 50 minutos, por chamada
      de vídeo, sempre no mesmo dia e horário." Até ali, nenhum texto dizia que a terapia é
      online. Dúvida sobre o online fica com o `online_funciona` e o fato 17.
38. **Parcerias pelo doc de 15/12** (aprovada: Victor, 18/12; entrou em `regras/` em 21/12): o
    doc de 15/12 (Victor, validado com a Thainá) substitui a especificação de parceiros. Vale o
    que está em `docs/parcerias/plano-de-adaptacao.md`, seções 2.1 e 3, e a versão sugerida desse
    plano, que desde 21/12 está em `regras/fluxos/parceiros/`. A promessa da decisão 24 (bastaria
    pôr o prompt no painel) não vale para parceiros: o fluxo precisa de código (plano, seção 5).
    - **Escolhas abertas, com a recomendação do plano:**
      - A1: a 1ª bolha dos dados fica (`parceiros.dados_abertura`); a 2ª é a da terapia.
      - A3: `parceiros.aviso_escolha`, o `aviso.escolha` sem "a melhor opção e".
      - A4: o `parceiros.sigilo` sem o link; o link do `aviso.ia` leva à página de parceiros.
      - A10: sem etapa de pagamento; cadastro no Hamilton sem CPF e sem pagador, com a captação
        do parceiro marcada `is_parceria`.
      - A13: a Sofia monta o relatório e a pendência abre no painel da Sofia; a nota fiscal sai
        do Hamilton.
      - A15: o grupo 9 do banco fica em `regras/fluxos/parceiros/argumentos.md`, e o código junta
        ao banco da terapia.
      - A16: a identificação reconhece o atendimento pago "todo ou em parte" pelo parceiro.
      - A18: menor de 18 com vínculo segue a regra da terapia (não marca; um responsável entra em
        contato), e a coordenadora é avisada.
      - A19: a garantia do benefício em negrito, sem mudar as palavras.
    - **O que o laboratório mostrou (plano, seção 5.7) e como ficou:**
      1. A fala do modelo sai antes de o fluxo mudar, quando a identificação registra o parceiro.
      2. A identificação continua perguntando nome e idade a quem vem por parceiro.
      3. A identificação recebe a lista de parceiros ativos, e "convênio", "plano" ou "benefício"
         de uma prefeitura ou empresa vai para parceiros, que confere.
      4. Uma ferramenta própria registra o parceiro sem vínculo; a ficha que confirma sempre
         passa a "Sempre, a não ser que a pessoa já tenha dito que trabalha lá".
      5. No desconto em folha, `parceiros.sigilo_desconto_em_folha` no lugar do
         `parceiros.sigilo` (o mesmo texto com a frase do argumento
         `sigilo_parceiro_desconto_em_folha`).
      6. A montagem tira, para parceiros, os Fatos e as ferramentas de pagamento e de preço da
         terapia.
      7. Sem retomadas da decisão em parceiros, e sem texto novo para isso.
      8. Os textos que o laboratório apontou ficam para a equipe decidir, sem mudança por ora.
    - **Até a equipe ligar o interruptor `parceiros_no_ar` no painel, o fluxo de parceiros só
      atende os números de teste e o simulador;** quem chega de verdade por parceiro continua indo
      para a coordenadora, como antes.
    - **Fica fora desta entrega:** a rotina do mês (lembrete do dia 17, relatório do dia 22), as
      captações `is_parceria` no Hamilton, a página de detalhes de parceiros e as lacunas D1 e
      D3 a D7 (D2 foi decidida em 18/12).

39. **O horário continua depois do pagamento** (22/12, Thainá, a partir de um comentário do Alan). A
    ordem com o horário e o terapeuta antes do pagamento ficou no ar por algumas horas (commit
    ed126da) e saiu: mais passos até pagar, mais atrito e mais complexidade; e o que a Sofia
    apresenta é a Allos, não um terapeuta. Volta tudo como estava antes, inclusive textos e pitch.
    A migração 0005 fica, porque o banco já passou por ela; a tabela
    `terapia_horarios_guardados` não é usada.

40. **Sete ajustes na venda da terapia** (22/12, Thainá). A ordem não muda: clínica, pagamento,
    dados, horário.
    - **A IA** não fala depois de um texto pronto (menos na pergunta de preço), não manda fala sem
      letra, número ou emoji, não se apresenta duas vezes e, com o CPF na mão e o nome já dito, gera
      o pagamento na hora. Os textos contraem o artigo ("da sua filha").
    - **Nome e idade depois do pagamento.** A identificação só os registra, se a pessoa disser; sai
      o `identificacao.nome_e_idade` (decisão 37), também para parceiros, que já pedem os dois nos
      dados. O nome completo vem com o CPF (`pagamento.dados_pagador_nome_completo`), e o que falta,
      quando o pagamento cai (`dados.pago_idade`, `dados.pago_outra_pessoa`). Sai o `dados.resumo`:
      uma correção por escrito é registrada, e a conversa retoma de onde estava. A neuro continua
      pedindo o nome.
    - **Menor de 18 anos:** uma regra só. Saem a que chamava a coordenadora para menos de 11 anos e
      a que parava a venda do menor que procura para si; a Sofia pede o nome do responsável, e o
      terapeuta pede o termo (`equipe.menor_de_idade`, modelo a aprovar na Meta). Muda o Fato 20 e a
      A18 da decisão 38 (o menor com vínculo também informa o responsável e segue).
    - **Presencial com a coordenadora** (`docs/presencial/proposta.md`): a Sofia pergunta "pode ser
      online?" uma vez, junta a clínica, o nome, a idade e os dias, e abre a pendência; quem acha o
      horário na sede é a coordenadora, no painel. [Serve] leva ao pagamento, sem reservar; o horário
      é marcado quando ele cai. Quem paga enquanto ela procura recebe `presencial.pago_na_fila`, com
      [Quero a devolução], que a chama para o estorno, como no pedido por escrito. Em parceiros, quem só pode presencial vai direto para ela. Muda o
      Fato 17 ("e costuma ter fila").
    - **Faixas de R$ 200 e R$ 150:** uma conferência de vaga por vez, e a resposta em 60
      segundos, no lugar de 5 minutos (`verificacao_faixa_minutos`, no painel).
    - **15 minutos sem pagar:** um aviso por cobrança (`pagamento.espera_*`). O lembrete do dia
      seguinte continua.
    - **Simulador:** os avisos à terapeuta de teste vão sempre para o número dela no simulador
      (`5500900000088`), nunca a um WhatsApp de verdade, com texto e botões. As vagas, reservas e
      filas das faixas em conversas de teste contam só a terapeuta de teste.

41. **Testar os fluxos no simulador** (23/12; o pedido é da equipe, e o que estava em aberto foi
    decidido pelo Claude, porque a equipe pediu para seguir sem perguntas: a revisar).
    - **Três atalhos na conversa do simulador:** "Pagamento realizado", "Primeira sessão realizada"
      e "Pular para os 60 dias". Cada um roda o caminho de verdade daquele momento. Nada muda na
      cobrança, que continua em aberto no Hamilton e no Asaas.
    - **Troca de terapeuta em conversa de teste** fica só na conversa: há uma terapeuta de teste só,
      e o Hamilton recusa trocar um terapeuta por ele mesmo. A Sofia oferece de novo os horários
      dela, e no Hamilton fica o horário antigo.
    - **Os avisos de uma conversa simulada** vão para a coordenadora e a coordenadora da neuro do
      simulador, nunca a um WhatsApp de verdade, em qualquer `ENVIRONMENT`.
    - **Neuro:** o prompt foi escrito pelo Claude a partir da especificação do Alan e do pedido de
      23/12 (muda a decisão 24). A Sofia responde o que sabe, pede nome e idade e chama a coordenadora
      da neuro, no número de `contato_coordenadora_neuro`; o encontro é por chamada de vídeo. Sem
      cobrança. **Até a equipe ligar o interruptor `neuro_no_ar` no painel, só o simulador e os
      números de teste entram nesse fluxo;** quem chega de verdade continua indo para a coordenadora.
    - **Devolução:** o texto do Alan (`paciente.devolucao`) fica como está.

42. **Correção das falhas de 22/12** (23/12; a equipe pediu para resolver o que era programação, e
    os detalhes foram decididos pelo Claude: a revisar).
    - **Quem só pergunta na primeira mensagem** ("vocês atendem presencial?") recebe a resposta pelos
      Fatos e, logo depois, as opções prontas (`so_perguntou`, completa a decisão 33).
    - **Feriado nacional** não é oferecido como primeira sessão: passa para a semana seguinte. Carnaval
      e os outros pontos facultativos não contam.
    - **Textos novos,** juntando frases aprovadas: `dados.pago_nome_e_idade`, `dados.pago_nome`,
      `dados.pago_outra_pessoa_so_nome` e `conversa.na_coordenadora_neuro`.
    - **A coordenadora da neuro conta como equipe** pelo número de `contato_coordenadora_neuro`, e
      toda a equipe é reconhecida com e sem o nono dígito.
    - **Horário de uma lista anterior** vale enquanto a pessoa está escolhendo, se está livre e quem
      atende ainda serve ao que ela disse depois. A primeira data é recalculada.
    - **Quem adiou ou recusou o encontro da neuro e voltou a perguntar** tem chamado próprio
      (`neuro_voltou`), com frase nova.

43. **O modelo raciocina antes de responder** (23/12; a equipe pediu que o Claude testasse a Sofia
    com a IA de verdade, e os detalhes foram decididos por ele: a revisar).
    - **`gpt-6-luna` com `OPENAI_REASONING_EFFORT=medium`,** pela Responses API, com `store=False`
      (nada guardado na OpenAI). Sem raciocínio, ele acionava a crise em perguntas comuns ("qual a
      diferença entre as duas?") e chamava ferramentas sem motivo. O Chat Completions não aceita
      raciocínio com ferramentas.
    - **A crise que a IA chama sozinha e sem as palavras da pessoa é confirmada com ela uma vez.**
      Nos testes, o alarme de verdade sempre trouxe essas palavras, e o falso quase sempre veio
      vazio. Se a IA insistir, falhar ou chamar outra coisa junto, a crise é acionada na hora. O
      risco vem antes de tudo, também na primeira mensagem de quem pede terapia, e a crise encerra a
      vez da Sofia. Quando a coordenadora devolve a conversa, só um risco novo aciona outra vez.
    - **A pergunta com botões sai inteira,** mesmo repetindo palavras de um texto fixo.
    - **Pago e com dados faltando** (o nome completo, a idade, o responsável pelo menor), a Sofia
      anota os dias ditos e volta à pergunta; nada é marcado antes. Um nome só não é nome completo,
      mas quem diz de novo que é só esse segue com ele.
    - **Quem só pergunta o preço,** sem dizer o serviço, ouve que depende de ser terapia ou avaliação
      e recebe as opções. Na primeira mensagem, a apresentação sai antes do preço.

44. **Notas e respostas do acompanhamento numa tabela própria** (24/12; pedido do Victor, para os
    relatórios que a equipe vai tirar depois).
    - **`terapia_resultados`,** uma linha por conversa e uma coluna por dado, gravada quando cada
      resposta chega. Sem tela por enquanto: as colunas e as consultas estão em `docs/resultados.md`.
    - **Sem nome, telefone nem texto livre;** do motivo de saída, só a categoria. Quando a conversa é
      apagada, a linha fica sem o elo com ela (Q20 e Q21 da LGPD); a de teste é apagada.

45. **Lugares para indicar fora da Allos** (28/12, Thainá; `docs/lugares-e-duvida/proposta.md`).
    Substitui as decisões 27 e 31 e a planilha por capital.
    - **Até R$ 100:** a Sofia manda a Clínica Social da ABPBE, pergunta a cidade e passa o contato das
      clínicas-escola de faculdades de lá ou da cidade mais próxima que está na tabela. A pessoa liga
      e escolhe: sem regra por idade, sem falar de fila nem dos requisitos do lugar.
    - **Presencial fora de BH:** as mesmas clínicas-escola.
    - **A tabela** é `regras/fluxos/terapia/clinicas-escola.md`. O modelo escolhe só a cidade; os
      contatos saem como estão nela. Os da seção "Ligar antes de usar" não são indicados até a equipe
      confirmar por telefone.

46. **A dúvida vai para a coordenadora, e a Sofia continua** (28/12, Thainá; mesma proposta).
    - A Sofia responde o que sabe. O que não sabe, manda para a coordenadora (`mandar_duvida`) e
      pergunta se a pessoa quer continuar o cadastro ou esperar a resposta.
    - A coordenadora responde pelo painel sem assumir a conversa. Se a pessoa esperava, a Sofia retoma
      de onde parou.
    - Crise, devolução, pedido de falar com uma pessoa, áudio, arquivo e o encontro da neuro continuam
      passando a conversa.

47. **Preço que não cabe, vaga e fila só com textos prontos** (28/12, Thainá, pelas conversas de teste).
    - **Achou caro ou não pode pagar:** primeiro, a devolução do dinheiro da primeira mensalidade
      (`sem_fidelidade`, texto novo) e a escolha (`valor.escolha`); se a pessoa diz de novo, a sequência
      do valor. A IA não escreve nada nesses passos.
    - **Sai** a frase "a gente costuma dar mais valor ao que custa algum esforço" (`quem_paga_valoriza`).
    - **A vaga:** ao começar a conferir, a Sofia diz que leva cerca de 1 minuto e já explica a fila
      (`faixas.verificando`, `_tem_vaga` e `_sem_vaga`, textos novos). Sai a frase "costuma andar bem
      rápido", com o interruptor dela. A quem cobra a resposta, `faixas.ainda_verificando`.

48. **A dúvida, até o fim** (28/12, Thainá; completa a 46).
    - **Só textos prontos:** a dúvida vai inteira para a coordenadora, e a IA não escreve nada antes nem
      na volta, a não ser que a conversa estivesse numa pergunta escrita por ela.
    - **A resposta** sai com a linha "Resposta da coordenadora da clínica:" (`duvida.resposta`).
    - **Sem resposta:** a coordenadora recebe um segundo aviso em 3 horas (das 9h às 21h), e a pessoa,
      `duvida.ainda_espera` em 23 horas, no lugar do lembrete geral.
    - **Depois de 24 horas** sem a pessoa escrever, sai o modelo `inicio_contato_allos`, e a resposta vai
      quando ela escrever.

## Em aberto

- **Análise semanal:** limiares (8 pacientes, confiança do intervalo — o guia usa 90%, foi
  proposto 95% —, 20 usos por argumento), editáveis no painel; leitura de amostras de conversa
  desligada (só números) até a decisão de LGPD do item 91.
- **Segundo arquivo com o pagamento em conferência:** recomendado tratar como novo comprovante e
  conferir de novo no Asaas, sem passar a conversa para a coordenação.

---

## Decisões anteriores (Asaas e Sofia-2, 14 e 15/12/2026)

Copiadas do `demandas.md` do Hamilton. "A Sofia de hoje" e "a Sofia" ali se referem ao projeto
antigo; para a Sofia nova vale o que diz respeito ao comportamento e ao Hamilton.

### Decisões (grilling com o Victor)

- **A1.** Ordem: **primeiro o Asaas**, já construído como a Sofia-2 vai precisar
  (o identificador da conversa na cobrança, o webhook tratado uma vez só, a
  cobrança ligada à ficha do paciente). **Depois o Hamilton**, com as portas (API)
  que a Sofia-2 vai usar. O Asaas substitui o Stripe no Hamilton e na Sofia de hoje.
- **A2.** Ordem de preferência das formas de pagar: **Pix Automático** →
  **assinatura no cartão** → **Pix mês a mês** (a Sofia manda o Pix do mês).
- **A3.** Formas aceitas: **Pix e cartão**. Boleto não.
- **A4.** Fora do escopo: **LGPD, região do Render e configuração da OpenAI**.
  Ficam como estão.
- **A5.** Desenvolvimento só no **sandbox**. As chaves estão no `.env` como
  `ASAAS_TESTE_API_KEY` (sandbox) e `ASAAS_PROD_API_KEY` (produção). Em 14/12,
  as duas responderam 200.
- **A6.** **Toda a integração com o Asaas fica no Hamilton:** uma chave e um
  webhook só. O Hamilton cria o checkout e a cobrança, recebe os avisos do Asaas,
  liga cada cobrança à ficha e alimenta a nota fiscal. A Sofia pede o link por uma
  porta da API e o Hamilton avisa a Sofia quando o pagamento cai. **Isso muda o
  desenho do pacote** (lá, o checkout e o webhook ficam no núcleo da Sofia): ver
  o item 7 dos problemas.
- **A7 (P3b).** **A Sofia pede nome e CPF de quem paga na conversa,** antes do
  link, para o Hamilton criar o cliente no Asaas e liberar o Pix Automático. Isso
  **contraria o pacote** (`nucleo/lgpd.md`: "CPF só no checkout"): ver o item 16
  dos problemas.
- **A8 (P4a).** **Pagador separado do paciente no Hamilton:** um cadastro novo
  (nome, CPF, id do cliente no Asaas) que pode estar ligado a vários pacientes.
  `Paciente.cpf` fica, por causa das notas antigas.
- **A9 (P5a).** **Vencimento = dia do 1º pagamento**, todo mês, só para quem entra
  pelo Asaas. Quem já é paciente continua com o `dia_vencimento` atual. Dias 29 a 31
  vão para o último dia do mês.
- **A10 (P6a).** **A Sofia manda o valor, a clínica e a faixa** quando pede o link; o
  Hamilton grava os três e recusa valores fora da lista permitida.
- **A11 (P7).** **Stripe congelado para gente nova:** nenhum link novo de Stripe, no
  Hamilton nem na Sofia. As assinaturas atuais continuam como estão. A migração
  fica para depois.
- **A12 (P8a).** **A nota fiscal continua pela WebmaniaBR:** o pagamento do Asaas
  entra como `Pagamento` com `status_nfs='PENDENTE'` e a nota sai com os dados de
  quem pagou.
- **A13 (P9).** **Nenhum aviso do Asaas que gere custo.** Os lembretes e o Pix do mês
  são da Sofia.
- **A14 (P10b).** **A Sofia de hoje já passa a mandar o link do Asaas na conversa,**
  pela porta do Hamilton (A6). Não há etapa intermediária só com um botão no
  Hamilton.
- **A15 (P11b).** **Fim do vínculo:** a coordenação **recebe um aviso** e cancela a
  assinatura à mão no Asaas. Logo em seguida, ela já procura outro paciente para
  aquele terapeuta.
- **A16 (P12a).** **A neuro entra no Asaas,** com cartão parcelado. **O preço é
  definido na reunião com a coordenadora do núcleo de neuro;** o ideal é a Sofia
  não falar o preço e deixar isso com ela.
- **A17 (P13a).** A Sofia pede de quem paga: **nome completo, CPF e CEP.** O Asaas
  completa o endereço pelo CEP (testado no sandbox em 14/12), e a NFS-e sai com o
  tomador.
- **A18 (P14a).** **O CPF fica só no Pagador do Hamilton e no Asaas.** No histórico da
  Sofia, a mensagem com o CPF é mascarada logo depois de lida, e ele nunca vai para
  os logs.
- **A19 (P15a).** **Entrega:** Pix Automático = copia-e-cola numa bolha separada +
  imagem do QR; cartão = link da página da assinatura no Asaas, criada pela API;
  Pix do mês = copia-e-cola. O Pix Automático é oferecido primeiro.
- **A20 (P16b).** **Acabou a sessão gratuita.** A pessoa paga a primeira mensalidade
  antes de marcar, e a devolução substitui a gratuidade. **A venda do Alan entra por
  completo**, como no pacote. Isso amplia o escopo: a venda da Sofia-2 (Fase 4 do
  pacote) passa a fazer parte desta demanda.
- **A21 (P17b).** **O gerador de link manual continua no painel da Sofia,** que passa
  a chamar a porta do Hamilton (A6) no lugar do Stripe.
- **A22 (P18a).** **Neuro:** a coordenadora do núcleo gera a cobrança no Hamilton
  depois da reunião (valor e parcelas) e manda o link. A Sofia não fala de preço.
  *Falta decidir: o máximo de parcelas e quem paga a taxa do parcelamento.*
- **A23 (P19a).** **Aviso de fim do vínculo:** notificação no sino do Hamilton +
  pendência "Cancelar assinatura no Asaas · Fulano", que fecha sozinha quando o Asaas
  avisa que a assinatura foi cancelada.
- **A24 (P20a).** **Pagamento recebido:** com a janela de 24 h aberta, a Sofia
  confirma na conversa; fechada, usa o modelo `pagamento_recebido` (enviado à Meta
  em 14/12), e a coordenação vê no Hamilton.
- **A25 (P21a).** **Modelos da Meta enviados em 14/12** (ver abaixo). Até o
  `pix_do_mes` ser aprovado, a Sofia oferece só Pix Automático e cartão.
- **A26 (P22).** **Os avisos gratuitos do Asaas (e-mail) ficam ligados;** os pagos
  (SMS, WhatsApp, voz) ficam desligados.
- **A27 (neuro, 15/12).** **Neuro em até 5x no cartão.** A coordenadora do núcleo faz
  uma ligação com cada paciente; o preço e as parcelas se acertam ali, e ela gera a
  cobrança. *Falta decidir quem paga a taxa do parcelamento* (3,49% de 2 a 6x na
  tabela da conta).
- **A29 (15/12).** **A Allos paga a taxa do parcelamento da neuro.**
- **A30 (15/12).** **`paciente_novo_sem_resposta` termina com "pra combinar a primeira
  sessão?"** (aprovado pelo Victor). Reenviado à Meta em 15/12: PENDING, UTILITY.
- **A31 (15/12).** **O e-mail de cobrança vencida do Asaas é desligado,** se desligar
  não custar nada. Os outros e-mails gratuitos ficam ligados.
- **A32 (15/12).** **O Claude confere sozinho os itens do Hamilton** (pelo código e pela
  base, só com contagens) e **cria as portas** que a Sofia-2 vai usar. Também **testa
  sozinho no sandbox** as dúvidas do Asaas.
- **A33 (15/12).** **O chamado da coordenadora vai pelo `alerta_thaina`** e **a retomada
  combinada, pelo `inicio_contato_allos`**: os dois já estão aprovados como UTILITY.
  `chamado_coordenadora` e `retomada_combinada` não serão usados.
- **A34 (15/12).** **Sai o `sessenta_dias_lembrete`:** a Sofia não pergunta de novo a
  quem não respondeu ao contato dos 60 dias.
- **A35 (15/12).** **`vaga_aberta` vira `vaga_fila_atualizacao`,** escrito como
  atualização do pedido da fila, para passar como utilidade: "Oi, {{1}}! Aqui é a
  Sofia, da Allos. Atualização do seu pedido na fila da clínica-escola, no valor de
  R$ {{2}} por mês: abriu uma vaga pra você. Ela fica reservada até amanhã, às 21h.
  Você confirma?" · [Confirmar vaga] [Agora não dá] [Não preciso mais]. **Muda o texto
  do Alan** (`faixas.vaga_aberta`) e o primeiro botão: ver o item 24 dos problemas.
- **A36 (15/12).** **`sessenta_dias` vira `sessenta_dias_acompanhamento`,** escrito
  como acompanhamento do atendimento: "Oi, {{1}}! Aqui é a Sofia, da Allos. Este é o
  acompanhamento de dois meses da sua procura por terapia com a gente. De 1 (muito
  mal) a 10 (muito bem), como você tem se sentido nessa última semana? É só
  responder com o número." Muda o texto do Alan (`sessenta.abertura`).
- **A37 (15/12).** **O Alan não revisa nada:** o Victor revisou e aprovou os 89 itens
  "a revisar na implementação" (`../sofia/atualizacao_alan/revisao-sofia-2.md`), e o
  pacote pode ser mudado por nós. Os prompts e textos que faltam ficam com o Victor,
  noutra conversa; aqui fica a base: Asaas, Hamilton e as portas.
- **A38 (15/12).** **CPF na conversa, sem formulário à parte** (decisão final do
  Victor). A página de privacidade da Sofia (`/privacidade`) está no ar sem link;
  a virada para a Europa espera a OpenAI aceitar o projeto europeu.
- **A39 (15/12).** **A ativação do Pix Automático não é testada no sandbox** (exigiria
  uma segunda conta de sandbox com saldo). Ela é conferida na primeira autorização
  real. Por isso, o Pix Automático usa o **modo `MANUAL`**: o Hamilton cria cada
  cobrança mensal (de 2 a 10 dias úteis antes do vencimento), com a data que ele
  calcula (A9, começo adiado), sem depender de como o Asaas muda datas depois de
  autorizado.
- **A28 (P23, 15/12).** **A configuração de produção é do Victor com o Claude:**
  as chaves e o token do webhook no Render e a URL no painel do Asaas.
- **Conta bancária (15/12):** o Victor cadastrou. A API ainda responde
  `bankAccountInfo: PENDING`, provavelmente porque o Asaas está analisando.

### Modelos da Meta enviados (14/12/2026)

Script: `../sofia/scripts/criar_templates_sofia2.py` (WABA `2242993489987064`). Para
ver o status: `WHATSAPP_WABA_ID=2242993489987064 venv/bin/python
scripts/criar_templates_sofia2.py`, no repo da Sofia. Todos enviados como UTILITY;
a Meta pode reclassificar.

| Modelo | Situação em 14/12 |
|---|---|
| `pagamento_recebido`, `pos_primeira_sessao`, `pix_do_mes`, `paciente_novo`, `paciente_novo_sem_pagamento`, `paciente_novo_sem_resposta`, `confirmacao_primeira_sessao`, `mensalidade_em_aberto`, `vaga_fila_atualizacao`, `sessenta_dias_acompanhamento` | PENDING, UTILITY (15/12) — **em uso** |
| `retomada_combinada`, `chamado_coordenadora`, `vaga_aberta`, `sessenta_dias`, `sessenta_dias_lembrete` | PENDING, MARKETING — **não serão usados** (A33–A36). O token da Sofia não tem permissão para apagar modelos: se quiser limpar, apague no Gerenciador do WhatsApp. Modelo parado não custa nada. |
| `migracao_asaas` | Não enviado (a migração espera, A11) |
| `pos_primeira_sessao_parceiro`, `paciente_novo_parceiro` | Não enviados (texto ainda a escrever pela equipe) |

`chamado_coordenadora` e `pagamento_recebido` estão marcados como "a revisar na
implementação" no pacote: o Alan ainda não aprovou esses textos. Se ele mudar algum,
o modelo precisa ser editado na Meta.

### O que já foi verificado (14/12/2026, sandbox, com dados fictícios)

- Funcionam: criar cliente, cobrança Pix, cobrança por boleto, cobrança em que o
  pagador escolhe a forma, QR code do Pix, assinatura mensal, link de pagamento,
  baixa "recebido em dinheiro". Nenhum webhook está cadastrado na conta.
- **Checkout do Asaas** (`POST /checkouts`): cobrança avulsa com Pix e cartão
  funciona; assinatura **só no cartão**. Pix recorrente o Asaas recusa ("CREDIT_CARD
  é o único método permitido para RECURRENT"; "DETACHED é obrigatório para PIX").
- **Pix Automático** (`POST /pix/automatic/authorizations`): funciona no sandbox.
  Um QR code só paga a 1ª mensalidade (`immediateQrCode`) e autoriza os meses
  seguintes. **Exige `customerId`**, ou seja, o cliente (nome e CPF) tem de existir
  **antes** de gerar o QR.
- **Conta de produção:** documentos e dados comerciais aprovados; **conta
  bancária ainda PENDENTE** (consultado em 14/12 às 21h). Tarifas da conta: cartão
  à vista R$ 0,49 + 2,99%, dinheiro em 32 dias; a promoção de R$ 0,99 venceu em
  17/11/2026.
- **Hamilton:** `Paciente.cpf` existe (`principais/models.py:487`), mas é
  **opcional e único** e foi criado para a NFS-e. O Stripe está no Hamilton
  (`webhooks_stripe.py`, `stripe_sync.py`, aba "Cartão") **e** na Sofia
  (`app/services/stripe_client.py`, `pagamentos.py`): a integração está duplicada.
  O webhook do Hamilton grava R$ 200 fixo no código.
- **Sofia de hoje (`app/config.py`):** `preco_terapia_mensal=250`,
  `preco_clinica_allos=500`, `preco_neuro=1000`, `preco_terapia_minimo=200`,
  `preco_terapia_primeira_oferta=220`.

### Fase 3 do `conferir.md`, no sandbox (15/12/2026)

Testes com um script descartável, fora do repositório (cliente fictício; as assinaturas foram apagadas no fim).

- **Criar a assinatura já gera a 1ª cobrança** e adianta o `nextDueDate` da
  assinatura em um mês. A cobrança traz `subscription`, `customer` e o
  `externalReference` da assinatura: é isso que liga o pagamento ao vínculo.
- **Mudar a data (quem paga hoje e começa depois):** `PUT /subscriptions/{id}` com
  `nextDueDate` **não mexe na cobrança já gerada**, nem com
  `updatePendingPayments: true`. A cobrança gerada muda com `POST /payments/{id}`
  (`dueDate`). Vale para Pix e cartão. Para não duplicar, as duas mudam juntas: a
  cobrança gerada vai para a data X e a assinatura para X + 1 mês.
- **Trocar a forma de pagar:** `PUT /subscriptions/{id}` com `billingType` e
  `updatePendingPayments: true` troca também a cobrança pendente (Pix ↔ cartão).
  Pix Automático ↔ cartão não é troca: cancela uma e cria a outra.
- **Cancelar sem apagar a mensalidade em aberto:** `status: INACTIVE` para de gerar
  cobranças e **mantém as que existem** (testado). O `DELETE` apaga as pendentes e as
  vencidas (documentação do Asaas). No fim do vínculo, usar INACTIVE.
- **Pagamento feito por fora:** `POST /payments/{id}/receiveInCash` funciona,
  inclusive com a assinatura inativa (status `RECEIVED_IN_CASH`).
- **Cartão:** a assinatura sem dados do cartão gera a cobrança com `invoiceUrl`, onde a
  pessoa põe o cartão. Mudar a data funcionou antes de haver cartão; com cartão
  salvo, a documentação pede a tokenização ligada na conta.
- **Pix Automático (modo `SUBSCRIPTION`):** a resposta traz `payload` (copia-e-cola),
  `encodedImage` (imagem do QR), `subscriptionId`, `startDate`, `finishDate`,
  `retryPolicy`; cancelar é `DELETE /pix/automatic/authorizations/{id}`. **Não deu
  para testar a ativação**: pagar o QR no sandbox exige uma segunda conta de sandbox,
  com saldo (`POST /pix/qrCodes/pay`). Sem isso, ficam em aberto: mudar a data depois
  de autorizado e o que chega no webhook. O modo `MANUAL` (o Hamilton cria cada
  cobrança, de 2 a 10 dias úteis antes) dá controle total da data.
- **Avisos de estorno (webhook):** `PAYMENT_REFUNDED`, `PAYMENT_PARTIALLY_REFUNDED`,
  `PAYMENT_REFUND_IN_PROGRESS`, `PAYMENT_REFUND_DENIED`,
  `PAYMENT_RECEIVED_IN_CASH_UNDONE` e os de chargeback (`PAYMENT_CHARGEBACK_*`). Pix
  Automático: `PIX_AUTOMATIC_RECURRING_AUTHORIZATION_ACTIVATED` / `..._REFUSED`
  (`PAYMENT_RECEIVED` sozinho não garante a autorização ativa).
- **Voltar ao WhatsApp depois de pagar:** o checkout aceita `successUrl` de `wa.me`.
  A cobrança e a assinatura, não: exigem um site cadastrado em Minha Conta →
  Informações, e a volta teria de passar por uma página desse domínio
  (`allos.org.br`).

### Problemas e inconsistências para levar ao Alan

1. **"A Allos já usa o Asaas para o cartão"** (pacote, núcleo, seção Asaas). Não é
   verdade no código: o cartão é Stripe, no Hamilton e na Sofia, e a conta do
   Asaas não tem nenhum webhook.
2. **O checkout do Asaas não faz Pix recorrente.** O desenho do pacote ("checkout
   sem dados do cliente; a pessoa autoriza o Pix Automático ali mesmo") não é
   possível: o checkout faz assinatura só no cartão.
3. **O Pix Automático exige o cliente antes (nome e CPF),** e o pacote proíbe pedir
   CPF na conversa (regra 8 do `CLAUDE.md` do pacote e vários outros pontos). Na
   reunião, o Paulo disse que essa proibição é um engano (é uma regra do antigo
   WhatsApp Pay) e que o CPF pode ir na conversa. **O pacote não foi atualizado.**
   Sem resolver isso, a forma de pagar preferida (Pix Automático) não sai.
4. **Quem paga não é o paciente,** diz o pacote (pai, namorada). Mas o Hamilton
   guarda o CPF no paciente e o exige **único**: um pai que paga por dois filhos
   não cabe. O cliente do Asaas (quem paga) precisa ser separado do paciente.
5. **Dia do vencimento: três regras diferentes.** No pacote, é o dia do 1º
   pagamento. No Hamilton, é `Paciente.dia_vencimento` (coordenação) ou o dia da
   1ª consulta. No Stripe de hoje, é o dia 10.
6. **Preços: três lugares diferentes.** Na reunião e no pacote: Clínica Allos
   R$ 500, clínica-escola R$ 250, faixas de R$ 200 / 150 / 100. Na Sofia de hoje:
   250 / 500 / piso 200 / primeira oferta 220 (o pacote tira o desconto negociado).
   No Hamilton: R$ 200 fixo no webhook do Stripe, mais o `vlr_sessao` de cada
   paciente.
7. **Onde mora a integração com o Asaas.** O pacote põe o checkout e o webhook no
   **núcleo da Sofia**, e o cliente e a assinatura ligados à ficha **no Hamilton**.
   Hoje o Stripe está nos dois. Isso precisa de uma decisão (pergunta em aberto).
8. **Nota fiscal.** Para o pacote, "a nota sai com os dados do checkout" (de quem
   paga). O Hamilton emite pela WebmaniaBR com os dados do paciente. O Asaas também
   emite. Fica em aberto quem emite e com os dados de quem.
9. **Encaminhamento.** O pacote tira a proposta de duas opções e o aceite do
   terapeuta: a Sofia escolhe e marca direto. O Hamilton acabou de ganhar o
   encaminhamento assistido (a Thainá escolhe, vínculo automático no "Aceito").
   Parte desse trabalho vai sair.
10. **Contrato.** O pacote diz "não há contrato" na venda nova. O Hamilton tem
    `ContratoPaciente` + Autentique. Os contratos de quem já é paciente continuam.
11. **Cancelar a assinatura apaga a mensalidade vencida** (pacote, "Conferir"). O
    fim do vínculo precisa cancelar as cobranças futuras **sem** apagar a em aberto:
    é preciso testar no sandbox.
12. **A conta bancária de produção continua pendente.** Sem ela, a Allos recebe mas
    não saca.
13. **O cartão leva 32 dias para cair** na conta (tarifa da conta). O Pix cai em
    1 dia. Isso pesa na escolha da forma padrão.

14. **O pacote fixa "CPF só no checkout do Asaas"** como decisão de LGPD
    (`nucleo/lgpd.md`, Q14/Q30). Junto com o item 3, isso torna o Pix Automático
    impossível pelo caminho do pacote. Resolver sem mexer na LGPD exige uma página
    própria (pergunta em aberto).
15. **Pacientes antigos:** o Alan disse em 14/12 "não se preocupe com pacientes
    antigos" (`troca.md`), mas a troca do Stripe pelo Asaas afeta justamente as
    assinaturas atuais. A equipe precisa decidir.

16. **CPF na conversa (decisão A7)** contraria o `nucleo/lgpd.md` do pacote ("CPF
    só no checkout do Asaas", Q14/Q30) e a regra 8 do `CLAUDE.md` do pacote. Na
    reunião, o Paulo disse que a regra da Meta não existe. O Alan precisa atualizar
    o pacote, senão o Claude Code da Sofia-2 vai desfazer isso.
17. **Neuro sem preço na conversa (A16).** O pacote tem `preco_neuro` (R$ 1.000) e
    um "texto do valor" da neuro que a equipe escreveria. Com o preço definido na
    reunião com a coordenadora do núcleo, esse texto muda de papel.

18. **`paciente_novo_sem_resposta` termina com variável** ("...se já chamou
    {{paciente}}?"), e a Meta recusa. O pacote diz que "nenhum modelo começa ou
    termina com variável", mas esse termina. Sugestão para o Alan: "...se já chamou
    {{paciente}} pra combinar a primeira sessão?".
19. **E-mail do Asaas ligado (A26) x "nenhum aviso de atraso ao paciente"** (pacote,
    Mensalidades). Os e-mails gratuitos do Asaas incluem o de cobrança vencida. É
    preciso escolher, no painel do Asaas, só os que não são de atraso, ou o Alan
    aceita.
20. **A20 amplia o escopo:** sem sessão gratuita, a venda inteira do Alan (aviso de IA,
    descoberta, apresentação, objeções, faixas, pagamento, dados, horário) precisa
    estar pronta antes de o Asaas ir ao ar na conversa. Não dá para ligar só o
    pagamento na Sofia de hoje: o roteiro de hoje promete a primeira sessão
    gratuita.

21. **A Meta reclassificou 5 modelos para MARKETING:** `retomada_combinada`,
    `chamado_coordenadora`, `vaga_aberta`, `sessenta_dias` e
    `sessenta_dias_lembrete`. Marketing custa mais e a entrega é limitada. O pior
    caso é o `chamado_coordenadora`, que é uma mensagem interna (crise, inclusive):
    não pode depender de modelo de marketing. O pacote já previa esse risco para a
    retomada e para os 60 dias ("Conferir · Categoria de cada modelo").
22. **A chave Pix da conta do Asaas é aleatória (EVP),** não o CNPJ. O Pix de cada
    cobrança não depende disso, mas a página de detalhes e quem conferia o Pix na
    chave CNPJ precisam saber.
23. **Nenhum dos 92 itens de `revisao-do-alan.md` foi revisto.** Pelo pacote, nenhuma
    fase começa com os itens dela abertos. Para o que fazemos primeiro, os da Fase 3
    (15 trocas, 25 troca de terapeuta e assinatura, 53 cobrança já gerada de quem
    começa mais tarde) e os da Fase 4 sobre pagamento (4, 10, 19, 24, 52, 54, 56).

24. **Mudanças nos modelos que tocam textos do Alan (A33–A36):** o chamado da
    coordenadora e a retomada combinada vão por modelos de hoje, com outro texto
    (`coordenadora.chamado` e `retomada.chamada` passam a valer só dentro da janela);
    sai o lembrete dos 60 dias (`sessenta.lembrete`); `faixas.vaga_aberta` ganha
    texto e botão novos; e `sessenta.abertura` ganha texto novo. O pacote precisa ser atualizado, senão o Claude Code da
    Sofia-2 vai procurar os modelos antigos.

### O que mudou em relação ao plano do Alan (15/12/2026)

| # | No pacote do Alan | O que decidimos | Decisão |
|---|---|---|---|
| 1 | Fases em ordem (0 → 9); nada vai ao ar antes da Fase 9, e tudo sobe de uma vez | O Asaas (Fase 3) vem antes, sozinho; depois, as portas do Hamilton | A1 |
| 2 | Fase 0 põe o servidor em Frankfurt e a OpenAI com residência na Europa | Fora do escopo: LGPD, Render e OpenAI ficam como estão | A4 |
| 3 | Checkout e webhook do Asaas no núcleo da Sofia | Toda a integração no Hamilton; a Sofia pede pela API e é avisada | A6 |
| 4 | Checkout criado sem dados do cliente; CPF nunca na conversa | A Sofia pede nome, CPF e CEP; o Hamilton cria o cliente antes do link | A7, A17 |
| 5 | Pix Automático autorizado "no pagamento do checkout" (o Asaas não permite) | Pix Automático pela API (um QR que paga e autoriza); cartão por assinatura criada pela API | A19 |
| 6 | Cliente do Asaas ligado à ficha | Pagador separado do paciente (um pagador, vários pacientes) | A8 |
| 7 | "Preços no Asaas: um por clínica e faixa" | A Sofia manda o valor, a clínica e a faixa; o Hamilton confere numa lista | A10 |
| 8 | "Conferir se a Allos usa a nota do Asaas" | A nota continua na WebmaniaBR, com os dados de quem pagou | A12 |
| 9 | Fim do vínculo: o código cancela a assinatura sozinho (menos na troca) | A coordenação recebe o aviso e cancela à mão | A15, A23 |
| 10 | Neuro: a Sofia fala do valor com um texto que a equipe escreve | A Sofia não fala de preço; a coordenadora liga para cada paciente e gera a cobrança, em até 5x | A16, A22, A27 |
| 11 | O painel perde o piso de desconto | O gerador de link manual continua no painel da Sofia, chamando o Hamilton | A21 |
| 12 | Nenhum aviso de atraso ao paciente; avisos do Asaas a decidir | E-mails gratuitos do Asaas ligados; os pagos desligados | A26 |
| 13 | Pacientes antigos migram pelo `migracao_asaas` (opcional) | Stripe congelado para gente nova; a migração espera | A11 |
| 14 | Modelos da Meta aprovados na Fase 9 | Enviados em 14 e 15/12; chamado e retomada por modelos de hoje; sem lembrete dos 60 dias; vaga da fila reescrita | A25, A33–A35 |
| 15 | Vencimento = dia do 1º pagamento | Igual, e dias 29 a 31 vão para o último dia do mês | A9 |
| — | Sem sessão gratuita; venda completa | **Igual ao pacote** | A20 |


### O que ainda falta entrar no plano

**Decisões que faltam (Victor/Alan):**
- Quem paga a taxa do parcelamento da neuro (A27).
- O novo fim do `paciente_novo_sem_resposta` (item 18).
- Os 5 modelos que viraram marketing (item 21): reescrever, aceitar o custo ou trocar
  o canal (o `chamado_coordenadora` poderia virar notificação no Hamilton).
- O e-mail do Asaas que avisa de cobrança vencida (item 19).
- Os itens de `revisao-do-alan.md` das fases que vêm primeiro (item 23).

**O que a equipe precisa levantar (`conferir.md` do pacote), por parte:**
- *Asaas:* se o Pix Automático está liberado na conta de produção (no sandbox
  está); como mudar a data da cobrança que o Asaas já gerou (inclusive no Pix
  Automático); como cancelar a assinatura sem apagar a mensalidade em aberto; como
  trocar a forma de pagar; como registrar um pagamento feito por fora; os nomes dos
  avisos de estorno e de checkout pago. *Tudo isso dá para testar no sandbox.*
- *Hamilton:* se a primeira sessão só é registrada depois de acontecer; se a
  remarcação atualiza a agenda; se o fim do vínculo é registrado em dia; o campo do
  responsável do menor; quem atende criança; se falta alguma tag; se supervisores e
  WhatsApps da equipe estão cadastrados.
- *Fase 4:* a lista final dos dados que a Sofia pede; a nota fiscal com o contador;
  a planilha de encaminhamento externo conferida por telefone; os links (Google,
  CRP, tabela de honorários); o critério da Clínica Allos.

**As portas do Hamilton que a Sofia-2 vai usar (depois do Asaas):**
- *Leitura:* horários livres de cada terapeuta para paciente novo; perfil (clínica,
  gênero, idade, abordagem, temas, idades que atende, casos combinados); tags
  (Homem/Mulher, Abordagem, Presencial, Clínica Allos, Não atende X, Poucos horários,
  Prioridade, Novato), com a troca manual marcada e a explicação ao passar o mouse;
  primeira sessão; vínculo e situação no 60º dia; contatos da equipe e de quem
  supervisiona cada terapeuta.
- *Escrita:* cadastro depois do pagamento (sem nada da descoberta); marcação da
  primeira sessão e vínculo; troca de terapeuta; situação do pagamento de cada mês;
  pendências da equipe (dono, prazo, nível, o que fecha).
- *Sai do Hamilton para gente nova:* o pedido de encaminhamento com escolha da
  coordenação e o contrato na venda nova.

**O resto da Sofia-2 (A20):** como acabou a sessão gratuita, o Asaas só vai ao ar na
conversa junto com a venda nova inteira: núcleo (Fases 1 e 2), venda (Fase 4) e o
depois da venda (Fase 5), além do painel (7) e do laboratório (8). O pacote cobre
isso, mas este documento ainda não tem esse plano.

### Perguntas em aberto (próximas da entrevista)

- **Categoria dos modelos novos:** a Meta reclassificou os anteriores horas depois do envio. Conferir em 16/12 se `vaga_fila_atualizacao` e `sessenta_dias_acompanhamento` continuam UTILITY.

Ver a rodada 3, na conversa de 14/12. As respostas entram como A17 em diante.

---
