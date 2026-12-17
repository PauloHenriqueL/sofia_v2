"""O fluxo de parceiros (`regras/fluxos/parceiros/`), como o da neuro (decisão 24): sem o prompt,
`pronto()` é falso e o núcleo passa a conversa para a coordenadora; com o prompt salvo no painel,
o fluxo funciona sem mudar o código."""

from datetime import time

from app.fluxos import ficha
from app.nucleo import api as nucleo

PROMPT = "parceiros/parceiros"
VOZ = "parceiros/voz-de-parceiros"


class Parceiros:
    nome = "parceiros"

    def entra(self) -> str:
        return ficha.entra("parceiros")

    def pronto(self) -> bool:
        return nucleo.texto(PROMPT).disponivel

    async def ao_entrar(self, conversa, origem: str) -> None:
        await nucleo.mudar_etapa(conversa, "parceiros")

    def prompts(self, conversa) -> list[str]:
        return [p for p in (VOZ, PROMPT) if nucleo.texto(p).disponivel]

    def ferramentas(self, conversa) -> list[dict]:
        return []

    def escolhas(self, conversa) -> tuple[list[str], str | None]:
        return [], None

    async def executar(self, conversa, nome: str, args: dict) -> dict:
        return {"erro": f"ferramenta desconhecida: {nome}"}

    async def ao_tocar(self, conversa, botao: str) -> bool:
        return False

    async def tarefa(self, conversa, tipo: str, dados: dict) -> None:
        return None

    def tarefas_diarias(self) -> list[tuple[str, time]]:
        return []

    async def rodar_tarefa_diaria(self, nome: str) -> None:
        return None

    async def ao_apagar(self, conversa_id: int) -> None:
        return None

    def etapas(self, conversa) -> list[nucleo.Etapa]:
        return [nucleo.Etapa("parceiros", None if self.pronto() else
                             "a equipe ainda não escreveu o prompt deste fluxo", False)]

    def prende(self, conversa) -> str | None:
        return None

    async def largar_etapa(self, conversa) -> None:
        return None

    async def ir_para(self, conversa, etapa: str, entrando: bool) -> None:
        await nucleo.mudar_etapa(conversa, etapa)

    def resumo(self, conversa) -> str:
        return ""
