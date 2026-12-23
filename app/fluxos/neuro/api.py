"""O fluxo da neuro (`regras/fluxos/neuro/`): uma conversa só, pelo prompt, até a coordenadora da
neuro. Estado em `conversa.estado["neuro"]`: o convite e, em `avaliado`, quem vai fazer a avaliação.

Interruptor `neuro_no_ar` (painel): desligado, só o simulador e os números de teste entram aqui;
qualquer outro telefone vai para a coordenadora da clínica."""

from datetime import time

from app.adaptadores.whatsapp import api as whatsapp
from app.fluxos import ficha
from app.nucleo import api as nucleo

PROMPT = "neuro/neuro"
REGISTRAR_CONVITE = {
    "name": "registrar_convite",
    "description": "Registra o convite para o encontro de apresentação e a resposta da pessoa. Com "
                   "`aceitou` ou `voltou`, o nome e a idade de quem vai fazer a avaliação, o "
                   "sistema manda a `fala` e chama a coordenadora da neuropsicologia.",
    "parameters": {"type": "object", "properties": {
        "situacao": {"type": "string", "enum": ["feito", "aceitou", "adiou", "recusou", "voltou"],
                     "description": "voltou: depois de adiar ou recusar, a pessoa perguntou de "
                                    "novo o próximo passo"},
        "para_quem": {"type": "string", "enum": ["si", "outra_pessoa"],
                      "description": "quem vai fazer a avaliação; se ela não disse, si"},
        "nome": {"type": "string", "description": "o nome de quem vai fazer a avaliação, se já "
                                                  "foi dito"},
        "nome_de_quem_escreve": {"type": "string", "description":
                                 "só em outra_pessoa: o nome de quem está na conversa com você (a "
                                 "mãe, o pai), se ela disse o próprio; nunca o de quem vai fazer a "
                                 "avaliação"},
        "idade": {"type": "integer", "description": "a idade de quem vai fazer a avaliação, em "
                                                    "anos, se já foi dita"},
        "fala": {"type": "string", "description": "em aceitou e voltou, a sua mensagem à pessoa: "
                                                  "que você vai chamar a coordenadora"}},
        "required": ["situacao", "para_quem"]}}
CHAMAM_A_COORDENADORA = {"aceitou": "neuro_reuniao", "voltou": "neuro_voltou"}  # o motivo
ENVIAR_VALORES = {
    "name": "enviar_valores", "description": "Envia o texto pronto com o valor da avaliação.",
    "parameters": {"type": "object", "properties": {}, "required": []}}

nucleo.usar_textos(PROMPT, *(f"motivo.{m}" for m in CHAMAM_A_COORDENADORA.values()))


def _avaliado(conversa) -> dict:
    """Quem vai fazer a avaliação, pelo que a pessoa disse aqui e na identificação."""
    ident = (conversa.estado.get("nucleo") or {}).get("identificacao") or {}
    dito = (conversa.estado.get("neuro") or {}).get("avaliado") or {}
    da_ident = ident.get("para_quem") or "si"
    para_quem = dito.get("para_quem") or da_ident
    if para_quem != da_ident:
        ident = {}
    return {"para_quem": para_quem,
            "nome": conversa.nome if para_quem == "si"
            else (dito.get("nome") or ident.get("nome_paciente")),
            "idade": dito.get("idade") or ident.get("idade"),
            "relacao": ident.get("paciente")}


def _quem(conversa, avaliado: dict) -> str:
    """O marcador `quem` do chamado: "Maria (34 anos)" ou "Joana (para Pedro, 9 anos)"."""
    idade = f"{avaliado['idade']} {'ano' if avaliado['idade'] == 1 else 'anos'}"
    if avaliado["para_quem"] == "si":
        return f"{avaliado['nome']} ({idade})"
    escreve = conversa.nome or conversa.nome_perfil or conversa.telefone
    return f"{escreve} (para {avaliado['nome']}, {idade})"


