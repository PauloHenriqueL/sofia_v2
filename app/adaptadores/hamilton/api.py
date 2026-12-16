"""Porta do Hamilton: uma função por rota que a Sofia usa (docs/hamilton.md, 7.1 a 7.5, e
docs/asaas.md, seção 4). A Sofia nunca chama o Asaas: a cobrança passa toda por aqui."""

import base64
from dataclasses import dataclass, fields
from datetime import date, datetime
from decimal import Decimal

from app.adaptadores.hamilton.cliente import (  # noqa: F401  (erros da porta)
    Conflito,
    DadoInvalido,
    ErroHamilton,
    FalhaAsaas,
    ForaDoAr,
    NaoEncontrado,
    pedir,
)


def _montar(cls, dados: dict):
    return cls(**{f.name: dados.get(f.name) for f in fields(cls)})


def _data(texto: str | None) -> date | None:
    return date.fromisoformat(texto) if texto else None


def _data_hora(texto: str | None) -> datetime | None:
    return datetime.fromisoformat(texto) if texto else None


# ---------------------------------------------------------------- telefones (hamilton.md, 6)

def telefone_para_hamilton(telefone: str) -> str:
    """O número como o WhatsApp entrega (só dígitos, com DDI). O Hamilton normaliza o `55`; um
    número de fora só é reconhecido com `+`."""
    digitos = "".join(c for c in telefone if c.isdigit())
    return digitos if digitos.startswith("55") else f"+{digitos}"


def _com_e_sem_nono_digito(telefone: str) -> str | None:
    """O mesmo celular brasileiro com o 9 depois do DDD, ou sem ele (a busca compara exato)."""
    digitos = "".join(c for c in telefone if c.isdigit())
    if not digitos.startswith("55"):
        return None
    local = digitos[2:]
    if len(local) == 10:
        return f"55{local[:2]}9{local[2:]}"
    if len(local) == 11 and local[2] == "9":
        return f"55{local[:2]}{local[3:]}"
    return None


# ---------------------------------------------------------------- 7.1 reconhecimento

@dataclass
class FichaPaciente:
    """Só o que a Sofia usa da ficha; e-mail, endereço, nascimento e observação são descartados."""
    paciente_id: int
    nome: str
    telefone: str
    status_atendimento: str      # AGUARDANDO_INICIO | ATIVO | PAUSADO | FINALIZADO
    vlr_sessao: Decimal | None
    tipo_pagamento: str          # manual | stripe | parceria


async def buscar_pacientes(telefone: str) -> list[FichaPaciente]:
    """Fichas com esse telefone, a mais nova primeiro; tenta também com e sem o nono dígito."""
    itens = await pedir("GET", "/api/v1/pacientes/buscar/",
                        params={"telefone": telefone_para_hamilton(telefone)})
    variante = _com_e_sem_nono_digito(telefone)
    if not itens and variante:
        itens = await pedir("GET", "/api/v1/pacientes/buscar/", params={"telefone": variante})
    return [
        FichaPaciente(
            paciente_id=i["pk_paciente"],
            nome=i["nome"],
            telefone=i["telefone"],
            status_atendimento=i["status_atendimento"],
            vlr_sessao=Decimal(str(i["vlr_sessao"])) if i.get("vlr_sessao") is not None else None,
            tipo_pagamento=i["tipo_pagamento"],
        )
        for i in itens
    ]


@dataclass
class TerapeutaReconhecido:
    terapeuta_id: int
    nome: str


async def terapeuta_por_telefone(telefone: str) -> TerapeutaReconhecido | None:
    """O terapeuta ativo com esse número, ou None. Supervisor e coordenação: `contatos_equipe`."""
    numeros = [telefone_para_hamilton(telefone)]
    if variante := _com_e_sem_nono_digito(telefone):
        numeros.append(variante)
    for numero in numeros:
        r = await pedir("GET", "/api/v1/terapeutas/por-telefone/",
                        params={"telefone": numero}, ausente_e_normal=True)
        if r:
            return TerapeutaReconhecido(terapeuta_id=r["terapeuta_id"], nome=r["nome"])
    return None


# ---------------------------------------------------------------- 7.2 leituras

@dataclass
class Horario:
    dia_semana: int              # 0 = segunda … 6 = domingo
    hora_inicio: str             # "HH:MM"
    hora_fim: str


@dataclass
class HorariosTerapeuta:
    terapeuta_id: int
    primeiro_nome: str
    clinica: str
    modalidade: str
    horarios: list[Horario]


