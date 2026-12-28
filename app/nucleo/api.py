"""Porta do núcleo (docs/arquitetura.md). As outras partes importam só daqui.

Além das assinaturas da arquitetura:
- `enviar_texto_fixo(..., opcoes=[...])`: botões ou opções que o código monta (horários, fichas,
  indicações), só nos textos que os declaram assim; com mais de três, vira lista.
- `enviar_fala(..., botoes_de="descoberta.formulacao")`: a fala do modelo com os botões de um texto.
- `enviar_conteudo(conversa, texto=..., imagem=...)`: dado que não é copy (copia-e-cola do Pix,
  QR), como está.
- `async with com_conversa(telefone) as conversa`: a conversa de outra pessoa, com a trava dela.
- `enviar_modelo_meta(..., botoes=[BotaoModelo(indice, tipo, valor)])`.
- `enviar_texto_fixo("horario.lista", {"linhas": [...]}, opcoes=[...])`: as linhas entram no
  lugar das linhas numeradas do exemplo (D-010).
- Com a conversa na coordenadora, `enviar_texto_fixo` e `enviar_fala` não mandam nada (só os
  textos do chamado e da crise saem).
- `chamar_coordenadora(..., marcadores={"quem", "idade", "data e hora", "terapeuta" (nome),
  "paciente_id", "terapeuta_id"})`: os ids vão à pendência do Hamilton.
- `Texto.montar(marcadores)` devolve (mensagens, botões) com os marcadores e os preços trocados.
- `agendar`: a tarefa volta a `Fluxo.tarefa` do fluxo em que a conversa estava; o tipo
  `lembrete_geral` é do núcleo (`lembrete.geral` + a pergunta pendente de novo).
- `Fluxo.executar(conversa, "anexo", {"midia_id", "mime"})`: o núcleo pergunta ao fluxo se o
  arquivo é dele (comprovante com cobrança aberta); ver `chegada._anexo`.
- `Fluxo.escolhas(conversa)`: (os textos que o modelo pode pôr na resposta pelo nome, o texto
  cujos botões vão com a pergunta dele). O texto escolhido sai por `Fluxo.executar(conversa,
  "fixo", {"nome"})`. Uma ferramenta do fluxo pode devolver `responda_com: [nomes]`, os textos
  que respondem ao que ela registrou: se a resposta do turno vier sem nenhum texto pelo nome ou
  sem a pergunta com os botões, o modelo refaz uma vez, com os dois.
- O estado do núcleo fica em `conversa.estado["nucleo"]` (identificação, ficha escolhida).
  `conversa.apagar` não vazio: a pessoa pediu para apagar o que contou; o resumo do fluxo não
  manda isso ao modelo. Depois de mexer em `conversa.estado`, chame `marcar_estado(conversa)`.
- `Fluxo.etapas(conversa) -> [Etapa(nome, impedimento, fala)]`: as etapas em que a coordenadora
  pode pôr a conversa (`destinos`, `colocar_na_etapa`); `Fluxo.largar_etapa(conversa)` solta a
  pergunta pendente que o fluxo guarda da conversa (passo, botões, relógios), e
  `Fluxo.ir_para(conversa, etapa, entrando)` roda a entrada da etapa (`entrando`: a conversa vem
  de outro fluxo ou da identificação, e o fluxo prepara o que `ao_entrar` prepara).
  `Fluxo.prende(conversa) -> str | None`: o motivo pelo qual a conversa não pode voltar à
  identificação (na terapia, o pagamento feito), ou None.
- Ganchos opcionais do `Fluxo` (quem não tem, fica como sempre): `atende(conversa) -> bool`
  (False: a conversa vai para a coordenadora como se o fluxo não estivesse pronto; o interruptor
  `parceiros_no_ar`); `fora_do_prompt(conversa) -> {"fatos": {números}, "<prompt>": [títulos]}`
  (os Fatos e as seções de prompt que a montagem tira para a conversa); e
  `para_a_identificacao(conversa) -> str | None` (uma linha a mais no estado da identificação).
- Os atalhos do simulador, também opcionais no `Fluxo`: `atalhos(conversa) -> [Atalho(chave, rotulo,
  impedimento, nota)]`, os passos que no atendimento real vêm de fora, e `usar_atalho(conversa,
  chave)`. O painel os lê por `atalhos(conversa)` e os roda por `usar_atalho(telefone, chave)`.
- A pendência que a coordenadora responde no painel (o presencial): `opcoes_da_pendencia` e
  `responder_pendencia` chamam os ganchos de mesmo nome do fluxo da conversa.
- A dúvida mandada à coordenadora (`mandar_duvida`, motivo `duvida`) não passa a conversa: ela
  responde pelo painel com `responder_duvida`, e a Sofia retoma se a pessoa esperava.
  `parada_na_duvida(conversa)`: a pessoa ainda não escolheu se continua, ou preferiu esperar, e os
  relógios da etapa não saem.
- `ENCERRA`, no resultado de uma ferramenta: ela já respondeu tudo com textos prontos, e o turno acaba.
- `entrar_no_fluxo(conversa, fluxo, origem)`: a conversa passa ao fluxo sem a entrada dele (o fluxo
  segue de uma etapa sua, como a coordenadora faz em `colocar_na_etapa`).
- Dentro de um turno do modelo, a troca de fluxo (`mudar_fluxo`) espera a fala do modelo sair
  (achado 1 da seção 5.7 do plano de parcerias); fora dele, é na hora.
- `sessao_de(conversa)`: a sessão em que a conversa está aberta, para o fluxo gravar uma tabela sua
  na mesma transação do turno.
- Textos novos (decisão 36): `criar_texto_novo`, `mudar_texto_novo` (etapas e "quando usar"),
  `etapas_de_texto_novo()` (as chaves `identificacao` e `<fluxo>/<etapa>`) e
  `textos_novos_da_etapa(conversa)`; o texto e os botões mudam pelo `salvar_texto`.
"""

