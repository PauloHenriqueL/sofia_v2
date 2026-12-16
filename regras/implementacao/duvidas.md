# Dúvidas da implementação

Quando o pacote não responde, ou duas partes dele discordam, o Claude Code registra aqui e para aquela parte até a equipe responder. Se a resposta muda uma regra, um texto ou um prompt, a equipe leva ao Alan, e a mudança entra no pacote (no arquivo da regra), não só no código.

```
### D-001 · AAAA-MM-DD · Fase N
- Onde: arquivo e seção do pacote
- O que falta ou discorda:
- Por que importa (o que dá errado se a implementação supuser):
- Opções, se houver:
- Resposta (quem, quando):
- O que mudou no pacote:
```

### D-001 · 2026-12-16 · Construção (versões por extenso)
- Onde: `fluxos/terapia/textos-fixos.md`, `pagamento.forma`
- O que falta ou discorda: "Se o Pix Automático não estiver liberado na conta da Allos, o botão e a explicação dele saem." O pacote não escreve o texto que fica. A leitura provável é só "Como prefere pagar?", com [Pix todo mês] [Cartão], mas não está escrito se "Dá pra cancelar quando quiser, pelo próprio app." é parte da explicação do Pix Automático.
- Por que importa (o que dá errado se a implementação supuser): pela decisão 12, a versão precisa existir escrita; sem ela, com o Pix Automático desligado, o código teria de cortar o texto.
- Opções, se houver: escrever `pagamento.forma_sem_pix_automatico` como "Como prefere pagar?", botões [Pix todo mês] [Cartão]; ou o Alan escreve outra.
- Resposta (quem, quando): Victor, 16/12: seguir o padrão do Alan; o Claude escreveu.
- O que mudou no pacote: `pagamento.forma_sem_pix_automatico` ("Como prefere pagar?", [Pix todo mês] [Cartão]).

### D-002 · 2026-12-16 · Construção (versões por extenso)
- Onde: `fluxos/terapia/textos-fixos.md`, `dados.abertura`, bolha para outra pessoa
- O que falta ou discorda: "se a idade já foi dita, o pedido fica só com o nome." O pacote não escreve essa versão do "Me passa o nome completo e a idade de {{paciente}}?".
- Por que importa (o que dá errado se a implementação supuser): sem a versão escrita, o código teria de tirar "e a idade" do texto, o que a decisão 12 proíbe; ou pediria de novo a idade já dita.
- Opções, se houver: "Me passa o nome completo de {{paciente}}?" (proposta, não escrita no pacote).
- Resposta (quem, quando): Victor, 16/12: o Claude escreve.
- O que mudou no pacote: `dados.abertura_outra_pessoa_so_nome` ("Me passa o nome completo de {{paciente}}?").

### D-003 · 2026-12-16 · Construção (versões por extenso)
- Onde: `nucleo/textos-fixos.md`, `coordenadora.chamado`
- O que falta ou discorda: "com a janela com ela aberta, vai direto, sem o cumprimento". Não está escrito se o cumprimento é só "Oi, {{nome}}!" ou também "Aqui é a Sofia, da Allos.".
- Por que importa (o que dá errado se a implementação supuser): a versão de janela aberta não existe escrita; o código teria de cortar o começo do texto.
- Opções, se houver: (a) "Aqui é a Sofia, da Allos. {{quem}} {{motivo}}. A conversa está no painel."; (b) "{{quem}} {{motivo}}. A conversa está no painel."
- Resposta (quem, quando): Victor, 16/12, deixou com o Claude: sai só "Oi, {{nome}}!".
- O que mudou no pacote: `coordenadora.chamado_janela_aberta`.