async def horarios_livres(modalidade: str | None = None,
                          clinica: str | None = None) -> list[HorariosTerapeuta]:
    """Horários semanais livres, de 1 hora, de quem pode receber paciente novo. `modalidade`:
    online | presencial (híbrido entra nos dois); `clinica`: o nome do cadastro."""
    params = {k: v for k, v in {"modalidade": modalidade, "clinica": clinica}.items() if v}
    itens = await pedir("GET", "/api/v1/sofia2/horarios-livres/", params=params)
    return [
        HorariosTerapeuta(
            terapeuta_id=i["terapeuta_id"],
            primeiro_nome=i["primeiro_nome"],
            clinica=i["clinica"],
            modalidade=i["modalidade"],
            horarios=[_montar(Horario, h) for h in i["horarios"]],
        )
        for i in itens
    ]


@dataclass
class PerfilTerapeuta:
    terapeuta_id: int
    primeiro_nome: str
    homem_mulher: str            # M | F | O
    idade: int | None
    clinica: str
    modalidade: str
    abordagem: str
    atende_presencial: bool
    prioridade: bool
    poucos_horarios: bool
    lotacao_da_troca: bool
    lotacao_trocada: str | None
    pacientes_max: int | None
    casos_atuais: int
    aceita_paciente_novo: bool
    atende_clinica_allos: bool
    novato: bool
    nao_atende: list[str]
    tags_perfil: list[str]
    tags: list[str]
    tags_apto: list[str]


async def perfis_terapeutas() -> list[PerfilTerapeuta]:
    itens = await pedir("GET", "/api/v1/sofia2/terapeutas/perfis/")
    return [_montar(PerfilTerapeuta, i) for i in itens]


@dataclass
class Contato:
    nome: str
    whatsapp: str | None         # E.164 ("+5531…"), ou None se o número cadastrado é inválido


@dataclass
class ContatosTerapeuta:
    terapeuta_id: int
    terapeuta: Contato
    supervisor: Contato | None
    coordenacao: list[Contato]


async def contatos_equipe() -> list[ContatosTerapeuta]:
    itens = await pedir("GET", "/api/v1/sofia2/terapeutas/contatos/")
    return [
        ContatosTerapeuta(
            terapeuta_id=i["terapeuta_id"],
            terapeuta=_montar(Contato, i["terapeuta"]),
            supervisor=_montar(Contato, i["supervisor"]) if i.get("supervisor") else None,
            coordenacao=[_montar(Contato, c) for c in i["coordenacao"]],
        )
        for i in itens
    ]


@dataclass
class Quebra:
    tipo: str                    # alta | desistencia | não responde | Solicitação de reencaminhamento
    momento: str
    em: date


@dataclass
class Vinculo:
    paciente_id: int
    status_atendimento: str
    terapeuta_atual: str | None  # primeiro nome; None no sentinela
    primeira_sessao_realizada: bool
    primeira_sessao_em: date | None
    houve_quebra: bool
    ultima_quebra: Quebra | None


async def vinculo(paciente_id: int) -> Vinculo:
    r = await pedir("GET", f"/api/v1/sofia2/pacientes/{paciente_id}/vinculo/")
    q = r.get("ultima_quebra")
    return Vinculo(
        paciente_id=r["paciente_id"],
        status_atendimento=r["status_atendimento"],
        terapeuta_atual=r["terapeuta_atual"],
        primeira_sessao_realizada=r["primeira_sessao_realizada"],
        primeira_sessao_em=_data(r["primeira_sessao_em"]),
        houve_quebra=r["houve_quebra"],
        ultima_quebra=Quebra(q["tipo"], q["momento"], _data(q["em"])) if q else None,
    )


# ---------------------------------------------------------------- 7.3 escritas

async def cadastrar_paciente(mensalidade: int, nome: str, telefone: str, *,
                             paciente: int | None = None,
                             dat_nascimento: date | None = None,
                             contato_apoio: str | None = None,
                             responsavel_nome: str | None = None,
                             responsavel_telefone: str | None = None,
                             captacao: int | None = None,
                             dia_vencimento: int | None = None) -> int:
    """Cria ou atualiza a ficha da mensalidade (repetir é seguro). Devolve o `paciente_id`."""
    corpo = {
        "mensalidade": mensalidade,
        "nome": nome,
        "telefone": telefone_para_hamilton(telefone),
        "paciente": paciente,
        "dat_nascimento": dat_nascimento.isoformat() if dat_nascimento else None,
        "contato_apoio": telefone_para_hamilton(contato_apoio) if contato_apoio else None,
        "responsavel_nome": responsavel_nome,
        "responsavel_telefone": (telefone_para_hamilton(responsavel_telefone)
                                 if responsavel_telefone else None),
        "captacao": captacao,
        "dia_vencimento": dia_vencimento,
    }
    r = await pedir("POST", "/api/v1/sofia2/pacientes/",
                    json={k: v for k, v in corpo.items() if v is not None})
    return r["paciente_id"]


@dataclass
class Marcacao:
    paciente_id: int
    terapeuta_id: int
    primeiro_nome: str
    dia_semana: int
    hora_inicio: str
    dat_primeira_sessao: date


