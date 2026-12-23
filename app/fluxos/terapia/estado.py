"""O estado da terapia, guardado em `conversa.estado["terapia"]` (especificação da terapia,
"Estado da conversa e eventos"; `regras/implementacao/estado-e-eventos.md`, seção 2), e o envio
dos textos fixos com os marcadores que a terapia preenche."""

import logging
from contextlib import asynccontextmanager
from datetime import date, datetime, timedelta

from sqlalchemy import select

from app.db import sessao
from app.fluxos.terapia import variante
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

# Os preços que os textos mostram (núcleo, `textos.CHAVES_DE_PRECO`).
CHAVES_DE_PRECO = (
    "mensalidade_clinica_allos", "sessao_clinica_allos", "mensalidade_clinica_escola",
    "sessao_clinica_escola", "mensalidade_faixa_1", "sessao_faixa_1", "mensalidade_faixa_2",
    "sessao_faixa_2", "teto_faixa_3", "sessao_faixa_3",
)
MESES = ["janeiro", "fevereiro", "março", "abril", "maio", "junho", "julho", "agosto",
         "setembro", "outubro", "novembro", "dezembro"]
# A faixa como o Hamilton a chama (asaas.md, valores permitidos) e o número dela no painel.
FAIXAS = {"200": "1", "150": "2"}


class ConversaApagada(LookupError):
    """A conversa não existe mais ("Recomeçar conversa" no simulador, ou apagada no painel)."""


@asynccontextmanager
async def conversa_por_id(conversa_id: int):
    """A conversa de outra pessoa (o paciente de um aviso à equipe, alguém da fila), com a trava
    dela, pela porta do núcleo; `ConversaApagada`, se ela não existe mais. Nunca para a conversa
    que a tarefa atual já tem."""
    async with sessao() as s:
        telefone = await s.scalar(select(nucleo.Conversa.telefone).where(
            nucleo.Conversa.id == conversa_id))
    if telefone is None:
        raise ConversaApagada(f"a conversa {conversa_id} não existe mais")
    async with nucleo.com_conversa(telefone) as conversa:
        yield conversa


async def uma_a_uma(tarefa: str, itens: list, fazer) -> None:
    """`fazer(item)` para cada conversa de uma tarefa diária: a apagada é pulada, e o erro de uma
    não impede as seguintes; no fim os erros sobem, e o agendador avisa a equipe."""
    erros = []
    for item in itens:
        try:
            await fazer(item)
        except ConversaApagada as erro:
            log.warning("%s: %s; pulada", tarefa, erro)
        except Exception as erro:
            erros.append(erro)
    if erros:
        raise ExceptionGroup(tarefa, erros)


def de(conversa) -> dict:
    return conversa.estado.setdefault("terapia", {})


def salvar(conversa) -> None:
    nucleo.marcar_estado(conversa)


def para_si(t: dict) -> bool:
    return t.get("para_quem", "si") == "si"


def primeiro_nome(conversa) -> str:
    return (conversa.nome or conversa.nome_perfil or "").split(" ")[0]


def paciente(t: dict) -> str:
    """Como os textos chamam quem vai ser atendido: o primeiro nome, quando já foi dito, ou como a
    identificação registrou ("a sua filha")."""
    p = t.get("paciente") or {}
    nome = (t.get("dados") or {}).get("nome_completo") or p.get("nome")
    return nome.split(" ")[0] if nome else (p.get("como_chamar") or "quem vai fazer a terapia")


def idade_paciente(t: dict) -> int | None:
    idade = (t.get("dados") or {}).get("idade") or (t.get("paciente") or {}).get("idade")
    return int(idade) if idade not in (None, "") else None


def menor(t: dict) -> bool:
    idade = idade_paciente(t)
    return idade is not None and idade < 18


def valores_vistos(t: dict) -> dict:
    """Os valores que a pessoa viu valem 60 dias depois do primeiro preço mostrado; depois, vale
    o painel, e o prazo recomeça (terapia, O que o código garante)."""
    vistos = t.get("valores_vistos")
    prazo = timedelta(days=nucleo.valor("valor_visto_dias"))
    if vistos and nucleo.agora() - datetime.fromisoformat(vistos["desde"]) < prazo:
        return vistos
    t["valores_vistos"] = {"desde": nucleo.agora().isoformat(),
                           **{c: nucleo.valor(c) for c in CHAVES_DE_PRECO}}
    return t["valores_vistos"]


