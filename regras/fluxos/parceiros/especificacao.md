# Sofia · fluxo de parceiros · especificação

Do doc de 15/12 (Victor, validado com a Thainá), aba Como funciona e "O que muda" das abas Parceiro paga tudo e Desconto em folha, adaptado ao fluxo de hoje e aprovado pela equipe (Victor, 18/12; decisão 38 em `docs/decisoes-da-equipe.md`). Substituiu, em 21/12, o desenho anterior desta especificação. Os itens A1, A2… e D1, D2… citados aqui e nos outros arquivos deste fluxo são os de `docs/parcerias/plano-de-adaptacao.md` (seções 2, 3 e 4), onde está o motivo de cada adaptação. Onde uma regra vem do repositório e não do doc, ela diz.

Parceiros é um fluxo próprio, e não um modo da terapia, mas a venda é a mesma: quem vem por parceiro faz o plano da clínica-escola, nas mesmas etapas da venda da terapia, com as mesmas pontes e falas, e só o que a parceria obriga muda (o mapa etapa por etapa está em `docs/parcerias/plano-de-adaptacao.md`, seção 5.2). O que muda entre o parceiro que paga tudo e o desconto em folha está na seção 2; o que muda de um parceiro para outro está na ficha dele (`fichas/`). Os prompts estão em `prompts/`, e o que vale do banco de argumentos, em `argumentos.md`.

---

## 1. Fluxo

| Etapa | Terapia | Parceiros |
|---|---|---|
| Intro | Identificação, aviso de IA e escolha | Igual, com o reconhecimento do parceiro, o vínculo (se a ficha pede) e o aviso de sigilo antes da escolha |
| Descoberta | [Pode perguntar] [Só pelo horário] [Não entendi] | Igual, com o mesmo prompt. As notas são o "antes" dos 60 dias |
| Pitch | Apresentação, preço e as duas clínicas | A mesma apresentação da Allos, sem a frase da Clínica Allos. No lugar das duas clínicas, só o benefício que o parceiro combinou: sem Clínica Allos, faixas, opções fora nem comparação com outros valores |
| Fechamento | Decisão, objeções, faixas, indicação fora, pagamento, dados e horário | Decisão, objeções (o prompt e o banco da terapia, só com o que vale para parceiros), dados e horário. Sem caminho do valor, faixas, indicação fora nem etapa de pagamento. Quem pede outra opção pode seguir pela venda normal, sem o benefício |
| Quem atende | Na clínica-escola, toda a equipe; quem atende na Clínica Allos por último | Igual à clínica-escola, sem que a pessoa ou o parceiro saibam disso: a Sofia nunca fala em clínica-escola, Clínica Allos ou grupos de terapeutas, e o parceiro conhece só o modelo dele, sem comparação com outros |
| Depois | Primeira sessão e 60 dias | Iguais, sem pedido de avaliação no Google nem de indicação: no lugar deles, um convite para encaminhar o benefício a colegas, depois da primeira sessão e aos 60 dias. A mensagem da primeira sessão não fala de pagamento e vem com a nota de recomendação |
| Sem direito | não se aplica | Quem não trabalha no parceiro, ou quer o benefício para um familiar ou outra pessoa, ouve que infelizmente não dá, e a Sofia pergunta se quer ser atendida fora da parceria. Se quiser, segue pelo serviço que procura (terapia ou avaliação neuropsicológica), do jeito de sempre. Quem tem direito e procura a avaliação neuropsicológica segue pelo fluxo da neuro, porque o benefício é só de terapia |

### 1.1 A ordem, com os nomes de hoje

