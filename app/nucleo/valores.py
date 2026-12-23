"""Valores do painel: preços, links, prazos, horários e interruptores. As sementes são os valores de
hoje (tabela "Marcadores" dos textos da terapia, relogios.md e decisão 26); o que a equipe salva
no painel vale por cima, com histórico."""

from sqlalchemy import select

from app.adaptadores.whatsapp.api import mesmo_numero, simulado
from app.config import config
from app.db import sessao
from app.nucleo.modelos import Valor

MAPS_ALLOS = "https://maps.app.goo.gl/Be5jaFoqM29zAAY5A"
TABELA_CFP = "https://site.cfp.org.br/servicos/tabela-de-honorarios/"

SEMENTES: dict[str, object] = {
    # Preços (decisões 6 e 7): a mensalidade e, ao lado, o valor por sessão, que nunca é calculado.
    "mensalidade_clinica_allos": 500,
    "sessao_clinica_allos": 120,
    "mensalidade_clinica_escola": 250,
    "sessao_clinica_escola": 60,
    "mensalidade_faixa_1": 200,
    "sessao_faixa_1": 50,
    "mensalidade_faixa_2": 150,
    "sessao_faixa_2": 35,
    "teto_faixa_3": 100,
    "sessao_faixa_3": 25,
    # Links (decisão 26).
    "link_detalhes": f"{config.base_url}/privacidade",
    "link_google": MAPS_ALLOS,
    "link_google_notas": MAPS_ALLOS,
    "link_tabela_honorarios": TABELA_CFP,
    "link_crp": TABELA_CFP,
    "link_playlist": "",
    "contato_coordenadora_neuro": "31 7400-2976",
    # Interruptores das frases (ficha da terapia, Painel). Sem playlist, a dos vídeos fica desligada.
    "frase_google_ativa": True,
    "frase_videos_ativa": False,
    "frase_fila_ativa": True,
    # Fluxo de parceiros (decisão 38): desligado, só o simulador e os números de teste entram nele;
    # quem chega de verdade por parceiro vai para a coordenadora, como antes.
    "parceiros_no_ar": False,
    "neuro_no_ar": False,  # o mesmo, para o fluxo da neuro (decisão 41)
    # Horário de envio das mensagens que a Sofia inicia.
    "horario_envio_inicio": 9,
    "horario_envio_fim": 21,
    # Prazos (relogios.md).
    "lembrete_horas": 23,
    "retomada_1_minutos": 40,
    "verificacao_faixa_minutos": 1,
    "reconferencia_pagamento_minutos": 15,
    "pedido_dados_dias": 15,
    "paciente_novo_horas": 24,
    "confirmacao_depois_da_sessao_horas": 2,
    "confirmacao_terapeuta_horas": 24,
    "confirmacao_supervisor_dias": 3,
    "mensalidade_em_aberto_dias": 7,
    "valor_visto_dias": 60,
    "contato_sessenta_dias": 60,
    "comeca_mais_tarde_dias": 14,
    "ligacao_devolucao_dias": None,
    "checagem_openai_minutos": 30,
    # Testes (decisão 20) e crise (a lista SINAIS_CRISE, que o pacote não traz: duvidas.md).
    "numeros_teste": [],
    "terapeuta_teste": 88,
    "sinais_crise": [],
    # Destinos de quem não procura atendimento (núcleo, Identificação): vazio = a coordenadora.
    "destino_estagio": "",
    "destino_parceria": "",
    "destino_fornecedor": "",
    "destino_imprensa": "",
    # Modelos da Meta aprovados (decisão 17): o que depende de um modelo fora desta lista não sai.
    "modelos_aprovados": ["alerta_thaina", "inicio_contato_allos", "pagamento_recebido",
                          "pos_primeira_sessao", "pix_do_mes", "paciente_novo",
                          "paciente_novo_sem_pagamento", "confirmacao_primeira_sessao",
                          "mensalidade_em_aberto"],
    "idioma_modelos": "pt_BR",
    # Botão que abre as mensagens de lista (o pacote não traz o texto: duvidas.md, D-002).
    "botao_lista": "Escolher",
}

_atuais: dict[str, object] = {}


class ValorInvalido(Exception):
    pass


def valor(chave: str):
    return _atuais.get(chave, SEMENTES[chave])


def numero_de_teste(telefone: str) -> bool:
    """Número da lista de teste do painel, ou do simulador."""
    return simulado(telefone) or any(mesmo_numero(telefone, n) for n in valor("numeros_teste"))


async def carregar() -> None:
    async with sessao() as s:
        linhas = (await s.scalars(select(Valor).order_by(Valor.id))).all()
    _atuais.clear()
    _atuais.update({v.chave: v.valor for v in linhas if v.chave in SEMENTES})


async def ler_valores() -> list[dict]:
    """Cada valor com a semente e o histórico (o mais novo primeiro)."""
    async with sessao() as s:
        linhas = (await s.scalars(select(Valor).order_by(Valor.id.desc()))).all()
    historico: dict[str, list] = {}
    for v in linhas:
        historico.setdefault(v.chave, []).append(
            {"valor": v.valor, "usuario": v.usuario, "quando": v.criado_em})
    return [{"chave": c, "valor": valor(c), "semente": s, "historico": historico.get(c, [])}
            for c, s in SEMENTES.items()]


def _converter(chave: str, v):
    semente = SEMENTES[chave]
    if semente is None or v is None:
        return v
    try:
        if isinstance(semente, bool):
            return v if isinstance(v, bool) else str(v).strip().lower() in ("1", "true", "sim", "on")
        if isinstance(semente, int):
            return int(v)
        if isinstance(semente, list):
            return [str(x).strip() for x in (v if isinstance(v, list) else str(v).splitlines())
                    if str(x).strip()]
    except (TypeError, ValueError) as erro:
        raise ValorInvalido(f"{chave}: valor inválido") from erro
    return str(v)


async def salvar_valor(chave: str, v, usuario: str) -> None:
    if chave not in SEMENTES:
        raise ValorInvalido(f"valor desconhecido: {chave}")
    v = _converter(chave, v)
    async with sessao() as s:
        s.add(Valor(chave=chave, valor=v, usuario=usuario))
        await s.commit()
    _atuais[chave] = v
