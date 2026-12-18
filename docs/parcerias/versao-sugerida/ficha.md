# Ficha · fluxo de parceiros · versão sugerida

1. **Para quê:** atender quem chega por uma instituição parceira que paga todo ou parte do atendimento (prefeituras, empresas), com as regras de cada parceiro, e prestar contas ao parceiro, sem que ele saiba quem faz terapia.
2. **Entra:** pelo link de captação do parceiro, ou quando a pessoa diz, na identificação, que tem o atendimento pago, todo ou em parte, por uma prefeitura ou empresa parceira (`o_que_procura = parceiro`). A Sofia nunca puxa o assunto.
3. **Etapas:** reconhecimento e vínculo; aviso (IA, sigilo, escolha); descoberta (da terapia); apresentação e benefício; objeções (da terapia, com o bloco de parceiros); dados e horário (da terapia, sem pagamento); depois da primeira sessão, com NPS e convite; 60 dias (da terapia, com o convite); rotina do mês (dia 17 e dia 22). Detalhe em `especificacao.md`.
4. **Prompts e textos fixos:** `prompts/voz-de-parceiros.md`, `prompts/reconhecimento-e-vinculo.md`, `prompts/objecoes-bloco-de-parceiros.md`; `textos-fixos.md`; `argumentos.md`; uma ficha por parceiro em `fichas/`; `relatorio.md`; `pagina-de-detalhes.md` (a escrever).
5. **Ferramentas:** `registrar_vinculo`, `como_botao` (Sim, trabalho; Não trabalho; Quero começar; Me chama depois), `usar_argumento`, `enviar_valores`, `mudar_caminho` (`outro_servico`), `seguir_sem_beneficio`, `programar_retomada` (pelo prompt das objeções), e as gerais do núcleo.
6. **Estado:** o parceiro; a declaração de vínculo; o modelo de pagamento da ficha; a nota do NPS.
7. **Painel:** a ficha de cada parceiro ativo; a pendência do relatório; as etapas.
8. **Contatos ativos:** depois da primeira sessão (`pos_primeira_sessao_parceiro`), aos 60 dias, a retomada combinada. Para a equipe: `paciente_novo_parceiro` e, no dia 17, `lembrete_registro_parceiro`.
9. **Eventos:** os da terapia, com o parceiro e o vínculo.
10. **Pendências:** parceiro que a Sofia não reconhece (coordenadora); quem tem o vínculo confirmado e parou nos dados ou no horário, depois do lembrete (coordenadora, frase neutra, A17); o relatório do mês (equipe, dia 22).
11. **Sai:** para a identificação e daí para a terapia ou a neuro, quando a pessoa não tem o vínculo e quer ser atendida fora da parceria; para a neuro, quando quem tem direito procura avaliação; para a venda da terapia, quando a pessoa pede outra opção e segue sem o benefício; para a coordenadora, quando a Sofia não reconhece o parceiro.
