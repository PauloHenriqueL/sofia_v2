# Relógios: todos os prazos e horários

Tudo no fuso de São Paulo (America/Sao_Paulo). "Janela" é a de 24 horas do WhatsApp, aberta pela última mensagem da pessoa: dentro dela, a Sofia escreve direto; fora dela, só por modelo da Meta (`modelos-meta.md`). Mensagem que a Sofia inicia por modelo só sai das 9h às 21h (painel); fora disso, espera as 9h. As exceções são a crise e o chamado de paciente em risco contado pela equipe, que saem a qualquer hora. Se esta tabela e uma especificação discordarem, vale a especificação.

## Núcleo

| Relógio | Regra | Fonte |
|---|---|---|
| Junção de mensagens | Mensagens seguidas em cerca de 5 segundos viram uma (fica como hoje) | núcleo, Fica |
| Lembrete de cada etapa | Um só, 23 horas depois da última mensagem da pessoa; se esse horário cair entre 22h e 6h, às 18h. Dentro da janela, sem modelo. Não sai (nem as retomadas da decisão) com a conversa na coordenadora, com retomada combinada marcada, depois de "não vou seguir" ou sem pergunta pendente | núcleo, Lembrete a quem parou de responder (Quando o lembrete não sai) |
| Com a conversa na coordenadora | Não saem os lembretes nem as retomadas da venda; a conversa volta quando a coordenadora a devolve no painel ou fecha o chamado | núcleo, Passagem para a coordenadora |
| Retomada combinada | Amanhã: o dia seguinte. Semana que vem: o mesmo dia da semana, sete dias depois. Mês que vem: dia 10 do mês seguinte. Dia escrito pela pessoa: esse dia. Fim de semana só quando é o dia que a pessoa escreveu; quando a Sofia escolhe, passa para a segunda-feira. No mesmo horário em que a pessoa respondeu; fora das 9h às 21h, às 18h | núcleo, Retomada combinada |
| Crise | O chamado da coordenadora sai na hora, a qualquer hora | núcleo, Crise |
| Comprovante em conferência | O código confere de novo 15 minutos depois; se não caiu, abre a pendência `pagamento_nao_aparece`, com prazo antes da primeira sessão (para quem já é paciente, antes do V + 7) | núcleo, Anexo e comprovante |
| Pedido sobre os próprios dados | Resposta da equipe em até 15 dias | núcleo, Encarregado de dados |
| Checagem da OpenAI | De 30 em 30 minutos (fica como hoje) | núcleo, Fica |

## Venda da terapia

| Relógio | Regra | Fonte |
|---|---|---|
| Retomadas da decisão | Primeira: 40 minutos depois da última mensagem da pessoa, a qualquer hora. Segunda: 23 horas depois; entre 22h e 6h, às 18h. Se ela responder, a pendente cai; se voltar a ficar em silêncio na mesma etapa, as que faltam contam da nova mensagem | terapia, Etapa 6 |
| Lembrete das objeções | Um só, no horário da segunda retomada | terapia, Etapa 7 |
| Lembrete do caminho do valor | Um só, no horário da segunda retomada | terapia, Etapa 8 |
| Verificação da faixa | Resposta 5 minutos depois de [R$ 200 por mês] ou [R$ 150 por mês]; uma por vez: pedir a mesma faixa não recomeça, e pedir outra, ou a clínica, cancela | terapia, Etapa 8 |
| Reserva da faixa | Até as 21h do dia seguinte ao "Tem vaga, sim!" ou ao aviso de vaga aberta; escolhido o horário, até o mesmo prazo dele, e sai junto quando ele vence sem pagamento; o link da faixa vence junto; cada reserva aberta desconta dos casos livres até vencer | terapia, Etapas 8 e 9 |
| Aviso de vaga aberta | Só entre 9h e 21h; quem responde até as 21h do dia seguinte tem a vaga | terapia, Etapa 8 |
| Horário reservado até o pagamento | Até o fim do dia seguinte à escolha; escolher de novo o mesmo horário não renova. Vencido: o horário é solto, `equipe.horario_liberado` ao terapeuta e pendência no painel; à pessoa, nada | terapia, Etapa 9 |
| Espera do pagamento | 15 minutos depois da última mensagem, com o horário reservado e sem pagar: a forma, o CPF ou o link, uma vez por reserva | terapia, Etapa 9 |
| Conferência do pagamento | Com o link enviado: de minuto em minuto na primeira hora, a cada 15 minutos até dois dias, de hora em hora até uma semana | terapia, Etapa 9 |
| Lembrete do pagamento | Um só, 23 horas depois da última mensagem (entre 22h e 6h, às 18h), no máximo às 18h do dia em que a reserva vence | terapia, Etapa 9 |
| Valor que a pessoa viu | Vale para ela por 60 dias depois do primeiro preço mostrado | terapia, O que o código garante |
| Quem só pode começar mais tarde, antes de pagar | Com a data a mais de duas semanas, a escolha não cobra: a Sofia combina o dia de chamá-la, perto da data. O desvio acontece uma vez só por venda; a escolha seguinte vai direto ao pagamento ou à conferência da vaga | terapia, Etapa 9 |
| Parou nos dados ou no horário | Lembrete dentro das 24 horas (regra das 23 horas). De quem já pagou, sem resposta até 24 horas depois do lembrete, pendência da coordenadora. Com a janela fechada, as 24 horas contam do `pagamento_recebido_horario` | terapia, Etapa 11 |
| Pagou e só pode começar mais tarde (data a mais de duas semanas), antes da marcação | O modelo marca a chamada uma semana antes da data (`programar_retomada`), ou no dia que a pessoa pedir; a lista de horários não mostra data antes da data de começo | terapia, Etapa 11 |
| Aviso de paciente novo (`equipe.pode_chamar` ou `equipe.paciente_novo`) | O terapeuta tem 24 horas para tocar no aviso; sem toque, `equipe.paciente_novo_sem_resposta` para a coordenadora e o supervisor. {{Ontem}}: "Ontem" quando o modelo sai 24 horas depois do aviso; se a janela das 9h às 21h o empurrou para a manhã seguinte, o dia do aviso ("Na segunda-feira") | terapia, Etapa 11; textos |
| [Não posso atender] ou troca antes da primeira sessão | Libera o horário reservado na hora; caem a confirmação e as pendências dele | terapia, Etapa 11 |

