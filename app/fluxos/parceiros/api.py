"""O fluxo de parceiros (`regras/fluxos/parceiros/`, decisão 38): um fluxo próprio com a venda da
terapia. Aqui ficam o reconhecimento do parceiro, o vínculo, quem não tem direito, só terapia e
seguir sem o benefício; as outras etapas são as da terapia, chamadas como estão, e o que muda
nelas entra pelos pontos de extensão (`variante.py`). Estado em `conversa.estado["parceiros"]`:
o parceiro (a ficha), o modelo de pagamento, a declaração de vínculo e a nota do NPS.

Interruptor `parceiros_no_ar` (painel): desligado, só o simulador e os números de teste entram
aqui; qualquer outro telefone vai para a coordenadora, como quando o fluxo não estava pronto."""

from datetime import time

from sqlalchemy import select
from sqlalchemy.ext.asyncio import async_object_session

from app.fluxos import ficha
from app.fluxos.parceiros import fichas
from app.fluxos.parceiros.variante import TIPOS_A_MAIS, VarianteParceiros, de, ficha_da
from app.fluxos.terapia import estado, horario, pagamento, venda
from app.fluxos.terapia import ferramentas as f
from app.fluxos.terapia import variante as pontos
from app.fluxos.terapia.api import Terapia
from app.nucleo import api as nucleo

VOZ = "parceiros/voz-de-parceiros"
VOZ_DA_TERAPIA = "terapia/voz-da-terapia"
RECONHECIMENTO = "parceiros/reconhecimento-e-vinculo"
BLOCO_DAS_OBJECOES = "parceiros/objecoes-bloco-de-parceiros"
PROMPTS = (VOZ, RECONHECIMENTO, BLOCO_DAS_OBJECOES)
VINCULO = "parceiros.vinculo"
SEM_VINCULO = "parceiros.sem_vinculo"
ETAPA_DO_VINCULO = "vinculo"
DA_ESCOLHA = ("apresentacao", "decisao", "objecoes")
# Achado 6: os Fatos que desmentem o benefício (mensalidade, sem sessão gratuita, cobrança que
# para, horário depois do pagamento) e as partes dos prompts da terapia que não valem aqui.
FORA_DO_PROMPT = {"fatos": {24, 25, 29, 32}, VOZ_DA_TERAPIA: ["A frase do trabalho"],
                  "terapia/pagamento-dados-horario": ["Pagamento"]}
# Ferramentas e botões da terapia que não existem para parceiros (5.2 e bloco das objeções).
FERRAMENTAS_FORA = {"pitch_do_valor", "fechar_pitch", "indicar_fora", "indicar_faculdades",
                    "enviar_mensagem_preco", "registrar_pagador", "conferir_pagamento",
                    "enviar_segunda_via", "trocar_forma_pagamento", "presencial"}
BOTOES_FORA = {"Clínica Allos", "Clínica-escola", "Opções fora da Allos", "Quero outras opções",
               "Me relembra", "Quero ver as opções"}
QUERO_COMECAR = "Quero começar"
ME_CHAMA_DEPOIS = "Me chama depois"
BOTOES_DA_ESCOLHA = [QUERO_COMECAR, ME_CHAMA_DEPOIS]
BOTOES_DO_VINCULO = ["Sim, trabalho", "Não trabalho", "Quero, sim", "Agora não"]
MENSAGENS_LIDAS = 10

nucleo.usar_textos(
    *PROMPTS, VINCULO, SEM_VINCULO, "parceiros.so_terapia", "parceiros.sem_beneficio",
    "parceiros.sigilo", "parceiros.sigilo_desconto_em_folha", "parceiros.aviso_escolha",
    "parceiros.apresentacao", "parceiros.beneficio_paga_tudo",
    "parceiros.beneficio_desconto_em_folha", "parceiros.valor_paga_tudo",
    "parceiros.valor_desconto_em_folha", "parceiros.dados_abertura", "parceiros.paciente_novo",
    "parceiros.pos_sessao", "parceiros.nps", "parceiros.convite",
    "parceiros.convite_colegas_paga_tudo", "parceiros.convite_colegas_desconto_em_folha",
    "motivo.parou_na_marcacao_com_tudo_pago_pelo_parceiro_parceiros", "retomada.quando")

REGISTRAR_VINCULO = f._f(
    "registrar_vinculo", "A pessoa disse que trabalha no parceiro: registra a declaração, com as "
    "palavras dela, e a conversa segue.",
    {"declaracao": {"type": "string", "description": "as palavras dela"}}, ["declaracao"])
