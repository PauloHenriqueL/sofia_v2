# Sofia nova · LEIA-ME

Este pacote é a especificação completa da Sofia nova, a assistente de WhatsApp da Allos: o que ela diz, o que ela faz e o que muda no sistema de hoje para ela funcionar. Foi montado na refação de dezembro de 2026, com as decisões do Alan, e é a fonte única para quem implementa e para a equipe. Os textos aprovados estão aqui palavra por palavra.

## O que tem aqui

```
LEIA-ME.md                  este arquivo
CLAUDE.md                   instruções para o Claude Code, a IA que implementa
o-que-falta.md              textos a escrever, o que revisar na implementação, o que a equipe levanta,
                            o que é fora do sistema

nucleo/                     o que todo fluxo usa
  especificacao.md          como uma mensagem anda e os mecanismos (estado, textos fixos,
                            lembretes, pendências, coordenadora, crise, Asaas, Meta, painel)
  fatos-da-allos.md         o que a Sofia pode afirmar sobre a Allos (o modelo lê sempre)
  lgpd.md                   o que a Sofia faz com os dados, a página de detalhes e as listas
  textos-fixos.md           retomada combinada, crise, coordenadora, textos gerais
  prompts/voz.md            voz da Sofia, em toda chamada ao modelo (a revisar na
                            implementação)
  prompts/identificacao.md  começo da conversa

fluxos/terapia/             venda, paciente, equipe, acompanhamento, mensalidades
  ficha.md                  o que o núcleo precisa saber do fluxo
  especificacao.md          a venda etapa por etapa e o que muda em cada sistema
  acompanhamento.md         medida e contatos: descoberta, depois da primeira sessão, 60 dias
  textos-fixos.md           tudo o que a Sofia manda pronto, na ordem da conversa
  argumentos.md             banco de argumentos das objeções
  hamilton-tags.md          explicações das tags no Hamilton
  prompts/                  descoberta, objeções e acompanhamento (prontos, com mudanças pontuais
                            a revisar na implementação); aviso, voz da terapia,
                            faixas, pagamento, dados e horário, abordagens, paciente e
                            equipe (escritos, a revisar na implementação)

fluxos/neuro/               avaliação neuropsicológica
  ficha.md, especificacao.md, textos-fixos.md, prompts/neuro.md (a equipe escreve)

fluxos/parceiros/           prefeituras e empresas que pagam o atendimento de quem tem vínculo
  ficha.md, especificacao.md
  relatorio.md              o relatório que todo parceiro recebe (estrutura mínima, a revisar)
  fichas/                   uma ficha por parceiro (modelo, Profectum e as duas prefeituras)
  textos-fixos.md, argumentos.md (o que vale do banco da terapia e o grupo de parcerias),
  prompts/ (voz, reconhecimento e vínculo, bloco das objeções), pagina-de-detalhes.md (a escrever)

implementacao/              o pacote de implementação
  para-a-equipe.md          como mandar e acompanhar o Claude Code
  guia.md                   as fases, em ordem, e as regras que uma implementação costuma errar
  contratos.md              ferramentas do modelo e motivos da chamada da coordenadora
  estado-e-eventos.md       estado da conversa, eventos do funil e pendências
  relogios.md               todos os prazos e horários
  modelos-meta.md           todos os modelos de mensagem da Meta
  testes.md                 testes de cada fase, laboratório e cenários de aceitação
  revisao-do-alan.md        o que o Alan revisa antes de cada fase
  conferir.md               o que a equipe levanta antes de cada fase
  progresso.md, duvidas.md  o que o Claude Code atualiza
  troca.md                  o que precisa estar pronto antes de ir ao ar, e a transição
  claude-code/              o hook e as regras que impedem o Claude Code de editar o pacote

registro/                   o caminho até aqui
  decisoes.md               o que foi decidido, quando e por quê; o que foi recusado
  juridico.md               pontos jurídicos e éticos
  conferencia.md            onde entrou cada texto aprovado, e as checagens da montagem
  arquivos-de-trabalho/     os arquivos da refação como estavam no fim da revisão
```

## Por onde começar

- **IA que implementa:** `CLAUDE.md` e `implementacao/guia.md`, que dizem a ordem das fases e o que ler em cada uma. Prompts, textos fixos, argumentos e Fatos são dados que o código carrega: o código não reescreve nenhum deles.
- **Equipe:** `implementacao/para-a-equipe.md`, para mandar e acompanhar o Claude Code; `fluxos/terapia/ficha.md` para ter o mapa; nas especificações, as partes de Hamilton, painel e rotina da equipe; `implementacao/conferir.md`, com o que a equipe levanta.
- **Quem revisa textos:** `fluxos/terapia/textos-fixos.md`, na ordem em que a pessoa recebe; `argumentos.md`; os prompts.

