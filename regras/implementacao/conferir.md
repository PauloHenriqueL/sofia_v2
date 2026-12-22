# O que a equipe levanta antes de implementar

Cada item é uma informação que o pacote não tem e que a implementação precisa. A equipe responde aqui mesmo, com a data e quem respondeu; o Claude Code usa a resposta e não supõe nada. Na coluna da fase, a primeira em que o item é necessário. A origem de cada item, no pacote, está entre parênteses.

## Fase 0

- [ ] **API do Hamilton:** se existe para tudo o que a Sofia lê e escreve (`guia.md`, Fase 3), ou o que falta construir. (núcleo, Hamilton)
  Resposta:
- [ ] **Cadastro da equipe no Hamilton:** se supervisores, quem supervisiona cada terapeuta e os números de WhatsApp de terapeutas, supervisores e coordenadora estão cadastrados e atualizados. (núcleo, Hamilton; acompanhamento, Hamilton)
  Resposta:
- [ ] **Onde o Hamilton está hospedado.** Se for fora do Brasil e da União Europeia, a decisão da LGPD e a página de detalhes mudam. (`nucleo/lgpd.md`, Q13)
  Resposta:
- [ ] **Modelo de IA em produção no Render,** e se ele recebe imagem (comprovante). Sem imagem, com cobrança aberta, todo arquivo é tratado como possível comprovante. (núcleo, Modelo de IA; Anexo e comprovante)
  Resposta:
- [ ] **Por onde chegam hoje os alertas à coordenadora** (painel, WhatsApp, e-mail). (`o-que-falta.md`, A equipe levanta)
  Resposta:
- [ ] **Conta do Asaas:** a tabela de tarifas; se o Pix Automático está liberado (é para pessoa jurídica); se o checkout com assinatura oferece o Pix Automático; onde está hoje a chave CNPJ (banco ou Asaas); quais avisos do Asaas estão ligados; se a Allos usa a emissão de nota fiscal do Asaas. (núcleo, Asaas)
  Resposta:

## Fase 3

- [ ] **Hamilton, primeira sessão e vínculo:** se a primeira sessão só é registrada depois de acontecer; se a remarcação feita pelo terapeuta atualiza a agenda; se o fim do vínculo é registrado sempre, e logo; se dá para separar "não começou" de "saiu"; se a resposta do terapeuta à confirmação registra a sessão no Hamilton ou fica só na Sofia. (terapia, Hamilton; acompanhamento, Hamilton)
  Resposta:
- [ ] **Cadastro do paciente menor:** se tem o campo do responsável (nome e WhatsApp). Disso depende o cumprimento pelo nome de quem tem o número. (terapia, Hamilton)
  Resposta:
- [ ] **Quem atende criança:** se o Hamilton tem esse dado. Se tiver, criança com menos de 11 deixa de ir para a coordenadora e entra no filtro da escolha de quem atende. (terapia, Hamilton)
  Resposta:
- [ ] **Tags:** se falta alguma importante. (terapia, Hamilton)
  Resposta:
- [ ] **Asaas, assinatura:** como mudar a data da cobrança seguinte que o Asaas já gerou (por padrão, 40 dias antes do vencimento), nas três formas de pagar, inclusive se o Pix Automático aceita depois de autorizado; como cancelar a assinatura sem apagar uma mensalidade em aberto (remover a assinatura apaga também as cobranças vencidas); como trocar a forma de pagar de uma assinatura, para o link que a Sofia manda; como registrar um pagamento feito por fora. (terapia, Mensalidades, Paciente em atendimento e Pagamento; núcleo, Anexo e comprovante)
  Resposta:
- [ ] **Asaas, avisos:** o nome do aviso (webhook) de cobrança estornada. (núcleo, Asaas)
  Resposta:
