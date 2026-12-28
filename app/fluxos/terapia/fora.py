"""Indicações fora da Allos (decisão 45): na faixa de até R$ 100, a Clínica Social da ABPBE e as
clínicas-escola das faculdades; em `indicar_fora`, as mesmas faculdades, para quem quer presencial
fora de BH, ou o texto do plano de saúde. Os contatos saem como estão na tabela
`regras/fluxos/terapia/clinicas-escola.md`; o modelo só escolhe a cidade."""

from pathlib import Path

from app.fluxos.terapia import estado
from app.fluxos.terapia.estado import enviar_texto_fixo
from app.nucleo import api as nucleo

TABELA = Path(__file__).resolve().parents[3] / "regras/fluxos/terapia/clinicas-escola.md"
# Os nomes na pergunta dos 60 dias (a linha da lista do WhatsApp tem até 24 caracteres).
ABPBE = "Clínica Social da ABPBE"
FACULDADE = "Clínica de faculdade"


def _contato(contato: str, site: str) -> str:
    """O telefone e o WhatsApp; sem eles, o e-mail; sem nenhum dos dois, o link."""
    telefones = [c for c in contato.split(" · ") if "@" not in c]
    return " · ".join(telefones) or contato or site


def _ler_tabela() -> dict[str, list[str]]:
    """As linhas da mensagem por cidade ("Recife (PE)"), só da seção "Prontas para usar"."""
    secao = TABELA.read_text(encoding="utf-8").split("\n## Prontas para usar\n", 1)[1]
    linhas = [x for x in secao.split("\n## ", 1)[0].splitlines() if x.startswith("|")]
    cidades: dict[str, list[str]] = {}
    for linha in linhas[2:]:  # depois do cabeçalho
        uf, cidade, faculdade, contato, site = (c.strip() for c in linha.split("|")[1:6])
        cidades.setdefault(f"{cidade} ({uf})", []).append(f"*{faculdade}:* {_contato(contato, site)}")
    return cidades


FACULDADES = _ler_tabela()


def _anotar(t: dict, lugar: str) -> None:
    recebidas = t.setdefault("indicacoes_recebidas", [])
    if lugar not in recebidas:
        recebidas.append(lugar)


async def ate_100(conversa) -> bool:
    """[Até R$ 100 por mês], ou [Opções fora da Allos] na mensagem da fila: a ABPBE e a pergunta da
    cidade. Com a cidade já dita, False: o modelo segue com `indicar_faculdades`."""
    t = estado.de(conversa)
    if conversa.etapa not in ("faixas", "fila"):  # um botão antigo: a resposta é das faixas
        await nucleo.mudar_etapa(conversa, "faixas")
    t["passo"] = "faixas.ate_100" if t.get("cidade") else "faixas.ate_100_cidade"
    _anotar(t, ABPBE)
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "faixas.ate_100_abpbe")
    if t.get("cidade"):
        return False
    await enviar_texto_fixo(conversa, "faixas.ate_100_cidade")
    # O texto não termina na pergunta: sem isto, ela não ficaria pendente nem teria lembrete.
    conversa.pergunta_pendente = {"texto_fixo": "faixas.ate_100_cidade"}
    await nucleo.agendar_lembrete_geral(conversa)
    return True


async def indicar_faculdades(conversa, cidade: str, cidade_dita: str) -> dict:
    """As faculdades da cidade da tabela e, uma vez só, o contato dos 60 dias, para quem recebeu o
    aviso dele."""
    if cidade not in FACULDADES:
        return {"erro": "cidade fora da tabela: escolha uma da lista"}
    t = estado.de(conversa)
    t["cidade"] = cidade_dita
    if (t.get("passo") or "").startswith("faixas.ate_100"):
        t["passo"] = None
    _anotar(t, FACULDADE)
    avisar = t.get("aviso_60_dias") and not t.get("aviso_das_indicacoes")
    if avisar:
        t["aviso_das_indicacoes"] = True
    estado.salvar(conversa)
    await enviar_texto_fixo(conversa, "faixas.ate_100_faculdades",
                            {"faculdades": "\n".join(FACULDADES[cidade])})
    if avisar:
        await enviar_texto_fixo(conversa, "faixas.ate_100_bolha_3")
    return {"enviado": True}


async def indicar_fora(conversa, args: dict) -> dict:
    """No presencial, a `fala` do modelo sai antes da lista."""
    if args["motivo"] == "plano":
        await enviar_texto_fixo(conversa, "fora.plano_de_saude")
        return {"enviado": True}
    if falta := [c for c in ("cidade", "cidade_dita", "fala") if not args.get(c)]:
        return {"enviado": False, "falta": falta, "instrucao": "nada foi enviado: se ela ainda não "
                "disse em que cidade mora, pergunte; com a cidade, use a ferramenta de novo, com "
                "a fala"}
    if args["cidade"] in FACULDADES:
        await nucleo.enviar_fala(conversa, args["fala"])
    return await indicar_faculdades(conversa, args["cidade"], args["cidade_dita"])