## Depois da venda

| Relógio | Regra | Fonte |
|---|---|---|
| Confirmação da primeira sessão | 2 horas depois do horário marcado, para o terapeuta (24 horas para responder); depois, o supervisor (três dias); depois, a coordenadora. Remarcada: recomeça 2 horas depois do novo horário, pelo terapeuta. Não sai se o Hamilton já registra que a sessão aconteceu | acompanhamento, Depois da primeira sessão |
| Contato depois da primeira sessão | Depois de "Aconteceu", ou do registro da sessão no Hamilton, uma vez só, por modelo; não sai quando a terapia é para outro adulto | acompanhamento |
| Confirmação: "ainda não sei" | Não conta como resposta; a pendência segue os prazos dela | acompanhamento |
| Contato dos 60 dias | 60 dias depois da descoberta. Para quem, nesse dia, ainda espera para começar por um motivo que a Sofia conhece: 60 dias depois da primeira sessão, se começar na Allos, ou 60 dias depois de sair da fila sem começar. Sem resposta em 3 dias, um lembrete, uma vez | acompanhamento, Aos 60 dias |
| Vencimento (V) | O dia do primeiro pagamento, todo mês | terapia, Mensalidades |
| Vencimento de quem pagou e começa mais tarde (data a mais de duas semanas) | Ao registrar a data, a próxima cobrança passa para um mês depois dela; quando a primeira sessão é marcada, para um mês depois da sessão. A cobrança que o Asaas já gerou (por padrão, 40 dias antes do vencimento) muda junto | terapia, Mensalidades |
| Pix do mês | No dia V, de manhã | terapia, Mensalidades |
| Cartão recusado | O Asaas tenta 3 vezes no dia do vencimento e mais 2 nos dias seguintes | núcleo, Asaas |
| Mensalidade em aberto | V + 7 dias sem pagamento: aviso aos três (terapeuta, supervisor e coordenadora) ao mesmo tempo; fecha quando o pagamento cai | terapia, Mensalidades |
| Devolução | A coordenadora faz o estorno assim que a pessoa pede; o prazo da ligação fica no painel | terapia, Pagamento; Painel |

## Equipe e rotina

| Relógio | Regra | Fonte |
|---|---|---|
| Espera das filas | Conferida toda semana por alguém da equipe, até a análise semanal existir | terapia, Rotina da equipe |
| Avaliações do Google | Conferidas uma vez por mês | terapia, Rotina da equipe; Fatos, fato 33 |
| Relatório dos parceiros | Todo mês (a ficha do parceiro pode pedir outra frequência) | parceiros, relatório |
| Análise semanal | Toda semana; alerta só com 8 pacientes ou mais com o dado; argumento só com 20 usos ou mais (limiares a aprovar quando ela entrar) | terapia, Análise semanal |

## Prazos de guarda

| O quê | Prazo | Fonte |
|---|---|---|
| Conversa completa | 6 meses depois da última mensagem; depois, só números, sem nome | `nucleo/lgpd.md` |
| Notas e formulação da descoberta | Até o fim do contato dos 60 dias; depois, uma linha sem nome | `nucleo/lgpd.md` |
| Fila | Até a pessoa começar, recusar a vaga ou pedir para sair | `nucleo/lgpd.md` |
| Cadastro e pagamento | 5 anos depois do fim do atendimento | `nucleo/lgpd.md` |
| Áudios | Apagados assim que transcritos; o que não deu para transcrever, quando a coordenadora fecha o chamado | `nucleo/lgpd.md` |
| Eventos do funil | Sem prazo (não têm nome) | `nucleo/lgpd.md` |
| Registros técnicos | 30 dias, sem o texto das mensagens | `nucleo/lgpd.md` |