## Núcleo e fluxos

A Sofia tem duas camadas. O **núcleo** é igual para todos: recebe a mensagem, reconhece quem escreve, descobre o que a pessoa procura, guarda o estado da conversa e oferece os mecanismos. Cada **fluxo** é um caminho com regras próprias: hoje, os serviços terapia e avaliação neuropsicológica, e o atendimento por parceiros (prefeituras e empresas), que tem pipeline próprio e usa as etapas da terapia a partir da descoberta. Mecanismo fica no núcleo, com nome neutro; regra de negócio fica no fluxo. As partes de um serviço (na terapia: venda, paciente em atendimento, equipe, acompanhamento e mensalidades) ficam dentro dele.

**Para acoplar um fluxo novo** (por exemplo, a venda da pós ou de supervisão):

1. Criar `fluxos/<nome>/` e escrever a ficha (`ficha.md`), no formato descrito no núcleo: para quê, entra, etapas, prompts e textos, ferramentas, estado, painel, contatos ativos, eventos, pendências, sai.
2. Escrever a especificação, o prompt e os textos fixos dele.
3. Configurar no painel o que a ficha pede e aprovar na Meta os modelos dele, se tiver.
4. Acrescentar as personas dele no laboratório.

O roteador da identificação e o painel acham o fluxo pela ficha, sem mexer nos outros. A neuro é o exemplo de fluxo curto, com um prompt, um texto fixo e uma saída para a coordenadora. O de parceiros é o exemplo de fluxo que usa etapas de outro sem mudá-lo: a ficha dele diz quais, e todas as diferenças ficam nele. Um fluxo novo não muda os que já existem, a não ser com aprovação explícita. E um parceiro novo nem é fluxo novo: é só uma ficha em `fluxos/parceiros/fichas/`.

## Convenções

- **Marcas** nas especificações: Novo (não existe hoje), Muda (existe e muda), Sai (deixa de existir), Fica (continua como no código de hoje), Conferir (a equipe levanta antes de implementar).
- **Textos fixos** têm nome estável (`grupo.nome`, como `pagamento.forma`), que o código usa; as especificações citam o nome. Marcadores entre chaves duplas (`{{nome}}`); botões entre colchetes; negrito do WhatsApp entre asteriscos.
- **Prompts:** a primeira linha (o título, com #) é para quem lê o arquivo; o resto vai para o modelo como está.
- **A escrever:** texto ou prompt que ainda falta. O lugar dele já existe, com o que ele precisa ter. **A revisar na implementação:** texto, prompt ou decisão que Claude escreveu sem a revisão do Alan; nada disso está aprovado, e cada item é revisto com ele na implementação, pela lista do `o-que-falta.md`, que traz o contexto de cada um.
- **A fonte dos textos é este pacote.** Texto aprovado numa conversa, numa reunião ou num áudio só vale depois de entrar aqui, e entra na hora. Antes de escrever um texto marcado "a escrever", procura-se uma versão anterior dele nas conversas: foi assim que a escolha, a apresentação e a frase do Google, escritas pelo Alan, quase se perderam. E o texto de alguém fica nas palavras dele: qualquer mudança, até de digitação, é dita a quem escreveu. Quando um rascunho é substituído por um desenho novo, confere-se, item por item, se o que foi pedido ou aprovado nele passou para o novo.
- **Referências** pelo nome da parte ("especificação da terapia, etapa 9"), não por número de seção. Os fatos são citados pelo número da lista de `fatos-da-allos.md`.
- Nomes de ferramentas, campos e modelos de mensagem são provisórios: se mudarem, mudam em todo o pacote.

## Regras que valem em tudo

- **Nada é herdado sem estar escrito.** O roteiro, a base de conhecimento, as notas de sistema e os resultados de ferramenta da Sofia de hoje não são fonte de nada.
- **Cada texto e cada regra num lugar só.** Texto muda no arquivo de textos; regra muda na especificação; fato muda nos Fatos, e depois em cada texto que depende dele (a lista está no fim dos Fatos).
- **Especificação, prompts e textos descrevem a Sofia como ela vai ser.** O histórico, os porquês longos e as versões recusadas ficam no registro.