async def marcar(paciente_id: int, terapeuta_id: int, dia_semana: int, hora_inicio: str,
                 dat_primeira_sessao: date | None = None) -> Marcacao:
    """Reserva o horário e grava o vínculo. `Conflito` traz a frase do Hamilton (horário tomado,
    paciente já tem terapeuta…)."""
    corpo = {"terapeuta": terapeuta_id, "dia_semana": dia_semana, "hora_inicio": hora_inicio}
    if dat_primeira_sessao:
        corpo["dat_primeira_sessao"] = dat_primeira_sessao.isoformat()
    r = await pedir("POST", f"/api/v1/sofia2/pacientes/{paciente_id}/marcacao/", json=corpo)
    return Marcacao(
        paciente_id=r["paciente_id"],
        terapeuta_id=r["terapeuta_id"],
        primeiro_nome=r["primeiro_nome"],
        dia_semana=r["dia_semana"],
        hora_inicio=r["hora_inicio"],
        dat_primeira_sessao=_data(r["dat_primeira_sessao"]),
    )


async def registrar_primeira_sessao(paciente_id: int, quando: datetime) -> datetime:
    """Data e hora combinadas pelo terapeuta (`quando` com fuso). Devolve o que ficou gravado."""
    r = await pedir("POST", f"/api/v1/sofia2/pacientes/{paciente_id}/primeira-sessao/",
                    json={"dat_primeira_sessao": quando.isoformat()})
    return _data_hora(r["dat_primeira_sessao"])


@dataclass
class Troca:
    terapeuta_anterior: int
    primeira_sessao_realizada: bool


async def pedir_troca(paciente_id: int) -> Troca:
    r = await pedir("POST", f"/api/v1/sofia2/pacientes/{paciente_id}/troca/", json={})
    return _montar(Troca, r)


async def desistir_troca(paciente_id: int) -> None:
    await pedir("DELETE", f"/api/v1/sofia2/pacientes/{paciente_id}/troca/")


@dataclass
class Pendencia:
    pendencia_id: int
    chave: str
    tipo: str
    descricao: str
    quem: str                    # terapeuta | supervisor | coordenacao | encarregado_dados
    terapeuta_id: int | None
    paciente_id: int | None
    prazo: datetime
    aberta: bool
    fechada_em: datetime | None
    resolucao: str
    ja_estava_fechada: bool | None = None   # só no fechamento


def _pendencia(r: dict) -> Pendencia:
    p = _montar(Pendencia, r)
    p.prazo = _data_hora(r["prazo"])
    p.fechada_em = _data_hora(r["fechada_em"])
    return p


async def abrir_pendencia(chave: str, tipo: str, descricao: str, quem: str, prazo: datetime, *,
                          terapeuta: int | None = None,
                          paciente: int | None = None) -> Pendencia:
    """Abre (ou devolve, sem mudar nada, a que já existe com essa `chave`). `terapeuta` é
    obrigatório quando `quem` é terapeuta ou supervisor."""
    corpo = {"chave": chave, "tipo": tipo, "descricao": descricao, "quem": quem,
             "dat_prazo": prazo.isoformat()}
    if terapeuta is not None:
        corpo["terapeuta"] = terapeuta
    if paciente is not None:
        corpo["paciente"] = paciente
    return _pendencia(await pedir("POST", "/api/v1/sofia2/pendencias/", json=corpo))


async def fechar_pendencia(pendencia_id: int, resolucao: str) -> Pendencia:
    r = await pedir("POST", f"/api/v1/sofia2/pendencias/{pendencia_id}/fechar/",
                    json={"resolucao": resolucao})
    return _pendencia(r)


async def liberar_pendencia(pendencia_id: int) -> None:
    """[Não posso atender]: o paciente volta ao sentinela e as pendências do terapeuta fecham."""
    await pedir("POST", f"/api/v1/sofia2/pendencias/{pendencia_id}/liberar/", json={})


# ---------------------------------------------------------------- 7.4 cobrança (asaas.md, 4)

@dataclass
class Entrega:
    """O que mandar à pessoa. Pix Automático: copia-e-cola e QR; cartão: link; Pix mês a mês:
    os três."""
    mensalidade: int
    forma: str                   # pix_automatico | cartao | pix_mes
    situacao: str                # aguardando | ativa | recusada | cancelar | encerrada
    pix_copia_e_cola: str | None
    pix_imagem: bytes | None     # PNG
    link: str | None


def _entrega(r: dict) -> Entrega:
    return Entrega(
        mensalidade=r["mensalidade"],
        forma=r["forma"],
        situacao=r["situacao"],
        pix_copia_e_cola=r.get("pix_copia_e_cola") or None,
        pix_imagem=base64.b64decode(r["pix_imagem"]) if r.get("pix_imagem") else None,
        link=r.get("link") or None,
    )