1. **Identificação** (núcleo): reconhece o parceiro pelo link de captação (código) ou pelo que a pessoa diz (`o_que_procura = parceiro`) e leva ao fluxo. Como na terapia, a identificação pergunta o nome e a idade também a quem vem por parceiro (`identificacao.nome_e_idade`; decidido em 21/12, achado 2 da seção 5.7 do plano): a pergunta é a mesma da terapia e adianta a idade, que a regra do menor de 18 (A18) usa. Quem quer o benefício para outra pessoa é tratado no vínculo (`parceiros.sem_vinculo`).
2. **Reconhecimento e vínculo** (`prompts/reconhecimento-e-vinculo.md`): `parceiros.vinculo` quando a ficha pede; sem direito, `parceiros.sem_vinculo`, e [Quero, sim] volta à identificação para o que falta (A7).
3. **Aviso:** `aviso.ia` (da terapia, com o link da página de parceiros, A4), `parceiros.sigilo` (no desconto em folha, `parceiros.sigilo_desconto_em_folha`, achado 5 da seção 5.7 do plano), `parceiros.aviso_escolha` (A3).
4. **Descoberta:** a da terapia, como está, com `descoberta.ponte`.
5. **Apresentação e benefício:** `parceiros.apresentacao`, sem `apresentacao.ver_opcoes` (A14), e `parceiros.beneficio_<modelo>`, com a garantia em negrito, como a da `decisao.escolha` (A19). Sem as retomadas da decisão: o `decisao.retomada_1` fala das duas clínicas, e o `decisao.retomada_2` e o `objecoes.lembrete` têm os botões delas. Para parceiros, o código não manda retomada da decisão, e não há versão de parceiros desses textos (achado 7 da seção 5.7 do plano).
6. **Objeções:** prompt das objeções da terapia + `prompts/objecoes-bloco-de-parceiros.md`, com o banco filtrado (`argumentos.md`).
7. **Dados:** `parceiros.dados_abertura` + `dados.abertura_so_nome` (a idade já veio da identificação; `dados.abertura_nome_e_idade` só se ela faltar), sem o `dados.resumo` (A1): sem CPF, ele repetiria o que a pessoa acabou de digitar (Victor, 18/12). Com o nome e a idade, segue direto para o horário.
8. **Horário:** os textos de horário da terapia; `parceiros.paciente_novo` ao terapeuta (A2).
9. **Depois da primeira sessão:** `parceiros.pos_sessao`, `parceiros.nps`, `pos_sessao.continuar`, `parceiros.convite` + `parceiros.convite_colegas_<modelo>`.
10. **60 dias:** os da terapia, com o `parceiros.convite` nos dois fechamentos de quem melhorou e as versões "sem frase" nos outros.
11. **Rotina do mês:** dia 17, `parceiros.lembrete_registro`; dia 22, relatório e pendência (`relatorio.md`).

## 2. O que muda em cada modelo

### Parceiro paga tudo

O parceiro paga a terapia inteira. A Sofia nunca fala de valor, nem do que o parceiro paga à Allos, e a pessoa não passa por etapa de pagamento. Hoje: Prefeitura de Materlândia e Prefeitura de Bela Vista de Minas.

- **Pitch:** o benefício sem valor.
- **Pergunta sobre valor:** "você não paga nada".
- **Devolução do primeiro mês:** não se aplica.
- **Convite a colegas:** "sem pagar nada".

### Desconto em folha

A pessoa paga a parte dela descontada no salário, e o parceiro paga o resto à Allos. A Sofia fala só da parte da pessoa, nunca do que o parceiro paga. A autorização e o desconto são com o parceiro: não há link, Pix, boleto nem cartão. Hoje: Profectum.

- **Pitch:** o benefício com o valor da pessoa e a devolução do primeiro mês.
- **Pergunta sobre valor:** o valor da pessoa, pela ficha.
- **Autorização do desconto:** com o parceiro, no modelo dele. A Sofia só diz isso.
- **Convite a colegas:** o valor da pessoa e a devolução do primeiro mês.
- **Medo de o parceiro saber:** a versão do argumento que diz que quem faz o desconto sabe que a pessoa usa o benefício, e nada além disso.

Em aberto, só neste modelo: D1 (como o RH sabe de quem descontar), D2 (a devolução por Pix decidida em 18/12; falta combinar a cobrança com a Profectum), D3 (quem para), D4 (quem conta como em atendimento), D7 (`sem_fidelidade`).

## 3. Onde fica cada regra

| Camada | O que guarda | Exemplos |
|---|---|---|
| Ficha do parceiro | Campos que o código lê e que a Sofia recebe na conversa | Quem tem direito, se confirma o vínculo, modelo de pagamento, cobrança, relatório |
| Textos fixos | As frases exatas, com {{marcadores}} que vêm da ficha | Vínculo, aviso de sigilo, benefício, convite a colegas |
| Banco de argumentos | As respostas curadas às objeções: o mesmo banco da terapia, filtrado, com um grupo novo de parcerias | Medo de o parceiro saber, sair do parceiro, quem atende, online |
| Prompts | Como a Sofia fala e responde quando a pessoa escreve | O tom com quem vem por parceiro, o reconhecimento e o vínculo, o que muda nas objeções |
| Código | O que tem de acontecer sempre | Perguntar ou não o vínculo, nunca escrever valor, relatório, nota fiscal, lembretes |

## 4. Regras do repositório que o doc não cobre e continuam valendo

Da especificação anterior, sem mudança de sentido:

