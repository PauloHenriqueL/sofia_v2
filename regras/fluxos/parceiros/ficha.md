# Ficha · fluxo de parceiros

1. **Para quê:** atender quem chega por uma instituição parceira que paga todo ou parte do atendimento (prefeituras, empresas), com as regras de cada parceiro, e prestar contas ao parceiro, sem que ele saiba quem faz terapia.
2. **Entra:** pelo link de captação do parceiro, ou quando a pessoa fala do parceiro na identificação. A Sofia nunca puxa o assunto.
3. **Etapas:**

   | Etapa | Tipo | O que faz avançar |
   |---|---|---|
   | Reconhecer o parceiro | código e prompt | parceiro na lista de ativos (se não, coordenadora) |
   | Vínculo | texto fixo | tem o vínculo (se não, venda normal da terapia) |
   | Benefício | texto fixo, com a ficha do parceiro | envio |
   | Aviso de IA (da terapia), aviso de parceiros e descoberta (da terapia), sempre | texto fixo e prompt | a ponte |
   | Pagamento da parte da pessoa, se houver (da terapia) | texto fixo e código | pagamento confirmado, ou comprovante em conferência |
   | Dados que faltam e horário (da terapia), com o aviso de parceiros ao terapeuta | texto fixo, conversa e código | horário escolhido e reservado |
   | Depois da primeira sessão (da terapia), com o NPS, e aos 60 dias (da terapia) | texto fixo e prompt | confirmação da sessão; o dia do contato |
   | Relatório do parceiro | código e equipe | todo mês |

4. **Prompts e textos fixos:** `prompts/parceiros.md` e `prompts/voz-de-parceiros.md` (a escrever); `textos-fixos.md`; `pagina-de-detalhes.md` (a escrever); uma ficha por parceiro em `fichas/`; `relatorio.md`. Usa também os prompts e textos da terapia das etapas que usa, como estão, com as diferenças da especificação (seção 3), e a voz da terapia sem a frase do trabalho.
5. **Ferramentas:** `registrar_vinculo` (com o parceiro, também quando ele é reconhecido pelo que a pessoa escreve), `chamar_coordenadora`, `programar_retomada`, `acionar_crise`, e as das etapas da terapia que usa. Não acrescenta motivo de chamada da coordenadora: parceiro desconhecido vai como `outro`, com um resumo.
6. **Estado:** o parceiro; a declaração de vínculo; a parte que a pessoa paga, se houver; a nota do NPS.
7. **Painel:** a ficha de cada parceiro ativo; a tela dos relatórios.
8. **Contatos ativos:** os da terapia que o fluxo usa: depois da primeira sessão (com `pos_primeira_sessao_parceiro` quando o parceiro paga tudo), aos 60 dias, a retomada combinada, o pagamento recebido com a janela fechada e o Pix do mês da parte da pessoa. Sem vaga aberta, porque não há faixas. Para a equipe, o aviso de paciente novo é o `paciente_novo_parceiro`.
9. **Eventos:** os da terapia, com o parceiro e o vínculo.
10. **Pendências** que o fluxo abre: parceiro que a Sofia não reconhece (coordenadora); quem deixou de pagar a parte dela e não regularizou (coordenadora, para desligar do benefício); quem tem tudo pago pelo parceiro e parou nos dados ou no horário, depois do lembrete (coordenadora, como quem pagou, na terapia, com uma frase própria no chamado, porque "pagou e parou" seria falso: "tem o atendimento pago pelo parceiro e parou antes de terminar a marcação", a revisar na implementação); o relatório do mês (equipe, para conferir e mandar).
11. **Sai:** para a venda da terapia, quando a pessoa não tem o vínculo; para a coordenadora, quando a Sofia não reconhece o parceiro. Quem não consegue pagar a parte dela não começa, sem outra opção.