class Neuro:
    nome = "neuro"

    def entra(self) -> str:
        return ficha.entra("neuro")

    def pronto(self) -> bool:
        return nucleo.texto(PROMPT).disponivel

    def atende(self, conversa) -> bool:
        return bool(nucleo.valor("neuro_no_ar") or nucleo.numero_de_teste(conversa.telefone))

    def fora_do_ar(self, conversa) -> bool:
        """A conversa real que ficou neste fluxo a caminho da coordenadora: devolvida, ela segue
        sem prompt nem ferramenta da neuro."""
        return not (self.pronto() and self.atende(conversa))

    async def ao_entrar(self, conversa, origem: str) -> None:
        await nucleo.mudar_etapa(conversa, "neuro")

    def prompts(self, conversa) -> list[str]:
        return [] if self.fora_do_ar(conversa) else [PROMPT]

    def ferramentas(self, conversa) -> list[dict]:
        return [] if self.fora_do_ar(conversa) else [REGISTRAR_CONVITE, ENVIAR_VALORES]

    def escolhas(self, conversa) -> tuple[list[str], str | None]:
        return [], None

    async def executar(self, conversa, nome: str, args: dict) -> dict:
        if nome == "enviar_valores":
            await nucleo.enviar_texto_fixo(conversa, "neuro.valor")
            return {"enviado": True}
        if nome == "registrar_convite":
            return await self.registrar_convite(conversa, args)
        return {"erro": f"ferramenta desconhecida: {nome}"}

    async def registrar_convite(self, conversa, args: dict) -> dict:
        """Para chamar a coordenadora, faltando o nome ou a idade, devolve o que falta; com tudo, a
        `fala` sai antes do chamado, que cala a Sofia."""
        n = conversa.estado.setdefault("neuro", {})
        situacao = args["situacao"]
        if n.get("convite") != situacao:
            n["convite"] = situacao
            await nucleo.registrar_evento(conversa, "convite", {"situacao": situacao})
        if (n.get("avaliado") or {}).get("para_quem") != args["para_quem"]:
            n["avaliado"] = {"para_quem": args["para_quem"]}
        if args.get("idade"):
            n["avaliado"]["idade"] = args["idade"]
        if nome := (args.get("nome") or "").strip()[:120]:
            if args["para_quem"] == "si":
                conversa.nome = nome
            else:
                n["avaliado"]["nome"] = nome
        if args["para_quem"] == "outra_pessoa" and not conversa.nome:
            conversa.nome = (args.get("nome_de_quem_escreve") or "").strip()[:120] or None
        nucleo.marcar_estado(conversa)
        if situacao not in CHAMAM_A_COORDENADORA:
            return {"registrado": True}
        dados = {**_avaliado(conversa), "fala": args.get("fala")}
        if falta := [campo for campo in ("nome", "idade", "fala") if not dados[campo]]:
            return {"registrado": True, "falta": falta, "instrucao": "a coordenadora ainda não foi "
                    "chamada: pergunte o nome ou a idade que falta e, com tudo, use a ferramenta "
                    "de novo, com a fala"}
        await nucleo.enviar_fala(conversa, dados["fala"])
        await nucleo.chamar_coordenadora(
            conversa, CHAMAM_A_COORDENADORA[situacao],
            marcadores={"quem": _quem(conversa, dados)},
            destinatario=whatsapp.COORDENADORA_NEURO_NO_SIMULADOR
            if whatsapp.simulado(conversa.telefone) else nucleo.valor("contato_coordenadora_neuro"))
        return {"registrado": True}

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
        impedimento = None
        if not self.pronto():
            impedimento = "o prompt deste fluxo não está escrito"
        elif not self.atende(conversa):
            impedimento = "o fluxo da neuro não está no ar (neuro_no_ar) e o número não é de teste"
        return [nucleo.Etapa("neuro", impedimento, False)]

    def prende(self, conversa) -> str | None:
        return None

    async def largar_etapa(self, conversa) -> None:
        return None

    async def ir_para(self, conversa, etapa: str, entrando: bool) -> None:
        await nucleo.mudar_etapa(conversa, etapa)

    def resumo(self, conversa) -> str:
        if self.fora_do_ar(conversa):
            return ""
        convite = (conversa.estado.get("neuro") or {}).get("convite")
        a = _avaliado(conversa)
        quem = "quem escreve" if a["para_quem"] == "si" else a["relacao"] or "outra pessoa"
        return (f"Convite para o encontro: {convite or 'ainda não feito'}\n"
                f"Quem vai fazer a avaliação: {quem}; nome: {a['nome'] or 'ainda não disse'}; "
                f"idade: {a['idade'] or 'ainda não disse'}")
