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