- **O vínculo faz o papel do pagamento** (A11): na marcação (que na terapia só acontece com pagamento confirmado ou em conferência), no lembrete de quem parou nos dados ou no horário e na pendência da coordenadora que vem depois desse lembrete, com a frase neutra do chamado (A17).
- **Parceiro desconhecido:** a Sofia diz que vai confirmar com a coordenadora e a chama (`outro`), com um resumo. Não promete o benefício.
- **Modo paciente, paga tudo:** quem não pagou nada e pede a devolução ouve, com tranquilidade, que não houve cobrança para ela, e o pedido segue como troca de terapeuta ou pedido para parar (parar vai para a coordenadora). Segunda via e troca da forma de pagamento não existem. No desconto em folha, depende de D2 e D3.
- **Cadastro no Hamilton:** a captação do parceiro (com `is_parceria`) e a declaração de vínculo, sem CPF nem pagador (A10). O Hamilton já não cobra pagamento de captação `is_parceria` no painel do terapeuta.
- **Presencial:** na sede, com poucas vagas, para quem mora em Belo Horizonte; sem lugar fora.
- **Quem volta a escrever depois de um fechamento** volta para este fluxo, no vínculo (que pode ter mudado), e segue sem nova descoberta.

## 5. Etapas no painel (A8, A9)

A coordenadora pode pôr a Sofia em qualquer uma (decisão 35), e a equipe pode ligar textos novos a elas (decisão 36).

| Etapa | Impedida quando |
|---|---|
| Reconhecimento e vínculo | a conversa já tem horário |
| Aviso | já tem horário |
| Descoberta | já tem horário |
| Apresentação e benefício | já tem horário |
| Objeções | já tem horário |
| Dados | vínculo não confirmado; já tem horário |
| Horário | sem dados; já tem horário |

## 6. Sistemas

- **Hamilton.** Uma captação por parceiro, marcada `is_parceria`, com o link reconhecido pelo código. Cadastro sem CPF e sem pagador (A10, a conferir). As sessões registradas, com "Conta como sessão", alimentam o relatório e o lembrete do dia 17.
- **Painel da Sofia.** As fichas dos parceiros ativos (até lá, arquivos `fichas/`); a pendência do relatório do dia 22 (A13); as etapas da seção 5 desta especificação.
- **Meta.** `paciente_novo_parceiro`, `pos_primeira_sessao_parceiro` e `lembrete_registro_parceiro` (A12), além dos da terapia que o fluxo usa.
- **Asaas.** Nada: nenhum dos dois modelos passa por ele.

## 7. Na implementação (21/12)

O que o laboratório do plano mostrou (seção 5.7) e como ficou, pela decisão 38:

- **A fala antes da troca de fluxo:** quando a identificação registra o parceiro, a fala do modelo naquele turno sai antes de o fluxo mudar (achado 1).
- **Nome e idade:** a identificação pergunta a quem vem por parceiro também (achado 2; ver 1.1).
- **Reconhecimento:** a identificação recebe a lista de parceiros ativos, e "convênio", "plano" ou "benefício" de uma prefeitura ou empresa vai para parceiros, que confere (achado 3).
- **Parceiro sem vínculo:** uma ferramenta própria registra o parceiro sem gravar a declaração de vínculo, para o `{{parceiro}}` do `parceiros.sem_vinculo` não sair vazio; e a ficha confirma o vínculo "sempre, a não ser que a pessoa já tenha dito que trabalha lá" quando o link não diz isso (achado 4).
- **Sigilo no desconto em folha:** `parceiros.sigilo_desconto_em_folha` (achado 5).
- **Fatos e ferramentas:** a montagem tira, para parceiros, os Fatos e as ferramentas de pagamento e de preço da terapia, como o banco de argumentos já é filtrado (achado 6).
- **Retomadas da decisão:** não saem para parceiros (achado 7; ver 1.1, passo 5).
- **No ar:** até a equipe ligar o interruptor `parceiros_no_ar` no painel, este fluxo só atende os números de teste e o simulador; quem chega de verdade por parceiro continua indo para a coordenadora.

## 8. Laboratório

Servidor de prefeitura pelo link; morador da cidade que não é servidor; quem quer o benefício para a mãe; parceiro que a Sofia não conhece; colaborador da Profectum pelo link e sem o link ("a empresa dá um desconto", A16); quem pergunta se a empresa ou a prefeitura fica sabendo; quem pede a Clínica Allos e segue sem o benefício; quem tem direito e quer a neuro; quem pergunta o valor no meio da conversa, nos dois modelos; quem diz que não consegue pagar a própria parte; jovem aprendiz de 16 anos (A18); quem não pode fazer online e não mora em Belo Horizonte; quem pede devolução nos dois modelos; quem volta a escrever depois do contato dos 60 dias.
