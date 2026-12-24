"""Os pontos de extensão da terapia (regra "Fluxos independentes" do núcleo): um fluxo que usa as
etapas da terapia registra aqui a sua variante, e a terapia a consulta nos pontos em que ele pode
mudar alguma coisa. A terapia não sabe quem usa; para quem vem por ela, vale a `Variante` padrão,
que deixa tudo como sempre foi.

- qual texto sai: a etapa pede o texto pelo nome lógico (`textos`), e a variante devolve a versão,
  mais de um texto (um passo a mais) ou nenhum (a pergunta não existe ali, e a etapa segue);
- quais ferramentas, botões e argumentos valem (`argumento_vale`, `grupo_da_objecao`);
- o que conta como pago (`pode_marcar`) e o que acontece na marcação (`marcar`);
- por qual parceiro a pessoa veio (`parceiro`);
- os relógios e frases que não valem (`retomadas`, `frase_do_trabalho`) e a pergunta a mais depois
  da primeira sessão (`pergunta_antes_de_continuar`)."""

from app.nucleo import api as nucleo

ARGUMENTOS_DA_TERAPIA = "fluxos/terapia/"


class Variante:
    """A terapia como ela é."""

    retomadas = True          # retomadas da decisão, lembretes das objeções e do caminho do valor
    frase_do_trabalho = True  # a frase de ajudar fora da Allos (as versões "sem frase" ficam)

    def textos(self, conversa, nome: str) -> list[tuple[str, dict]]:
        """Os textos que saem no lugar de `nome`, cada um com os marcadores a mais."""
        return [(nome, {})]

    def principal(self, conversa, nome: str) -> str:
        """O texto que responde pela pergunta (os botões, a versão registrada): o último."""
        saem = self.textos(conversa, nome)
        return saem[-1][0] if saem else nome

    def marcadores(self, conversa) -> dict:
        return {}

    def parceiro(self, conversa) -> str | None:
        """Por qual parceiro a pessoa veio, para a tabela de resultados."""
        return None

    def argumento_vale(self, conversa, t) -> bool:
        return t.arquivo.startswith(ARGUMENTOS_DA_TERAPIA)

    def grupo_da_objecao(self, tipo: str, tipos: list[str]) -> str:
        """O começo do grupo do banco que responde à objeção ("3. ")."""
        return f"{tipos.index(tipo) + 1}. "

    def pode_marcar(self, conversa) -> bool | None:
        """None: vale a regra da terapia (pagamento confirmado ou em conferência)."""
        return None

    async def marcar(self, conversa, opcao: dict) -> dict | None:
        """None: a marcação segue como na terapia; senão, o resultado para o modelo."""
        return None

    def motivo_parou(self, conversa) -> tuple[str, dict | None]:
        """O motivo do chamado de quem parou nos dados ou no horário depois do lembrete."""
        return "pagou_e_nao_terminou", None

    def pergunta_antes_de_continuar(self, conversa) -> str | None:
        """Um texto (com a lista de 1 a 10) que sai antes do `pos_sessao.continuar`."""
        return None

    async def registrar_resposta(self, conversa, nome: str, nota: int) -> None:
        return None


PADRAO = Variante()
_por_fluxo: dict[str, Variante] = {}


def registrar(fluxo: str, variante: Variante) -> None:
    _por_fluxo[fluxo] = variante


def de(conversa) -> Variante:
    return _por_fluxo.get(conversa.fluxo or "", PADRAO)


def argumentos(conversa) -> list:
    """O banco que vale para a conversa."""
    v = de(conversa)
    return [a for a in nucleo.argumentos() if v.argumento_vale(conversa, a)]
