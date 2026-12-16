# Versões de textos escritas por extenso

Decisão 12: cada versão de um texto existe escrita, com nome próprio; o código nunca gera uma
versão trocando trechos. O pacote descreve algumas versões só em prosa ("X vira Y"). Elas foram
escritas por extenso em `regras/`, logo abaixo do texto base, aplicando **só** a troca que o
próprio pacote escreve, sem mudar mais nada. Esta lista diz o nome de cada uma e de onde veio.

Convenção dos nomes: `<nome base>_<sufixo>`, com o sufixo descrevendo a condição
(`_outra_pessoa`, `_cidade`, `_sem_sede`, `_dois_lugares`...).

| Versão | Base | Troca (palavras do pacote) | Onde |
|---|---|---|---|
| `lembrete.geral_sem_nome` | `lembrete.geral` | Sem o nome, "Oi!" | `regras/nucleo/textos-fixos.md` |
| `comprovante.em_conferencia_paciente` | `comprovante.em_conferencia` | Para quem já é paciente (Pix do mês), sai sem a última frase | `regras/nucleo/textos-fixos.md` |
| `reconhecimento.retomada_sem_nome` | `reconhecimento.retomada` | sem esse nome, "Oi!" | `regras/nucleo/textos-fixos.md` |
| `aviso.escolha_outra_pessoa` | `aviso.escolha` | "um pouco sobre você" vira "um pouco sobre a pessoa que vai fazer terapia", e "quem vai te atender", "quem vai atender" | `regras/fluxos/terapia/textos-fixos.md` |
| `aviso.nao_entendi_outra_pessoa` | `aviso.nao_entendi` | "o que te traz" vira "o que está acontecendo com ela", e "quem vai te atender", "quem vai atender" | `regras/fluxos/terapia/textos-fixos.md` |
| `decisao.escolha_sem_videos` | `decisao.escolha` | versão sem a frase dos vídeos ("Dá pra ver como eles atendem...") | `regras/fluxos/terapia/textos-fixos.md` |
| `objecoes.lembrete_outra_pessoa` | `objecoes.lembrete` | a pergunta vira "Vamos escolher onde {{paciente}} vai começar a terapia?" | `regras/fluxos/terapia/textos-fixos.md` |
| `objecoes.lembrete_sem_frase_outra_pessoa` | `objecoes.lembrete_sem_frase` | a mesma troca, "nesta versão e na sem frase" | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_pessoa_e_instituicao_cidade` | `fora.presencial_pessoa_e_instituicao` | "olhando o seu DDD" vira "pra {{cidade}}" | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_pessoa_e_instituicao_sem_sede` | `fora.presencial_pessoa_e_instituicao` | "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (o exemplo do pacote começa a frase seguinte em maiúscula) | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_pessoa_e_instituicao_cidade_sem_sede` | `fora.presencial_pessoa_e_instituicao` | as duas regras: "olhando o seu DDD" vira "pra {{cidade}}"; e "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (exemplo do pacote: "Entendi, presencial faz diferença pra você. Pra Recife, separei duas opções:") | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_pessoa_cidade` | `fora.presencial_pessoa` | "olhando o seu DDD" vira "pra {{cidade}}" | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_pessoa_sem_sede` | `fora.presencial_pessoa` | "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (o exemplo do pacote começa a frase seguinte em maiúscula) | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_pessoa_cidade_sem_sede` | `fora.presencial_pessoa` | as duas regras: "olhando o seu DDD" vira "pra {{cidade}}"; e "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (exemplo do pacote: "Entendi, presencial faz diferença pra você. Pra Recife, separei duas opções:") | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_instituicao_cidade` | `fora.presencial_instituicao` | "olhando o seu DDD" vira "pra {{cidade}}" | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_instituicao_sem_sede` | `fora.presencial_instituicao` | "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (o exemplo do pacote começa a frase seguinte em maiúscula) | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_instituicao_cidade_sem_sede` | `fora.presencial_instituicao` | as duas regras: "olhando o seu DDD" vira "pra {{cidade}}"; e "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (exemplo do pacote: "Entendi, presencial faz diferença pra você. Pra Recife, separei duas opções:") | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_nenhuma_1_sem_sede` | `fora.presencial_nenhuma_1` | "Na Allos, o presencial é só na sede, em BH" sai quando a sede já apareceu; sem ela, segue sem o "Mas" (este texto não tem "Mas") | `regras/fluxos/terapia/textos-fixos.md` |
| `fora.presencial_nenhuma_2_cidade` | `fora.presencial_nenhuma_2` | "olhando o seu DDD" vira "pra {{cidade}}" | `regras/fluxos/terapia/textos-fixos.md` |
| `faixas.ate_100_bolha_1_dois_lugares` | `faixas.ate_100_bolha_1` | Com dois, a primeira frase vira "Separei dois lugares gratuitos." | `regras/fluxos/terapia/textos-fixos.md` |
| `faixas.sem_vaga_fila_desligada` | `faixas.sem_vaga` | sai sem ", mas ela costuma andar bem rápido" | `regras/fluxos/terapia/textos-fixos.md` |
| `dados.quem_chama_chamar_direto` | `dados.quem_chama` | botão: se passar de 20 caracteres, vira [Chamar direto] (texto igual) | `regras/fluxos/terapia/textos-fixos.md` |
| `equipe.paciente_novo_sem_pagamento` | `equipe.paciente_novo` | a frase fica "{{Paciente}} vai começar terapia com você." (Meta: `paciente_novo_sem_pagamento`) | `regras/fluxos/terapia/textos-fixos.md` |
| `paciente.valor_outra_pessoa` | `paciente.valor` | "A sua mensalidade" vira "A mensalidade de {{paciente}}" | `regras/fluxos/terapia/textos-fixos.md` |
| `custo_de_nao_fazer_outra_pessoa` | `custo_de_nao_fazer` | para outra pessoa, a frase termina em "já tá custando hoje" | `regras/fluxos/terapia/argumentos.md` |
| `custo_de_nao_fazer_sem_descoberta` | `custo_de_nao_fazer` | Sem descoberta, o trecho vira "o que te trouxe até aqui" | `regras/fluxos/terapia/argumentos.md` |
| `custo_de_nao_fazer_sem_descoberta_outra_pessoa` | `custo_de_nao_fazer` | as duas regras acima juntas | `regras/fluxos/terapia/argumentos.md` |
| `online_funciona_sem_videos` | `online_funciona` | o argumento vai sem a última frase (os vídeos) | `regras/fluxos/terapia/argumentos.md` |

Versões descritas em prosa que não foram escritas, por o pacote não dizer o texto exato: estão em
`regras/implementacao/duvidas.md` (D-001 a D-005, respondidas pelo Victor em 16/12). Trocas que são só valor de marcador
(`{{quem chamar}}`, `{{terapeuta}}` = "você", `{{amanhã | hoje}}`, `{{Ontem}}`) ficam com o código,
como os outros marcadores.

## Versões que o pacote já escrevia, agora com nome

O texto já estava escrito no pacote, sem nome. Só foi acrescentado o cabeçalho com o nome (e a
linha **Quando:**) logo antes da citação; a linha de prosa original continua acima dele. O nome
base continua sendo o da primeira citação do bloco.

| Versão | Base | Linha do pacote que a descrevia | Onde |
|---|---|---|---|
| `falha.ia_equipe` | `falha.ia` | "Para quem é da equipe, a segunda versão." | `regras/nucleo/textos-fixos.md` |
| `pagamento.dados_pagador_sem_nome` | `pagamento.dados_pagador` | "Bolha 2, quando não tem o nome:" (a bolha 1 fica com o nome base) | `regras/fluxos/terapia/textos-fixos.md` |
| `dados.abertura_nome_e_idade` | `dados.abertura` | "Para si, quando falta também o nome completo:" | `regras/fluxos/terapia/textos-fixos.md` |
| `dados.abertura_outra_pessoa` | `dados.abertura` | "Para outra pessoa." | `regras/fluxos/terapia/textos-fixos.md` |
| `dados.resumo_outra_pessoa_chama_paciente` | `dados.resumo` | "Para outra pessoa, quando o terapeuta chama o paciente:" | `regras/fluxos/terapia/textos-fixos.md` |
| `dados.resumo_outra_pessoa_fala_com_quem_marcou` | `dados.resumo` | "Para outra pessoa, quando o terapeuta fala primeiro com quem marcou (sempre, para menor de idade):" | `regras/fluxos/terapia/textos-fixos.md` |
| `dados.lembrete_outra_pessoa` | `dados.lembrete` | "Para outra pessoa (a revisar na implementação):" | `regras/fluxos/terapia/textos-fixos.md` |
| `horario.disponibilidade_outra_pessoa` | `horario.disponibilidade` | "Para outra pessoa (a revisar na implementação):" | `regras/fluxos/terapia/textos-fixos.md` |
| `horario.lembrete_disponibilidade_outra_pessoa` | `horario.lembrete_disponibilidade` | "Para outra pessoa (a revisar na implementação):" | `regras/fluxos/terapia/textos-fixos.md` |
| `acompanhamento_sem_60_dias` | `acompanhamento` | "Para quem não vai receber o contato dos 60 dias (foi só pelo horário, ou a terapia é para outra pessoa):" | `regras/fluxos/terapia/argumentos.md` |
| `imposto_de_renda_outra_pessoa` | `imposto_de_renda` | "Quando a terapia é para outra pessoa:" | `regras/fluxos/terapia/argumentos.md` |
| `clinica_allos_opcao_outra_pessoa` | `clinica_allos_opcao` | "Quando a terapia é para outra pessoa:" | `regras/fluxos/terapia/argumentos.md` |
| `vinculo_ja_fez_terapia` | `vinculo` | "Quando é isso que ela traz nas objeções, que já fez terapia e não deu certo (abertura do Alan):" | `regras/fluxos/terapia/argumentos.md` |

Ficaram sem nome, de propósito: as bolhas 1 e 2 de `apresentacao` (são partes da mesma mensagem,
não versões) e `fora.presencial_nenhuma_1`/`_2`, que já têm nome no cabeçalho.

## Textos escritos pelo Claude a pedido do Victor (16/12)

`pagamento.forma_sem_pix_automatico` (D-001), `dados.abertura_outra_pessoa_so_nome` (D-002) e
`coordenadora.chamado_janela_aberta` (D-003) , `pagamento.link_pix_automatico_sem_link` (D-012) e `pagamento.lembrete_link_pix_automatico`. `identificacao.abertura`: copiado palavra por palavra do prompt da identificação, a pedido do
Victor. `pagamento.dados_pagador_sobrenome`: texto do Victor, gabarito de 16/12. As versões de `fora.*` com "olhando o seu DDD"
ficam no arquivo, fora de uso (decisão 31).

Decisão 33, em `regras/nucleo/prompts/sistema.md`: `como_responder` (o formato da resposta final),
`o_que_procura` (a leitura do que a pessoa procura, na identificação), `argumentos_na_resposta`
(como o `usar_argumento` e o `oferecer_escolha` do prompt das objeções vão na resposta) e
`refazer_com_argumento` (a resposta refeita quando a objeção veio sem argumento ou sem a pergunta com os botões). São instruções ao
modelo, não mensagens à pessoa. Em `regras/nucleo/prompts/identificacao.md` mudou só a ordem do
que perguntar: nome e idade passaram a vir antes de para quem (os itens 2 e 3 trocaram de lugar, e
a frase seguinte diz "nesta ordem (nome e idade antes de para quem)").

## Argumentos sem o E do começo (D-011)

Regra do pacote (`regras/fluxos/terapia/especificacao.md`, etapa 7, "O 'E' do começo"): quando o
argumento não sai logo depois de outro, "o sistema tira o 'E', e a vírgula que vier com ele, e põe
a primeira letra em maiúscula". Pela D-011, cada argumento que começa com "E" tem a versão
`_sem_e` escrita por extenso, logo depois do grupo dele em `regras/fluxos/terapia/argumentos.md`.

| Versão | Base | Troca (palavras do pacote) | Onde |
|---|---|---|---|
| `sem_fidelidade_sem_e` | `sem_fidelidade` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `acompanhamento_sem_e` | `acompanhamento` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `acompanhamento_sem_60_dias_sem_e` | `acompanhamento_sem_60_dias` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `imposto_de_renda_sem_e` | `imposto_de_renda` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `imposto_de_renda_outra_pessoa_sem_e` | `imposto_de_renda_outra_pessoa` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `troca_na_hora_sem_e` | `troca_na_hora` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `clinica_allos_opcao_sem_e` | `clinica_allos_opcao` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `clinica_allos_opcao_outra_pessoa_sem_e` | `clinica_allos_opcao_outra_pessoa` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `quem_pode_financia_sem_e` | `quem_pode_financia` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
| `escolha_pelo_que_contou_sem_e` | `escolha_pelo_que_contou` | tira o "E", e a vírgula que vier com ele, e põe a primeira letra em maiúscula | `regras/fluxos/terapia/argumentos.md` |