SEGUIR_SEM_BENEFICIO = f._f(
    "seguir_sem_beneficio", "Só com a confirmação dela: tira a pessoa da parceria; o sistema "
    "manda o texto e a escolha da terapia.")
MUDAR_CAMINHO = f._f(
    "mudar_caminho", "A pessoa procura avaliação neuropsicológica: o sistema diz que o benefício "
    "é só de terapia e leva ao fluxo da neuro.",
    {"outro_servico": {"type": "string", "enum": ["neuro"]}}, ["outro_servico"])
REGISTRAR_OBJECAO = f._f(
    "registrar_objecao", f.REGISTRAR_OBJECAO["description"],
    {**f.REGISTRAR_OBJECAO["parameters"]["properties"],
     "tipo": {"type": "string", "enum": f.TIPOS_DE_OBJECAO + TIPOS_A_MAIS}}, ["tipo"])

pontos.registrar("parceiros", VarianteParceiros())


class Parceiros:
    nome = "parceiros"

    def __init__(self) -> None:
        self.terapia = Terapia()

    def entra(self) -> str:
        return ficha.entra("parceiros")

    def pronto(self) -> bool:
        return all(nucleo.texto(p).disponivel for p in PROMPTS) and \
            nucleo.texto(VOZ_DA_TERAPIA).disponivel and bool(fichas.ativas())

    def atende(self, conversa) -> bool:
        """O interruptor `parceiros_no_ar`; desligado, só o simulador e os números de teste."""
        return bool(nucleo.valor("parceiros_no_ar") or (
            conversa.telefone and nucleo.numero_de_teste(conversa.telefone)))

    def para_a_identificacao(self, conversa) -> str | None:
        """Achado 3: a identificação recebe os parceiros ativos (só quando o fluxo atende)."""
        if not self.pronto() or not self.atende(conversa):
            return None
        return "Parceiros ativos da Allos: " + ", ".join(x.nome for x in fichas.ativas())

    def fora_do_prompt(self, conversa) -> dict:
        return FORA_DO_PROMPT

    def fora_do_ar(self, conversa) -> bool:
        """A conversa real que ficou neste fluxo a caminho da coordenadora (`mudar_fluxo` entra no
        fluxo antes de ver o interruptor): devolvida sem etapa, ela segue como antes da decisão
        38, sem prompt nem ferramenta de parceiros."""
        return not (self.pronto() and self.atende(conversa))

    # ------------------------------------------------------------ entrada, vínculo e sem direito

    async def ao_entrar(self, conversa, origem: str) -> None:
        """O parceiro pelo texto pronto do link (código), ou pelo que a identificação registrou;
        desconhecido, a coordenadora. O vínculo não é perguntado quando a ficha dispensa quem veio
        pelo link, ou quando a pessoa já disse."""
        self.terapia.preparar(conversa)
        p = de(conversa)
        ident = (conversa.estado.get("nucleo") or {}).get("identificacao") or {}
        if p.get("fora_da_parceria"):
            await nucleo.mudar_fluxo(conversa, "terapia", origem)
            return
        pelo_link = fichas.pelo_link(await self._mensagens(conversa))
        achada = pelo_link or fichas.por_nome(ident.get("parceiro")) or ficha_da(conversa)
        if achada is None:
            await nucleo.chamar_coordenadora(conversa, "outro", "veio por um parceiro que não "
                                             "está na lista dos parceiros ativos")
            return
        p.update(parceiro=achada.slug, modelo=achada.modelo, pelo_link=bool(pelo_link))
        nucleo.marcar_estado(conversa)
        await nucleo.registrar_evento(conversa, "parceiro", {"parceiro": achada.slug,
                                                             "pelo_link": bool(pelo_link)})
        await nucleo.mudar_etapa(conversa, ETAPA_DO_VINCULO)
        if not estado.para_si(estado.de(conversa)):
            await self.sem_vinculo(conversa)
            return
        if not p.get("vinculo") and pelo_link and achada.dispensa_pelo_link:
            p["vinculo"] = {"pelo_link": True, "quando": nucleo.agora().isoformat()}
        elif not p.get("vinculo") and ident.get("vinculo"):
            p["vinculo"] = {"declaracao": str(ident["vinculo"])[:300],
                            "quando": nucleo.agora().isoformat()}
        if p.get("vinculo"):
            await self.seguir(conversa)
            return
        await self.perguntar(conversa, VINCULO)

    async def _mensagens(self, conversa) -> list[str]:
        s = async_object_session(conversa)
        return list((await s.scalars(select(nucleo.Mensagem.texto).where(
            nucleo.Mensagem.conversa_id == conversa.id, nucleo.Mensagem.direcao == "entrada")
            .order_by(nucleo.Mensagem.id).limit(MENSAGENS_LIDAS))).all())

    async def perguntar(self, conversa, nome: str) -> None:
        de(conversa)["pergunta"] = nome
        nucleo.marcar_estado(conversa)
        await estado.enviar_texto_fixo(conversa, nome)

    async def registrar_vinculo(self, conversa, declaracao: str) -> dict:
        p = de(conversa)
        p["vinculo"] = {"declaracao": declaracao[:300], "quando": nucleo.agora().isoformat()}
        p.pop("pergunta", None)
        nucleo.marcar_estado(conversa)
        await nucleo.registrar_evento(conversa, "vinculo", {"parceiro": p.get("parceiro")})
        await self.seguir(conversa)
        return {"registrado": True, "instrucao": "o sistema já seguiu a conversa: não diga mais "
                "nada"}

    async def seguir(self, conversa) -> None:
        """Com o vínculo: o aviso da terapia (com o sigilo); quem já passou por ele, a
        apresentação e o benefício."""
        if estado.de(conversa).get("aviso"):
            await venda.apresentar(conversa)
        else:
            await venda.comecar(conversa)

    async def sem_vinculo(self, conversa) -> None:
        await nucleo.registrar_evento(conversa, "sem_vinculo", {"parceiro": de(conversa).get(
            "parceiro")})
        await self.perguntar(conversa, SEM_VINCULO)

    async def fora_da_parceria(self, conversa) -> None:
        """[Quero, sim] (A7): a conversa volta à identificação, que pergunta o que falta para o
        serviço que a pessoa procura e segue do jeito de sempre."""
        p = de(conversa)
        p["fora_da_parceria"] = True
        p.pop("pergunta", None)
        ident = conversa.estado.setdefault("nucleo", {}).setdefault("identificacao", {})
        for campo in ("servico", "parceiro", "vinculo"):
            ident.pop(campo, None)
        if achada := ficha_da(conversa):
            ident["sem_o_beneficio_de"] = achada.nome
        nucleo.marcar_estado(conversa)
        await nucleo.registrar_evento(conversa, "fora_da_parceria", {"parceiro": p.get(
            "parceiro")})
        await nucleo.entrar_no_fluxo(conversa, None, "parceiros")

    # ------------------------------------------------------------ a coordenadora escolhe a etapa

    def etapas(self, conversa) -> list[nucleo.Etapa]:
        """5.4 do plano (A8): as da terapia que existem aqui, mais o reconhecimento e o vínculo."""
        p = conversa.estado.get("parceiros") or {}
        t = conversa.estado.get("terapia") or {}
        if not self.pronto():
            geral = "faltam prompts ou fichas de parceiros"
        elif not self.atende(conversa):
            geral = "o fluxo de parceiros não está no ar (parceiros_no_ar) e o número não é de teste"
        else:
            geral = None
        marcado = "o horário já foi marcado" if t.get("horario") else None
        sem_parceiro = None if p.get("parceiro") else "o parceiro ainda não foi reconhecido"
        sem_vinculo = None if p.get("vinculo") else "o vínculo não foi confirmado"
        sem_dados = None if (t.get("dados") or {}).get("nome_completo") and \
            estado.idade_paciente(t) is not None else "faltam o nome completo e a idade"
        antes = geral or sem_parceiro or marcado
        return [
            nucleo.Etapa(ETAPA_DO_VINCULO, geral or marcado, True),
            nucleo.Etapa("aviso", antes, True),
            nucleo.Etapa("descoberta", antes, estado.para_si(t)),
            nucleo.Etapa("apresentacao", antes, True),
            nucleo.Etapa("decisao", antes, True),
            nucleo.Etapa("objecoes", antes, False),
            nucleo.Etapa("dados", antes or sem_vinculo, True),
            nucleo.Etapa("horario", antes or sem_vinculo or sem_dados, True),
        ]

    def prende(self, conversa) -> str | None:
        t = conversa.estado.get("terapia") or {}
        if conversa.fluxo == self.nome and t.get("horario"):
            return "o horário já foi marcado"
        return None

    async def largar_etapa(self, conversa) -> None:
        if (conversa.estado.get("parceiros") or {}).pop("pergunta", None):
            nucleo.marcar_estado(conversa)

    async def ir_para(self, conversa, etapa: str, entrando: bool) -> None:
        if etapa == ETAPA_DO_VINCULO:
            if entrando or not de(conversa).get("parceiro"):
                await self.ao_entrar(conversa, "coordenadora")
                return
            await nucleo.mudar_etapa(conversa, ETAPA_DO_VINCULO)
            await self.perguntar(conversa, VINCULO)
            return
        if entrando:
            self.terapia.preparar(conversa)
        entradas = {"aviso": venda.comecar, "descoberta": venda.comecar_descoberta,
                    "apresentacao": venda.apresentar, "decisao": venda.mostrar_decisao,
                    "objecoes": lambda c: nucleo.mudar_etapa(c, "objecoes"),
                    "dados": pagamento.pedir_dados, "horario": horario.perguntar_disponibilidade}
        await entradas[etapa](conversa)

    # ------------------------------------------------------------ o que o modelo recebe

    def prompts(self, conversa) -> list[str]:
        """Voz da terapia (sem "A frase do trabalho", `fora_do_prompt`), voz de parceiros e o
        prompt da etapa; nas objeções, mais o bloco de parceiros."""
        if self.fora_do_ar(conversa):
            return []
        if conversa.etapa in (ETAPA_DO_VINCULO, None):
            return [VOZ_DA_TERAPIA, VOZ, RECONHECIMENTO]
        base = self.terapia.prompts(conversa)
        if base[0] != VOZ_DA_TERAPIA:
            return base
        saida = [VOZ_DA_TERAPIA, VOZ, *base[1:]]
        return saida + [BLOCO_DAS_OBJECOES] if "terapia/objecoes" in base else saida

    def ferramentas(self, conversa) -> list[dict]:
        if self.fora_do_ar(conversa):
            return []
        if conversa.etapa in (ETAPA_DO_VINCULO, None):
            return [f.como_botao(BOTOES_DO_VINCULO), REGISTRAR_VINCULO, MUDAR_CAMINHO,
                    f.ENVIAR_VALORES]
        saida = []
        for x in self.terapia.ferramentas(conversa):
            if x["name"] in FERRAMENTAS_FORA:
                continue
            if x["name"] == "como_botao":
                botoes = [b for b in x["parameters"]["properties"]["botao"]["enum"]
                          if b not in BOTOES_FORA]
                if conversa.etapa in DA_ESCOLHA:
                    botoes += [b for b in BOTOES_DA_ESCOLHA if b not in botoes]
                x = f.como_botao(botoes)
            elif x["name"] == "registrar_objecao":
                x = REGISTRAR_OBJECAO
            saida.append(x)
        if conversa.modo == "venda" and conversa.etapa in DA_ESCOLHA:
            saida.append(SEGUIR_SEM_BENEFICIO)
        if conversa.modo == "venda":
            saida.append(MUDAR_CAMINHO)
        return saida

    def escolhas(self, conversa) -> tuple[list[str], str | None]:
        """Nas objeções, os argumentos que valem para parceiros e a pergunta com [Quero começar];
        no vínculo, os argumentos e os botões da pergunta pendente."""
        if self.fora_do_ar(conversa) or conversa.modo != "venda" or \
                not de(conversa).get("parceiro"):
            return [], None
        if conversa.etapa in (ETAPA_DO_VINCULO, None):
            return venda.argumentos_da_resposta(conversa), de(conversa).get("pergunta")
        if conversa.etapa in DA_ESCOLHA:
            return venda.argumentos_da_resposta(conversa), venda.botoes_da_escolha(conversa)
        return [], None

    def resumo(self, conversa) -> str:
        if self.fora_do_ar(conversa):
            return ""
        p = de(conversa)
        achada = ficha_da(conversa)
        linhas = []
        if achada:
            linhas.append(f"Parceiro: {achada.nome}")
            for campo in ("Modelo de pagamento", "A pessoa paga", "Devolução do primeiro mês",
                          "Quem tem direito", "Familiares e outras pessoas",
                          "Quem sai do parceiro"):
                if achada.campos.get(campo):
                    linhas.append(f"{campo}: {achada.campos[campo]}")
            linhas.append("Vínculo: " + ("confirmado" if p.get("vinculo") else "não confirmado"))
        if p.get("pergunta"):
            linhas.append(f"Pergunta pendente: {p['pergunta']}")
        if conversa.etapa not in (ETAPA_DO_VINCULO, None):
            linhas.append(self.terapia.resumo(conversa))
        return "\n".join(linhas)

    # ------------------------------------------------------------ botões e ferramentas

    async def ao_tocar(self, conversa, botao: str, escrito: str | None = None) -> bool:
        if self.fora_do_ar(conversa):
            return False
        p = de(conversa)
        if conversa.modo == "venda":
            if botao == "Sim, trabalho" and p.get("pergunta") == VINCULO:
                await self.registrar_vinculo(conversa, escrito or botao)
                return True
            if botao == "Não trabalho" and conversa.etapa == ETAPA_DO_VINCULO:
                await self.sem_vinculo(conversa)
                return True
            if botao == "Quero, sim" and p.get("pergunta") == SEM_VINCULO:
                await self.fora_da_parceria(conversa)
                return False
            if botao == "Agora não" and p.get("pergunta") == SEM_VINCULO:
                p.pop("pergunta", None)
                nucleo.marcar_estado(conversa)
                return False
            if botao == QUERO_COMECAR and conversa.etapa in DA_ESCOLHA:
                if not p.get("vinculo"):
                    return False
                await pagamento.pedir_dados(conversa)
                return True
            if botao == ME_CHAMA_DEPOIS:
                await nucleo.enviar_texto_fixo(conversa, "retomada.quando")
                return True
            if botao == "Vamos retomar" and conversa.etapa in DA_ESCOLHA:
                await venda.mostrar_decisao(conversa)
                return True
            if botao in BOTOES_FORA:
                return False
        return await self.terapia.ao_tocar(conversa, botao, escrito)

    async def executar(self, conversa, nome: str, args: dict) -> dict:
        if self.fora_do_ar(conversa):
            return {"erro": f"ferramenta desconhecida: {nome}"}
        if nome == "anexo":
            return {"tratado": False}
        if nome == "como_botao":
            await nucleo.registrar_evento(conversa, "botao_escrito", {"botao": args["botao"]})
            tratado = await self.ao_tocar(conversa, args["botao"], args.get("escrito"))
            return {"feito": True} if tratado else {"feito": True, "instrucao": "siga a conversa"}
        if nome == "registrar_vinculo":
            return await self.registrar_vinculo(conversa, args.get("declaracao") or "")
        if nome == "seguir_sem_beneficio":
            return await self.seguir_sem_beneficio(conversa)
        if nome == "mudar_caminho":
            await estado.enviar_texto_fixo(conversa, "parceiros.so_terapia")
            await nucleo.mudar_fluxo(conversa, args.get("outro_servico", "neuro"), "mudar_caminho")
            return {"ok": True}
        if nome == "enviar_valores":
            achada = ficha_da(conversa)
            if achada is None:
                return {"erro": "o parceiro ainda não foi reconhecido"}
            await estado.enviar_texto_fixo(conversa, f"parceiros.valor_{achada.modelo}")
            return {"enviado": True}
        return await self.terapia.executar(conversa, nome, args)

    async def seguir_sem_beneficio(self, conversa) -> dict:
        """A pessoa confirmou que quer seguir sem o benefício: `parceiros.sem_beneficio` e a
        escolha da terapia; daí em diante, a venda normal (a apresentação ela já viu, e a
        descoberta, se houve, vale)."""
        p = de(conversa)
        await estado.enviar_texto_fixo(conversa, "parceiros.sem_beneficio")
        p["sem_beneficio"] = True
        nucleo.marcar_estado(conversa)
        await nucleo.registrar_evento(conversa, "sem_beneficio", {"parceiro": p.get("parceiro")})
        await nucleo.entrar_no_fluxo(conversa, "terapia", "seguir_sem_beneficio")
        await venda.mostrar_decisao(conversa)
        return {"feito": True, "instrucao": "os textos já foram enviados: não diga mais nada"}

    # ------------------------------------------------------------ relógios

    async def tarefa(self, conversa, tipo: str, dados: dict) -> None:
        await self.terapia.tarefa(conversa, tipo, dados)

    def tarefas_diarias(self) -> list[tuple[str, time]]:
        # As da terapia já rodam pelo fluxo da terapia; a rotina do mês fica para outra entrega.
        return []

    async def rodar_tarefa_diaria(self, nome: str) -> None:
        return None

    async def ao_apagar(self, conversa_id: int) -> None:
        return None
