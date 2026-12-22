# Atendimento presencial, com a coordenadora achando o terapeuta

Aprovado pela Thainá em 22/12, com 6 mensagens, e a do pagamento na fila no mesmo dia. A venda online continua pagando antes do horário; o
presencial é a exceção: só se paga depois de aceitar o horário achado (decisão 40). Nomes, datas e horários são exemplos.

## 1. As regras

- O caminho normal é o online. O presencial só aparece se a pessoa pedir.
- A Sofia pergunta "pode ser online?" uma vez só. Se o estudo do online já saiu na conversa, o
  pedido vai direto para `presencial.como_funciona`.
- **A Sofia não sabe quem atende na sede e não procura sozinha.** Quem acha o terapeuta é a
  coordenadora, no painel.
- As mensagens são sempre as mesmas. O modelo não escreve sobre ter ou não ter horário presencial.
- Quem mora em outra cidade recebe as indicações fora da Allos que já existem.

## 2. O caminho

1. Pede presencial → `presencial.primeiro_pedido`.
2. [Prefiro presencial] → `presencial.como_funciona`, que já pergunta os dias.
3. Diz os dias. Se faltar a clínica, ela escolhe; se faltarem o nome e a idade, a Sofia pede agora,
   antes do pagamento (para menor, também o responsável).
4. Com tudo em mãos → `presencial.na_fila`, e abre a pendência da coordenadora.
5. A coordenadora toca em "Enviar" → `presencial.achamos`; ou em "Não achei" →
   `presencial.nao_achamos`.
6. [Serve] → `pagamento.valor_com_horario` e a cobrança de sempre. O horário **não fica reservado**.
7. O pagamento cai (ou o comprovante entra em conferência) → a Sofia marca no Hamilton aquele
   horário, sem perguntar os dias, com `horario.reservado` e o aviso de sempre ao terapeuta, em que a
   hora sai como "15h, presencial, na sede". Quem já tinha pago é marcado no [Serve].

## 3. As mensagens

| Nome | Quando | Mensagem | Botões |
|---|---|---|---|
| `presencial.primeiro_pedido` | pede ou pergunta pelo presencial, e o estudo ainda não saiu; conta como o estudo usado | O nosso atendimento é online, por vídeo. Uma revisão de 47 estudos, com mais de 3.500 pessoas, comparou terapia por vídeo e presencial e quase não encontrou diferença no resultado. Presencial, a gente só tem na sede, em Belo Horizonte, com poucos horários, e costuma ter fila. Pode ser online? | [Pode ser online] [Prefiro presencial] |
| `presencial.como_funciona` | [Prefiro presencial], ou direto, se o estudo já saiu | Entendi. O presencial é só na nossa sede, na Rua Rio Negro, 1048, no Barroca, em Belo Horizonte. São poucos horários, costuma ter fila, e quem vê se tem terapeuta disponível lá é a coordenadora da clínica. Em que dias e horários daria pra ir até a sede? Por exemplo: "terça ou quinta, à noite". | |
| `presencial.na_fila` | disse os dias, e a clínica, o nome e a idade já estão registrados; abre a pendência | Passei os seus horários pra coordenadora da clínica. Se ela achar um terapeuta pra você na sede, eu te chamo aqui. Só não consigo te dizer se vai ter, nem quando. Se quiser começar logo, dá pra ser online, no horário que servir melhor. | [Começar online] [Vou esperar] [Opções fora da Allos] |
| `presencial.pago_na_fila` | o pagamento cai enquanto a coordenadora ainda procura | Recebi o seu pagamento. A coordenadora da clínica ainda está procurando o seu horário na sede, e eu te chamo aqui assim que tiver resposta. Se preferir, dá pra começar online ou receber o seu dinheiro de volta. | [Vou esperar] [Começar online] [Quero a devolução] |
| `presencial.vou_esperar` | [Vou esperar] ou [Continuar na fila]; sem lembrete enquanto espera | Combinado. Se mudar de ideia, é só me escrever, que a gente começa online. | |
| `presencial.achamos` | a coordenadora tocou em "Enviar" | Boa notícia! A coordenadora da clínica achou um horário presencial pra você, na nossa sede (Rua Rio Negro, 1048, no Barroca): {{quarta-feira}}, às {{15h}}, com {{a Ana}}. Serve pra você? Se não der, me diz outros dias, que eu passo pra ela. | [Serve] [Prefiro online] |
| `presencial.nao_achamos` | a coordenadora tocou em "Não achei" | A coordenadora da clínica procurou, e agora não tem terapeuta disponível na sede nos seus horários. Dá pra começar online, no horário que servir melhor, ou continuar na fila do presencial. Se preferir, te mostro opções fora da Allos. | [Começar online] [Continuar na fila] [Opções fora da Allos] |

## 4. No painel

A pendência "Presencial" mostra o nome, a idade, a clínica ou a faixa e os dias que a pessoa disse. A
coordenadora escolhe o terapeuta, o dia e a hora, entre os horários livres no Hamilton, e toca em
**Enviar**; ou toca em **Não achei**.

## 5. Os casos de borda

| Caso | O que acontece |
|---|---|
| Ela responde a "Boa notícia!" com outros dias | Os dias novos entram na pendência, que volta a ficar aberta |
| O horário foi ocupado antes de o pagamento cair | Volta para a pendência da coordenadora, com `horario.preenchido_pago`; ocupado já no [Serve], ou com o comprovante em conferência, com `presencial.na_fila` |
| [Começar online] ou [Prefiro online], em qualquer momento | A pendência fecha, e a venda online segue de onde estava |
| Passaram 24 horas da última mensagem dela | Sai o modelo `inicio_contato_allos`, já aprovado pela Meta; o texto vai quando ela responder |
| Pagou um link antigo enquanto a coordenadora procura | `presencial.pago_na_fila`. [Quero a devolução] fecha o pedido e chama a coordenadora, que faz o estorno no Asaas |
| O terapeuta não pode atender, depois de marcado | A coordenadora é chamada, como no online |
| Muda de clínica ou de faixa depois do pedido | O pedido volta à coordenadora, com a clínica nova |

## 6. O que sai

A Sofia deixa de procurar sozinha, entre os terapeutas marcados como presencial, o horário na sede.
