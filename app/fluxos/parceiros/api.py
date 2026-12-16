"""O fluxo de parceiros (`regras/fluxos/parceiros/`) fica para depois (decisão 32, D-004): sem o
prompt, `pronto()` é falso, e o núcleo passa a conversa para a coordenadora."""

from datetime import time

from app.fluxos import ficha
from app.nucleo import api as nucleo

PROMPT = "parceiros/parceiros"


class Parceiros:
    nome = "parceiros"

    def entra(self) -> str:
        return ficha.entra("parceiros")

    def pronto(self) -> bool:
        return nucleo.texto(PROMPT).disponivel

    async def ao_entrar(self, conversa, origem: str) -> None:
        await nucleo.chamar_coordenadora(conversa, "outro", "chegou pelo fluxo de parceiros, que "
                                         "a Sofia ainda não conduz")

    def prompts(self, conversa) -> list[str]:
        return ["parceiros/voz-de-parceiros", PROMPT]

    def ferramentas(self, conversa) -> list[dict]:
        return []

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

    def resumo(self, conversa) -> str:
        return ""