### D-004 · 2026-12-16 · Construção (versões por extenso)
- Onde: `fluxos/parceiros/especificacao.md`, 3.3; `fluxos/terapia/textos-fixos.md`, `dados.abertura`
- O que falta ou discorda: parceiros diz que, quando o parceiro paga tudo, "o `dados.abertura` sai na versão que começa em 'Agora só faltam uns dados'". Essa versão não existe: a frase "Recebi o seu pagamento. Agora só faltam uns dados…" saiu do `dados.abertura` em 15/12, e o texto completo da versão sem o pagamento não está escrito.
- Por que importa (o que dá errado se a implementação supuser): o fluxo de parceiros não teria o texto de abertura dos dados (hoje parceiros vai para a coordenadora, decisão 24, então não bloqueia a troca).
- Opções, se houver: "Agora só faltam uns dados, e aí a gente acha o seu horário." (proposta, tirada da frase antiga sem "Recebi o seu pagamento."), seguida do pedido.
- Resposta (quem, quando): Victor, 16/12: parceiros ainda vai ser montado; o foco é a terapia.
- O que mudou no pacote: Nada por enquanto; quem chega por parceiro vai para a coordenadora (decisão 24).

### D-005 · 2026-12-16 · Construção (versões por extenso)
- Onde: `docs/decisoes-da-equipe.md`, decisão 27; `fluxos/terapia/textos-fixos.md`, `fora.presencial_*` e `fora.presencial_nenhuma_2`
- O que falta ou discorda: a decisão 27 diz "como estão no copy do Alan, sem recomendar pelo DDD", mas os textos do Alan dizem "olhando o seu DDD", e a regra do pacote só troca pelo lugar "quando a pessoa disse o lugar". As versões `_cidade` foram escritas; não está claro se as versões com "olhando o seu DDD" continuam valendo, ou se a Sofia passa a perguntar a cidade antes de indicar.
- Por que importa (o que dá errado se a implementação supuser): decide quais textos `fora.presencial_*` o código pode escolher e se falta uma pergunta da cidade (que não existe escrita).
- Opções, se houver: (a) DDD só quando a pessoa não disse o lugar, como no pacote; (b) só as versões `_cidade`, com uma pergunta da cidade a escrever.
- Resposta (quem, quando): Victor, 16/12: não recomendar pelo DDD da pessoa (decisão 31).
- O que mudou no pacote: As versões com "olhando o seu DDD" não são usadas; só as versões `_cidade`.

### D-006 · 2026-12-16 · Construção (núcleo)
- Onde: `nucleo/especificacao.md` (crise, lista de sinais); `implementacao/contratos.md`
- O que falta ou discorda: a lista SINAIS_CRISE (palavras que acionam a crise sem passar pelo modelo) não está no pacote.
- Por que importa (o que dá errado se a implementação supuser): sem a lista, a crise só sai quando o modelo chama `acionar_crise`.
- Opções, se houver: a equipe preenche a lista no painel (valor `sinais_crise`, hoje vazio).
- Resposta (quem, quando): Orquestrador, 16/12: fica como está; a lista começa vazia e é editável no painel; a crise segue coberta pela ferramenta `acionar_crise`.
- O que mudou no pacote: Nada; valor `sinais_crise` no painel, vazio.

### D-007 · 2026-12-16 · Construção (núcleo)
- Onde: textos com "Com a lista" ou "vira lista" (`descoberta.nota_*`, `sessenta.*`, `horario.lista`, `reconhecimento.qual_atendimento` com mais de três opções)
- O que falta ou discorda: a mensagem de lista do WhatsApp exige o rótulo do botão que abre a lista (até 20 caracteres), e ele não está escrito.
- Por que importa (o que dá errado se a implementação supuser): sem rótulo a lista não sai.
- Opções, se houver: valor `botao_lista` no painel, hoje "Escolher" (provisório, editável).
- Resposta (quem, quando): Orquestrador, 16/12: fica "Escolher", como valor do painel. Escrito pelo Claude (16/12), com autorização do Victor.
- O que mudou no pacote: Valor `botao_lista` no painel = "Escolher" (escrito pelo Claude, 16/12).