- [ ] **Asaas, Pix do mês:** como o código do Pix mês a mês chega ao paciente. O ponto de partida é a Sofia mandar no dia do vencimento, de manhã; quem cuida do Asaas pode trocar por um jeito melhor, com as mesmas regras (uma mensagem por mês, nenhum aviso de atraso, nada com cara de cobrança de banco). (terapia, Mensalidades)
  Resposta:
- [ ] **Asaas, volta ao WhatsApp:** se o checkout pode voltar ao WhatsApp com texto pronto, o que reabre a janela e dispensa o `pagamento_recebido_horario` na maior parte dos casos. (terapia, Modelos da Meta)
  Resposta:
- [ ] **Meta:** a categoria de cada modelo (utilidade ou marketing), inclusive `inicio_contato_allos`; o tamanho máximo de cada variável; se o botão de `pix_do_mes` fica como botão de link. (`modelos-meta.md`)
  Resposta:

## Fase 4

- [ ] **Lista final dos dados que a Sofia pede depois do pagamento:** os campos que o cadastro do Hamilton pede hoje, cortados ao que ele precisa e ainda não tem. (`nucleo/lgpd.md`, lista da equipe, item 5)
  Resposta:
- [ ] **Nota fiscal:** se sai fácil para quem pedir; com o contador, se a nota da Allos entra como despesa de saúde, inclusive com estagiário atendendo, e se a Allos já entrega a DMED. Se passar, o argumento `imposto_de_renda` entra no banco. (`argumentos.md`; `o-que-falta.md`)
  Resposta:
- [ ] **Lista de encaminhamento externo** (planilha "Clínicas-escola por capital (Sofia)"): cada lugar conferido por telefone, inclusive se o APOIAR segue aberto, para quem, e se recebe gente indicada pela Allos; a fila e o número de sessões da ABPBE; em cada clínica-escola regional, se é gratuita e como anda a inscrição; a autorização de cada pessoa de confiança, com as colunas "Data da autorização" e "Como autorizou"; e uma coluna com o nome curto de cada lugar e pessoa, até 24 caracteres, para a lista da pergunta das indicações nos 60 dias. (`o-que-falta.md`, Fora do sistema; acompanhamento, Aos 60 dias)
  Resposta:
- [ ] **Links:** o do Google para deixar avaliação, o da página do Google com as notas, a tabela de honorários, a consulta do CRP; a playlist, quando existir. (terapia, Painel)
  Resposta:
- [ ] **Critério da Clínica Allos:** quem decide o critério de "mais bem avaliados" e de quanto em quanto tempo a lista é revista. (terapia, Rotina da equipe)
  Resposta:

## Fase 6

- [ ] **Neuro:** o prompt e o texto do valor, escritos pela equipe com os princípios do prompt de voz. (`fluxos/neuro/`)
  Resposta:
- [ ] **Parceiros:** a revisão do desenho, as fichas dos parceiros ativos (as prefeituras conveniadas e a Profectum), o relatório, o desligamento do benefício, os dados de quem vem por parceiro, os pacientes atuais que vêm por parceiro, o link de WhatsApp por parceiro e se a Rede Cidadã de fato não existe mais. (`o-que-falta.md`, A equipe levanta)
  Resposta:

## Fase 9 e fora do sistema

- [ ] **Aprovação dos modelos na Meta** (`modelos-meta.md`).
- [ ] **Advogado:** o que o resultado da LGPD pede (`nucleo/lgpd.md`, seção 3), a página de detalhes da terapia e a de parceiros, e a regra dos grupos pequenos do relatório dos parceiros.
- [ ] **CRP-MG:** a garantia de devolução, o pedido de avaliação, os vídeos (inclusive a identificação de quem atende nos vídeos), os dados de saúde pelo WhatsApp e, se fizer sentido, o enquadramento como serviço-escola.
- [ ] **Casa Emanuel:** a autorização para o nome ir ao ar.
- [ ] **Página de detalhes** publicada no site, com CNPJ, endereço, e-mail do encarregado e data.
- [ ] **Telefone ou e-mail da Allos** no perfil do WhatsApp.
