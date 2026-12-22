"""O que muda nas etapas da terapia para quem vem por parceiro (seção 5.2 do plano de parcerias),
pelos pontos de extensão da terapia (`app/fluxos/terapia/variante.py`). A terapia não sabe que
existe parceiro: ela pede o texto pelo nome, e esta variante diz a versão."""

import logging
import re
from functools import cache
from pathlib import Path

from app.fluxos.parceiros import fichas
from app.fluxos.terapia import horario
from app.fluxos.terapia.variante import Variante
from app.nucleo import api as nucleo

log = logging.getLogger(__name__)

ARGUMENTOS = "fluxos/parceiros/argumentos.md"
_ARQUIVO_DOS_ARGUMENTOS = Path(__file__).resolve().parents[3] / "regras" / ARGUMENTOS
# As três objeções que só existem aqui (5.6 do plano); vão ao grupo de parcerias do banco.
TIPOS_A_MAIS = ["sigilo_parceiro", "outra_opcao", "saida_do_parceiro"]
# O argumento do sigilo tem uma versão por modelo (A5); a garantia sem prazo só vale no desconto
# em folha (filtro "Valem" de `argumentos.md`).
SO_NO_MODELO = {"sigilo_parceiro": "paga_tudo",
                "sigilo_parceiro_desconto_em_folha": "desconto_em_folha",
                "garantia_sem_prazo": "desconto_em_folha"}
CONVITE = "parceiros.convite"
NPS = "parceiros.nps"
MOTIVO_PAROU = "parou_na_marcacao_com_tudo_pago_pelo_parceiro_parceiros"


def de(conversa) -> dict:
    return conversa.estado.setdefault("parceiros", {})


def ficha_da(conversa) -> fichas.Ficha | None:
    return fichas.por_slug((conversa.estado.get("parceiros") or {}).get("parceiro"))


@cache
def _valem() -> frozenset[str]:
    """Os argumentos da terapia que valem para parceiros: a seção "Valem" de `argumentos.md`."""
    texto = _ARQUIVO_DOS_ARGUMENTOS.read_text(encoding="utf-8")
    secao = texto.split("\n## Valem", 1)[1].split("\n## ", 1)[0]
    return frozenset(re.findall(r"`([a-z0-9_]+)`", secao))


def _aberturas() -> list[str]:
    """As aberturas do `parceiros.convite`, como o "Quando" dele as diz, na ordem: depois da
    primeira sessão e aos 60 dias."""
    return re.findall(r'com a abertura "([^"]+)"', nucleo.texto(CONVITE).quando)