### D-008 · 2026-12-16 · Construção (núcleo)
- Onde: `nucleo/especificacao.md`, garantias (valor em reais só pelas mensagens de preço); decisão 5
- O que falta ou discorda: quando a fala do modelo traz valor em reais, o núcleo pede que ele refaça a resposta sem o valor. Essa instrução ao modelo (não vai à pessoa) não está no pacote; ficou escrita no código (`montagem.REFAZER_SEM_VALOR`). O mesmo vale para o resumo do chamado quando o fluxo ainda não está pronto ("chegou ao fluxo X, que ainda não tem prompt na Sofia"), que só vai ao painel.
- Por que importa (o que dá errado se a implementação supuser): são frases do sistema, não copy; se o Alan quiser outras, troca-se no código.
- Opções, se houver: deixar assim, ou o Alan escreve as duas.
- Resposta (quem, quando): Orquestrador, 16/12: as duas frases saem do código e vão para `regras/`, editáveis no painel como os outros prompts; o texto continua o escrito pelo Claude.
- O que mudou no pacote: Novo `regras/nucleo/prompts/sistema.md`, com `## refazer_sem_valor` e `## resumo_fluxo_nao_pronto` (nomes `sistema/refazer_sem_valor` e `sistema/resumo_fluxo_nao_pronto`), escrito pelo Claude em 16/12.

### D-009 · 2026-12-16 · Construção (núcleo)
- Onde: `nucleo/especificacao.md`, chamada da coordenadora; `conversa.na_coordenadora`
- O que falta ou discorda: quando o chamado passa a conversa no meio de uma resposta (ex.: o fluxo ainda não está pronto), a pessoa não recebe nada naquela vez; o `conversa.na_coordenadora` só sai quando ela escrever de novo, como diz o texto ("uma vez, antes de a coordenadora escrever").
- Por que importa (o que dá errado se a implementação supuser): a pessoa pode ficar sem resposta até a coordenadora escrever.
- Opções, se houver: (a) como está; (b) mandar `conversa.na_coordenadora` logo no chamado.
- Resposta (quem, quando): Orquestrador, 16/12: a pessoa nunca fica sem resposta. Quando um chamado passa a conversa e a pessoa não recebeu nada naquela vez, `conversa.na_coordenadora` sai na hora e conta como a "uma vez só" (não sai de novo na próxima mensagem).
- O que mudou no pacote: Opção (b). O texto não muda; muda quando ele sai.

### D-010 · 2026-12-16 · Construção (fluxos)
- Onde: `fluxos/terapia/textos-fixos.md`, `horario.lista`
- O que falta ou discorda: o texto traz três linhas de exemplo ("1. Quarta, 15h, a partir de 16/12") sem marcador; os horários de verdade não têm onde entrar. O fluxo passa as linhas em `{"linhas": [...]}` e os botões em `opcoes`, mas o núcleo manda o exemplo como está (visto no teste local).
- Por que importa (o que dá errado se a implementação supuser): a pessoa recebe horários que não existem, diferentes dos botões.
- Opções, se houver: (a) o núcleo troca as linhas numeradas do exemplo pelas `linhas` (só nos textos dinâmicos); (b) o texto ganha um marcador `{{horários}}`.
- Resposta (quem, quando): Claude (orquestrador), 16/12: (a). As três linhas numeradas são exemplo. Em `horario.lista` o núcleo troca só o bloco das linhas numeradas pelas linhas que o fluxo montou; a conferência no envio exige que todo o resto seja idêntico ao arquivo.
- O que mudou no pacote: Nada.

### D-011 · 2026-12-16 · Construção (fluxos)
- Onde: `fluxos/terapia/especificacao.md`, etapa 7, "O 'E' do começo"
- O que falta ou discorda: a regra tira o "E" (e a vírgula) do argumento que não vem logo depois de outro; não há versão escrita sem o "E", e a conferência no envio do núcleo barra um texto montado diferente do carregado.
- Por que importa (o que dá errado se a implementação supuser): hoje o argumento sai sempre com o "E", inclusive solto.
- Opções, se houver: (a) o núcleo aceita, em `enviar_texto_fixo`, um pedido de tirar o "E" inicial e confere o resultado; (b) versões sem o "E" escritas por extenso.
- Resposta (quem, quando): Claude (orquestrador), 16/12: (b). Cada argumento que começa com "E" ganha a versão `<nome>_sem_e` escrita por extenso, aplicando a regra do pacote (tira o "E" e a vírgula, maiúscula).
- O que mudou no pacote: Versões `_sem_e` em `argumentos.md` (lista em `docs/construcao/versoes.md`).

