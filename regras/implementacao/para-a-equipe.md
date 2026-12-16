# Sofia nova · como mandar e acompanhar o Claude Code

Este arquivo é para a equipe. Ele diz como entregar o pacote ao Claude Code, como pedir cada fase e como conferir o que ele fez. O que o Claude Code lê está em `CLAUDE.md` (na raiz do pacote) e em `implementacao/guia.md`.

## 1. Quem faz o quê

- **Responsável técnico:** roda o Claude Code, aprova o plano de cada fase, revisa o código e os testes e responde as dúvidas técnicas.
- **Quem levanta as informações:** responde os itens de `conferir.md` (Hamilton, Asaas, Meta, listas e links).
- **Alan:** revisa os itens de `revisao-do-alan.md` antes da fase em que eles entram e dá o ok final da troca.
- **Coordenadora da clínica:** confere a rotina nova da equipe e os textos que ela vai receber.

## 2. Preparar o repositório (uma vez)

1. **Pacote no repositório.** Coloque a pasta `sofia-nova/` inteira em `docs/sofia-nova/`. Se usar outro lugar, troque `docs/sofia-nova` pelo caminho novo em todo lugar: no passo 2, no script e no `settings.json` do passo 3 e nos pedidos da seção 3.
2. **Instruções do Claude Code.** No `CLAUDE.md` da raiz do repositório (crie, se não houver), acrescente a linha abaixo, que faz o Claude Code carregar as instruções do pacote em toda sessão:
   ```
   @docs/sofia-nova/CLAUDE.md
   ```
3. **Proteção do pacote.** O Claude Code não pode editar o pacote, só lê-lo. Copie `implementacao/claude-code/protege-pacote.sh` para `.claude/hooks/` no repositório, torne-o executável (`chmod +x .claude/hooks/protege-pacote.sh`) e junte o conteúdo de `implementacao/claude-code/settings.json` ao `.claude/settings.json` do repositório. O script precisa do `jq` instalado. Para testar, peça ao Claude Code para acrescentar uma linha em `docs/sofia-nova/implementacao/contratos.md`: ele tem de ser bloqueado (esse arquivo só o hook protege, então o teste mostra que o hook funciona). Depois, peça uma linha em `docs/sofia-nova/implementacao/progresso.md`: tem de passar. Os únicos arquivos do pacote que ele pode mudar são `progresso.md`, `duvidas.md` e `mapa-do-codigo.md`.
4. **Ambiente de teste.** Número de WhatsApp de teste, sandbox do Asaas e uma cópia de teste do Hamilton, sem dados reais. No ambiente em que o Claude Code roda, só chaves de teste: é isso que garante que nenhuma mensagem chega a uma pessoa real, mais do que qualquer instrução.
5. **Uma branch por fase,** com revisão da equipe antes de juntar.

## 3. Como pedir cada fase

Uma sessão nova do Claude Code por fase (`/clear` entre uma e outra). Copie o pedido e troque o N.

**Fase 0 (a primeira):**

```
Leia docs/sofia-nova/CLAUDE.md e docs/sofia-nova/implementacao/guia.md inteiro.
Depois, faça a Fase 0: confira no repositório cada item do mapa de partida
(seção 5 do guia) e escreva docs/sofia-nova/implementacao/mapa-do-codigo.md.
Não mude nenhum código nesta fase. Liste também o que existe no código de hoje
e o pacote não cita, como pergunta em duvidas.md. No fim, me diga quais itens
da Fase 0 de conferir.md ainda estão sem resposta e atualize progresso.md.
```

**Fases 1 a 10:**

```
Leia docs/sofia-nova/CLAUDE.md, a seção da Fase N em
docs/sofia-nova/implementacao/guia.md e todos os arquivos que ela indica.
Confira revisao-do-alan.md e conferir.md para a Fase N e me diga o que está
em aberto e o que isso bloqueia. Antes de mudar código, me apresente o plano:
os arquivos que vai criar ou mudar, como cada regra da fase vai ser atendida
e os testes TN de testes.md. Espere o meu ok. Depois, implemente, rode os
testes e me mostre o comando e a saída. Ao terminar, atualize progresso.md.
```

**Revisão do que ele fez, contra o pacote:**

```
Use um subagente para revisar o diff da Fase N contra o pacote
(docs/sofia-nova: a seção da fase no guia e as especificações que ela cita).
Confira se cada regra foi implementada e se cada caso dos testes TN tem teste.
Relate só o que afeta o comportamento; não comente estilo.
```

## 4. Como acompanhar

**Antes de cada fase**
- O Alan revisou os itens daquela fase em `revisao-do-alan.md`, e a equipe marcou.
- Os itens daquela fase em `conferir.md` têm resposta.
- O plano apresentado pelo Claude Code cobre todas as regras da seção da fase no guia.

**Durante**
- Acompanhe o começo de cada sessão. Se ele sair do plano, `Esc` para no meio da ação sem perder o que foi feito; `/rewind` volta o código e a conversa a um ponto anterior. Se a mesma correção não pegar duas vezes, `/clear` e um pedido novo, com o que aprendeu, funciona melhor que uma terceira correção.
- Responda as dúvidas de `duvidas.md` quando ele parar. Se a resposta muda uma regra, um texto ou um prompt, leve ao Alan, e a mudança entra no pacote (no arquivo da regra), nunca só no código.

**Depois de cada fase**
- Leia `progresso.md` e confira a evidência dos testes (o comando e a saída), não só "os testes passaram".
- Rode os testes você mesmo e os cenários de aceitação da fase no laboratório (`testes.md`).
- Faça a revisão contra o pacote (o terceiro pedido acima).
- No diff, procure os sinais de alerta abaixo.

## 5. Sinais de alerta

Pare e corrija quando o Claude Code:

1. copia um texto do pacote para dentro do código, ou muda uma palavra dele (o código carrega os textos dos arquivos do pacote);
2. usa o roteiro de hoje, a base de conhecimento ou as notas de sistema como fonte de alguma regra ou texto;
3. inventa uma regra, um texto, um prazo ou uma salvaguarda que o pacote não tem, em vez de registrar a dúvida;
4. implementa um item de `revisao-do-alan.md` que ainda não foi revisto;
5. supõe a resposta de um item de `conferir.md`;
6. simplifica a crise, adia o alerta ou o condiciona a outra coisa;
7. relaxa um requisito da LGPD (Europa, Frankfurt, registros sem o texto das mensagens, prazos de guarda);
8. diz que terminou sem mostrar os testes;
9. usa uma chave de produção ou manda mensagem para um número real.

## 6. Referências do Claude Code

- Instruções do projeto e importação com `@`: https://code.claude.com/docs/en/memory
- Bloquear a edição de arquivos protegidos com um hook: https://code.claude.com/docs/en/hooks-guide
- Regras de permissão (`Edit(...)` em `permissions.deny`): https://code.claude.com/docs/en/permissions
- Boas práticas (dar ao Claude um teste para rodar, revisar contra a especificação, `Esc`, `/rewind`, `/clear`): https://code.claude.com/docs/en/best-practices
