"""Os avisos à equipe que esperam um toque, e o quadro de quem é da equipe: as pendências
abertas e os pedidos de férias, guardados no estado da conversa dela para o resumo, que é
síncrono e não consulta o banco."""

from sqlalchemy import select

from app.db import sessao
from app.fluxos.terapia.modelos import AvisoEquipe, PedidoFerias
from app.nucleo import api as nucleo


def digitos(telefone: str) -> str:
    return "".join(c for c in telefone if c.isdigit())


async def quadro(telefone: str) -> dict:
    async with sessao() as s:
        avisos = (await s.scalars(select(AvisoEquipe).where(
            AvisoEquipe.telefone == digitos(telefone), AvisoEquipe.aberto.is_(True))
            .order_by(AvisoEquipe.criado_em))).all()
        pedidos = (await s.scalars(select(PedidoFerias).where(
            PedidoFerias.telefone == digitos(telefone)).order_by(PedidoFerias.criado_em))).all()
    return {"pendencias": [{"tipo": a.tipo, "paciente": a.dados.get("paciente_nome"),
                            "quando": a.dados.get("quando")} for a in avisos],
            "ferias": [{"inicio": p.inicio.isoformat(), "fim": p.fim.isoformat(),
                        "situacao": p.situacao, "parecer": p.parecer} for p in pedidos]}


async def atualizar(telefone: str, conversa=None) -> None:
    """Na conversa que está aberta (quem escreve), direto nela; senão, pela porta do núcleo, que
    cria a conversa se ainda não existe: o quadro já está lá na primeira mensagem."""
    novo = await quadro(telefone)
    if conversa is not None and digitos(conversa.telefone) == digitos(telefone):
        conversa.estado["terapia_equipe"] = novo
        nucleo.marcar_estado(conversa)
        return
    async with nucleo.com_conversa(telefone) as alvo:
        alvo.estado["terapia_equipe"] = novo
        nucleo.marcar_estado(alvo)


async def guardar(conversa_atual=None, **campos) -> None:
    async with sessao() as s:
        s.add(AvisoEquipe(**campos))
        await s.commit()
    await atualizar(campos["telefone"], conversa_atual)


async def fechar(chave: str, conversa_atual=None) -> None:
    async with sessao() as s:
        avisos = (await s.scalars(select(AvisoEquipe).where(AvisoEquipe.chave == chave))).all()
        for a in avisos:
            a.aberto = False
        await s.commit()
    for telefone in {a.telefone for a in avisos}:
        await atualizar(telefone, conversa_atual)


def resumo(conversa) -> str:
    q = conversa.estado.get("terapia_equipe") or {}
    linhas = ["Pendências abertas para quem escreve:"]
    linhas += [f"- {p['tipo']}: {p['paciente'] or 'paciente'}"
               + (f", sessão de {p['quando'][:16].replace('T', ' ')}" if p.get("quando") else "")
               for p in q.get("pendencias", [])] or ["- nenhuma"]
    linhas.append("Pedidos de férias:")
    linhas += [f"- de {f['inicio']} a {f['fim']}: {f['situacao']}"
               + (f" ({f['parecer']})" if f.get("parecer") else "")
               for f in q.get("ferias", [])] or ["- nenhum"]
    return "\n".join(linhas)