async def criar_mensalidade(conversa: str, pagador_nome: str, pagador_cpf: str, forma: str,
                            clinica: str, faixa: str, valor: Decimal, *,
                            paciente: int | None = None) -> Entrega:
    """Cria a mensalidade (ou devolve a entrega da igual que aguarda). `clinica`: escola | allos;
    `faixa`: cheia | 200 | 150. Valor fora da lista: `DadoInvalido`; Asaas: `FalhaAsaas`."""
    corpo = {
        "conversa": conversa,
        "pagador": {"nome": pagador_nome, "cpf": "".join(c for c in pagador_cpf if c.isdigit())},
        "forma": forma,
        "clinica": clinica,
        "faixa": faixa,
        "valor": f"{valor:.2f}",
        "paciente": paciente,
    }
    return _entrega(await pedir("POST", "/api/v1/cobranca/mensalidades/", json=corpo))


@dataclass
class SituacaoMensalidade:
    mensalidade: int
    forma: str
    situacao: str
    pago: bool


async def situacao_mensalidade(mensalidade: int) -> SituacaoMensalidade:
    """`pago` é o que a Sofia usa para conferir o pagamento."""
    r = await pedir("GET", f"/api/v1/cobranca/mensalidades/{mensalidade}/")
    return _montar(SituacaoMensalidade, r)


@dataclass
class CobrancaCiclo:
    link: str | None
    vencimento: date
    pago: bool


@dataclass
class MensalidadePaciente:
    mensalidade: int
    forma: str
    clinica: str
    faixa: str
    valor: Decimal
    dia_vencimento: int | None
    cobranca: CobrancaCiclo | None


async def mensalidade_do_paciente(paciente_id: int) -> MensalidadePaciente:
    """A mensalidade em vigor (segunda via, valor e dia do vencimento). Sem ela: `NaoEncontrado`."""
    r = await pedir("GET", f"/api/v1/cobranca/pacientes/{paciente_id}/mensalidade/")
    c = r.get("cobranca")
    return MensalidadePaciente(
        mensalidade=r["mensalidade"],
        forma=r["forma"],
        clinica=r["clinica"],
        faixa=r["faixa"],
        valor=Decimal(str(r["valor"])),
        dia_vencimento=r.get("dia_vencimento"),
        cobranca=CobrancaCiclo(c.get("link"), _data(c["vencimento"]), c["pago"]) if c else None,
    )


async def trocar_forma(paciente_id: int, forma: str) -> Entrega:
    """Troca a forma de pagar; a mesma forma devolve a entrega dela (o copia-e-cola do Pix do mês
    sai assim)."""
    r = await pedir("POST", f"/api/v1/cobranca/pacientes/{paciente_id}/forma/",
                    json={"forma": forma})
    return _entrega(r)


@dataclass
class CobrancaEmAberto:
    cobranca: str                # id no Asaas; vai na chave `mensalidade_em_aberto:<cobranca>`
    forma: str
    vencimento: date
    link: str | None
    conversa: str
    paciente_id: int
    paciente: str
    terapeuta_id: int | None     # None no sentinela


async def cobrancas_em_aberto() -> list[CobrancaEmAberto]:
    itens = await pedir("GET", "/api/v1/cobranca/cobrancas/em-aberto/")
    resultado = []
    for i in itens:
        c = _montar(CobrancaEmAberto, i)
        c.vencimento = _data(i["vencimento"])
        resultado.append(c)
    return resultado


async def tarefa_pix_automatico() -> int:
    """Uma vez por dia: o Hamilton cria as cobranças do Pix Automático. Devolve quantas criou."""
    r = await pedir("POST", "/api/v1/cobranca/tarefas/pix-automatico/", json={})
    return r["criadas"]


# ---------------------------------------------------------------- 7.5 cadastros de apoio

@dataclass
class Captacao:
    captacao_id: int
    nome: str
    ativa: bool
    parceria: bool
    vlr_sessao: Decimal | None


async def captacoes() -> list[Captacao]:
    itens = await pedir("GET", "/api/v1/captacoes/")
    return [
        Captacao(
            captacao_id=i["pk_captacao"],
            nome=i["nome"],
            ativa=i["is_active"],
            parceria=i["is_parceria"],
            vlr_sessao=Decimal(str(i["vlr_sessao"])) if i.get("vlr_sessao") is not None else None,
        )
        for i in itens
    ]


@dataclass
class Abordagem:
    abordagem_id: int
    nome: str


async def abordagens() -> list[Abordagem]:
    itens = await pedir("GET", "/api/v1/abordagens/")
    return [Abordagem(abordagem_id=i["pk_abordagem"], nome=i["abordagem"]) for i in itens]