def valor_da_escolha(t: dict) -> int:
    v = valores_vistos(t)
    if t.get("clinica") == "allos":
        return v["mensalidade_clinica_allos"]
    if t.get("faixa") in FAIXAS:
        return v[f"mensalidade_faixa_{FAIXAS[t['faixa']]}"]
    return v["mensalidade_clinica_escola"]


def sessao_da_escolha(t: dict) -> int:
    v = valores_vistos(t)
    if t.get("faixa") in FAIXAS:
        return v[f"sessao_faixa_{FAIXAS[t['faixa']]}"]
    return v["sessao_clinica_escola"]


def comeca_a_partir_de(t: dict) -> date | None:
    texto = t.get("comeca_a_partir_de")
    return date.fromisoformat(texto) if texto else None


def comeca_mais_adiante(t: dict) -> bool:
    """Mais adiante quer dizer a mais de duas semanas (terapia, etapa 9)."""
    inicio = comeca_a_partir_de(t)
    return inicio is not None and (inicio - nucleo.agora().date()).days > \
        nucleo.valor("comeca_mais_tarde_dias")


async def desviar_para_depois(conversa) -> bool:
    """Quem só pode começar mais adiante passa, uma vez por venda, ao prompt das objeções, que
    combina o dia de chamá-la, no lugar do pagamento ou da conferência da vaga (etapa 9)."""
    t = de(conversa)
    if not comeca_mais_adiante(t) or t.get("desvio_feito"):
        return False
    t["desvio_feito"] = True
    salvar(conversa)
    await nucleo.mudar_etapa(conversa, "objecoes")
    return True


def janela_aberta(conversa) -> bool:
    return nucleo.janela_aberta(conversa.ultima_mensagem_pessoa)


def existe(nome: str) -> bool:
    try:
        return nucleo.texto(nome).disponivel
    except KeyError:
        return False


def texto_do_passo(t: dict) -> str | None:
    """A pergunta pendente, quando ela é um texto fixo com botões fixos (os da fala do modelo)."""
    passo = t.get("passo") or ""
    return passo if existe(passo) and not nucleo.texto(passo).dinamico else None


def marcadores(conversa, extra: dict | None = None) -> dict:
    t = de(conversa)
    return {**{c: v for c, v in valores_vistos(t).items() if c != "desde"},
            "nome": primeiro_nome(conversa), "paciente": paciente(t),
            **(extra or {})}


async def enviar_texto_fixo(conversa, nome: str, extra: dict | None = None,
                            opcoes: list[str] | None = None) -> bool:
    """O texto pelo nome, com os valores que a pessoa viu, o nome dela e o paciente. O fluxo que
    usa a etapa pode trocar a versão (`variante.textos`); False quando nada sai no lugar do
    nome (a pergunta não existe para ele)."""
    v = variante.de(conversa)
    saem = v.textos(conversa, nome)
    for n, mais in saem:
        await nucleo.enviar_texto_fixo(
            conversa, n, marcadores(conversa, {**v.marcadores(conversa), **mais, **(extra or {})}),
            opcoes=opcoes if n == saem[-1][0] else None)
    return bool(saem)


async def falar_ou_chamar(conversa, nome: str, extra: dict | None = None) -> None:
    """O texto; com a janela fechada, sai o `inicio_contato_allos`, e o texto vai na resposta dela."""
    if janela_aberta(conversa):
        await enviar_texto_fixo(conversa, nome, extra)
        return
    await nucleo.enviar_modelo_meta(conversa.telefone, "inicio_contato_allos",
                                    [primeiro_nome(conversa)])
    nucleo.mandar_ao_responder(conversa, nome, marcadores(conversa, extra))


async def falta_texto(conversa, nome: str) -> None:
    """Decisão 25: faltou o texto para o caso, e o caso vai para a coordenadora."""
    log.warning("texto não disponível: %s", nome)
    await nucleo.chamar_coordenadora(conversa, "outro", f"falta o texto {nome} para seguir")


def com_frase(t: dict) -> bool:
    """No máximo duas vezes, contando todas as conversas (O que o código garante)."""
    return t.get("frase_trabalho", 0) < 2


async def enviar_com_frase(conversa, nome: str, sem_frase: str, extra: dict | None = None) -> None:
    t = de(conversa)
    if com_frase(t) and variante.de(conversa).frase_do_trabalho:
        t["frase_trabalho"] = t.get("frase_trabalho", 0) + 1
        salvar(conversa)
        await enviar_texto_fixo(conversa, nome, extra)
    else:
        await enviar_texto_fixo(conversa, sem_frase, extra)