### D-012 · 2026-12-16 · Construção (fluxos)
- Onde: `fluxos/terapia/textos-fixos.md`, `pagamento.link_pix_automatico`; A19
- O que falta ou discorda: a entrega do Pix Automático pelo Hamilton não tem link, só o copia-e-cola e o QR. O fluxo põe o copia-e-cola no `{{link}}` e manda o QR em seguida, como imagem; a A19 fala do copia-e-cola numa bolha separada.
- Por que importa (o que dá errado se a implementação supuser): "Aqui está o link: 000201…" lê mal, e copiar o código do meio da frase é difícil.
- Opções, se houver: (a) como está; (b) versão do texto sem o `{{link}}`, seguida do copia-e-cola sozinho (`enviar_conteudo`) e do QR.
- Resposta (quem, quando): Claude (orquestrador), 16/12: (b). Imagem do QR, copia-e-cola numa bolha só, e o texto sem o link.
- O que mudou no pacote: `pagamento.link_pix_automatico_sem_link`.

### D-013 · 2026-12-16 · Construção (fluxos)
- Onde: `fluxos/terapia/especificacao.md`, etapa 8 (fila); `faixas.vaga_aberta`
- O que falta ou discorda: com a janela fechada, o `vaga_aberta` só sai pelo modelo; o modelo `vaga_aberta` é MARKETING e o que o substitui (`vaga_fila_atualizacao`) está PENDING. Enquanto isso, quem está na fila e tem a janela fechada não recebe nada e continua na fila.
- Por que importa (o que dá errado se a implementação supuser): a vaga pode abrir sem ninguém da fila saber.
- Opções, se houver: (a) como está, até o modelo ser aprovado; (b) a coordenadora é avisada quando a fila abre.
- Resposta (quem, quando): Claude (orquestrador), 16/12: (b). Quando a vaga abre para quem está na fila com a janela fechada, a coordenadora é avisada (pendência local e notificação do painel), até o `vaga_fila_atualizacao` ser aprovado.
- O que mudou no pacote: Nada.

### D-014 · 2026-12-16 · Construção (núcleo)
- Onde: `nucleo/especificacao.md`, Passagem para a coordenadora ("A conversa volta para a Sofia quando a coordenadora a devolve no painel ou fecha o chamado no Hamilton"); `implementacao/estado-e-eventos.md` (chamados: "os dois devolvem a conversa à Sofia"); `docs/hamilton.md`, lacuna 4
- O que falta ou discorda: a especificação pede que fechar o chamado no Hamilton devolva a conversa, mas o Hamilton não tem leitura de pendência (nenhum `GET`) nem tela para a equipe fechar um chamado. A Sofia não tem como saber que a pendência foi fechada lá.
- Por que importa (o que dá errado se a implementação supuser): hoje a conversa só volta pelo painel da Sofia (devolver, ou resolver o chamado na lista de pendências, que também devolve). Quem fechar o chamado direto no Hamilton (se um dia houver tela) deixa a conversa parada na coordenadora.
- Opções, se houver: (a) a conversa volta só pelo painel da Sofia, e a equipe resolve os chamados lá (como está); (b) o Hamilton ganha `GET /api/v1/sofia2/pendencias/?fechadas_desde=<ISO>` e a Sofia confere de tempos em tempos e devolve as conversas dos chamados fechados.
- Resposta (quem, quando): Claude (orquestrador), 16/12: (a). A coordenadora usa o painel da Sofia nova (decisão 21); o Hamilton não tem tela para fechar chamado.
- O que mudou no pacote: Nada.