class VarianteParceiros(Variante):
    retomadas = False          # achado 7: as retomadas da decisão falam das duas clínicas
    frase_do_trabalho = False  # fechamentos sem a frase de ajudar fora da Allos

    def _convite(self, conversa, qual: int) -> list[tuple[str, dict]]:
        f = ficha_da(conversa)
        aberturas = _aberturas()
        if not f.link_url or len(aberturas) <= qual:
            log.warning("parceiro %s: o convite aos colegas não saiu (falta o link de captação "
                        "na ficha ou a abertura no texto)", f.slug)
            return []
        return [(CONVITE, {"abertura": aberturas[qual]}),
                (f"parceiros.convite_colegas_{f.modelo}", {})]

    def textos(self, conversa, nome: str) -> list[tuple[str, dict]]:
        f = ficha_da(conversa)
        if f is None:
            return [(nome, {})]
        m = f.modelo
        sigilo = "parceiros.sigilo" if m == "paga_tudo" else "parceiros.sigilo_desconto_em_folha"
        trocas = {
            "aviso.ia": [("aviso.ia", {}), (sigilo, {})],
            "aviso.escolha": [("parceiros.aviso_escolha", {})],
            "apresentacao": [("parceiros.apresentacao", {})],
            "apresentacao.ver_opcoes": [],
            "decisao.escolha": [(f"parceiros.beneficio_{m}", {})],
            "decisao.escolha_sem_videos": [(f"parceiros.beneficio_{m}", {})],
            "preco.valores": [(f"parceiros.valor_{m}", {})],
            "preco.na_apresentacao": [(f"parceiros.valor_{m}", {})],
            "dados.abertura": [("parceiros.dados_abertura", {}), (nome, {})],
            "dados.nome_e_idade": [("parceiros.dados_abertura", {}),
                                   ("dados.abertura_nome_e_idade", {})],
            "dados.abertura_so_nome": [("parceiros.dados_abertura", {}), (nome, {})],
            "dados.resumo": [],
            "horario.dias": [("horario.disponibilidade", {})],
            "equipe.paciente_novo": [("parceiros.paciente_novo", {})],
            "pos_sessao.paciente": [("parceiros.pos_sessao", {})],
            "decisao.retomada_1": [],
            "decisao.retomada_2": [],
            "decisao.retomada_2_sem_frase": [],
            "objecoes.lembrete": [],
            "objecoes.lembrete_sem_frase": [],
        }
        if nome == "pos_sessao.fechamento_google":
            return self._convite(conversa, 0)
        if nome in ("sessenta.fechamento_avaliacao", "sessenta.fechamento_indicacao"):
            return self._convite(conversa, 1)
        return trocas.get(nome, [(nome, {})])

    def marcadores(self, conversa) -> dict:
        f = ficha_da(conversa)
        if f is None:
            return {}
        return {"parceiro": f.nome, "valor": f.valor, "link_captacao": f.link_url}

    def argumento_vale(self, conversa, t) -> bool:
        f = ficha_da(conversa)
        if f is None:
            return False
        if t.nome in SO_NO_MODELO:
            return SO_NO_MODELO[t.nome] == f.modelo
        if t.arquivo == ARGUMENTOS:
            return True
        return t.arquivo.startswith("fluxos/terapia/") and any(
            t.nome == v or t.nome.startswith(f"{v}_") for v in _valem())

    def grupo_da_objecao(self, tipo: str, tipos: list[str]) -> str:
        if tipo not in TIPOS_A_MAIS:
            return super().grupo_da_objecao(tipo, tipos)
        grupo = next((a.grupo for a in nucleo.argumentos() if a.arquivo == ARGUMENTOS), "")
        return grupo.split(" ", 1)[0] + " "

    def pode_marcar(self, conversa) -> bool:
        """A11: o vínculo confirmado faz o papel do pagamento."""
        return bool(de(conversa).get("vinculo"))

    async def marcar(self, conversa, opcao: dict) -> dict:
        """A10: o cadastro no Hamilton pede uma mensalidade (`docs/hamilton.md`, lacuna 9), e a
        pessoa não tem. Até haver o cadastro sem mensalidade, a coordenadora marca, com o horário
        que a pessoa escolheu."""
        f = ficha_da(conversa)
        await nucleo.chamar_coordenadora(
            conversa, "outro",
            f"parceria com {f.nome}: escolheu {horario.linha(opcao)}; o "
            "Hamilton ainda não cadastra paciente sem mensalidade, então a marcação é da "
            f"coordenação (terapeuta {opcao['terapeuta']} no Hamilton)")
        return {"coordenadora": True, "instrucao": "não diga mais nada"}

    def motivo_parou(self, conversa) -> tuple[str, dict | None]:
        f = ficha_da(conversa)
        return MOTIVO_PAROU, {"parceiro": f.nome if f else ""}

    def pergunta_antes_de_continuar(self, conversa) -> str | None:
        return NPS

    async def registrar_resposta(self, conversa, nome: str, nota: int) -> None:
        if nome == NPS:
            de(conversa)["nps"] = nota
            nucleo.marcar_estado(conversa)
            await nucleo.registrar_evento(conversa, "nps", {"nota": nota})
