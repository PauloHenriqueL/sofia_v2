"""O fluxo da neuro (`regras/fluxos/neuro/`): uma conversa só, pelo prompt que a equipe escreve.
Sem o prompt, `pronto()` é falso e o núcleo passa a conversa para a coordenadora (decisão 24);
com o prompt salvo no painel, o fluxo funciona sem mudar o código."""

from datetime import time

from app.fluxos import ficha
from app.nucleo import api as nucleo

PROMPT = "neuro/neuro"
REGISTRAR_CONVITE = {
    "name": "registrar_convite",
    "description": "Registra o convite para o encontro de apresentação e a resposta da pessoa.",
    "parameters": {"type": "object", "properties": {
        "situacao": {"type": "string", "enum": ["feito", "aceitou", "adiou", "recusou"]}},
        "required": ["situacao"]}}
ENVIAR_VALORES = {
    "name": "enviar_valores", "description": "Envia o texto pronto com o valor da avaliação.",
    "parameters": {"type": "object", "properties": {}, "required": []}}


class Neuro:
    nome = "neuro"

    def entra(self) -> str:
        return ficha.entra("neuro")

    def pronto(self) -> bool:
        return nucleo.texto(PROMPT).disponivel

    async def ao_entrar(self, conversa, origem: str) -> None:
        await nucleo.mudar_etapa(conversa, "neuro")

    def prompts(self, conversa) -> list[str]:
        return [PROMPT]

    def ferramentas(self, conversa) -> list[dict]:
        return [REGISTRAR_CONVITE, ENVIAR_VALORES]

    def escolhas(self, conversa) -> tuple[list[str], str | None]:
        return [], None

    async def executar(self, conversa, nome: str, args: dict) -> dict:
        if nome == "enviar_valores":
            await nucleo.enviar_texto_fixo(conversa, "neuro.valor")
            return {"enviado": True}
        if nome == "registrar_convite":
            conversa.estado.setdefault("neuro", {})["convite"] = args["situacao"]
            nucleo.marcar_estado(conversa)
            await nucleo.registrar_evento(conversa, "convite", {"situacao": args["situacao"]})
            if args["situacao"] == "aceitou":
                await nucleo.chamar_coordenadora(conversa, "neuro_reuniao")
            return {"registrado": True}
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
        return [nucleo.Etapa("neuro", None if self.pronto() else
                             "a equipe ainda não escreveu o prompt deste fluxo", False)]

    def prende(self, conversa) -> str | None:
        return None

    async def largar_etapa(self, conversa) -> None:
        return None

    async def ir_para(self, conversa, etapa: str, entrando: bool) -> None:
        await nucleo.mudar_etapa(conversa, etapa)

    def resumo(self, conversa) -> str:
        convite = (conversa.estado.get("neuro") or {}).get("convite")
        return f"Convite para o encontro: {convite or 'ainda não feito'}"