from app.nucleo.agenda import (agendar, agendar_lembrete_geral, cancelar_agendamentos,
                               hora_do_lembrete, lembrete_pode_sair, mandar_ao_responder,
                               programar_retomada,
                               repetir_pergunta)
from app.nucleo.chegada import MensagemRecebida, receber
from app.nucleo.conversas import (Atalho, Etapa, Fluxo, com_conversa, entrar_no_fluxo, marcar_estado,
                                  mudar_etapa, mudar_fluxo, registrar_evento, registrar_fluxo,
                                  sessao_de)
from app.nucleo.coordenadora import (Destino, acionar_crise, assumir, chamar_coordenadora,
                                     colocar_na_etapa, destinos, devolver)
from app.nucleo.duvida import parada as parada_na_duvida
from app.nucleo.envio import (JanelaFechada, enviada_pela_sofia, enviar_conteudo, enviar_fala,
                              enviar_modelo_meta, enviar_texto_fixo)
from app.nucleo.modelos import Conversa, Mensagem, Pendencia
from app.nucleo.montagem import ENCERRA
from app.nucleo.pendencias import (abrir_pendencia, fechar_pendencia, listar_pendencias,
                                   registrar_pedido_dados, resolver_pendencia, subir_pendencia)
from app.nucleo.porta_painel import (POR_PAGINA, apagar_conversa, atalhos, enviar_como_coordenadora,
                                     funil, listar_conversas, obter_conversa, opcoes_da_pendencia,
                                     responder_duvida, responder_pendencia, ultimas_mensagens,
                                     usar_atalho)
from app.nucleo.tempo import agora, janela_aberta, no_dia, regra_das_23_horas
from app.nucleo.textos import (ConferenciaFalhou, Texto, TextoIndisponivel, TextoInvalido,
                               argumentos, historico_texto, listar_textos, salvar_texto, texto,
                               usar_textos)
from app.nucleo.textos_novos import (criar_texto_novo, etapas_de_texto_novo, mudar_texto_novo,
                                     textos_novos_da_etapa)
from app.nucleo.valores import ValorInvalido, ler_valores, numero_de_teste, salvar_valor, valor

__all__ = [
    "Atalho", "Conversa", "ConferenciaFalhou", "Destino", "Etapa", "Fluxo", "JanelaFechada", "Mensagem", "MensagemRecebida",
    "POR_PAGINA", "Pendencia", "Texto", "TextoIndisponivel", "TextoInvalido", "ValorInvalido",
    "abrir_pendencia", "acionar_crise", "apagar_conversa", "agendar", "agendar_lembrete_geral", "agora",
    "argumentos", "assumir", "atalhos", "cancelar_agendamentos", "chamar_coordenadora", "colocar_na_etapa", "com_conversa",
    "criar_texto_novo", "etapas_de_texto_novo", "mudar_texto_novo", "textos_novos_da_etapa",
    "destinos", "devolver",
    "parada_na_duvida", "enviada_pela_sofia", "enviar_como_coordenadora", "enviar_conteudo", "enviar_fala",
    "enviar_modelo_meta",
    "enviar_texto_fixo", "entrar_no_fluxo", "fechar_pendencia", "funil", "historico_texto", "hora_do_lembrete", "janela_aberta",
    "lembrete_pode_sair", "ler_valores", "listar_conversas", "listar_pendencias",
    "listar_textos", "mandar_ao_responder", "marcar_estado", "mudar_etapa", "mudar_fluxo", "no_dia", "numero_de_teste",
    "obter_conversa", "opcoes_da_pendencia", "responder_duvida", "responder_pendencia",
    "programar_retomada", "receber", "registrar_evento", "registrar_fluxo",
    "registrar_pedido_dados", "regra_das_23_horas", "repetir_pergunta", "resolver_pendencia",
    "salvar_texto", "salvar_valor", "sessao_de", "subir_pendencia", "texto", "ultimas_mensagens", "usar_atalho", "usar_textos", "valor",
]
