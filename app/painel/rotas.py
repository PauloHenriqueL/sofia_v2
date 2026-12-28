import random
import secrets
from datetime import datetime, timedelta
from pathlib import Path
from urllib.parse import urlsplit

from fastapi import APIRouter, Depends, Form, HTTPException, Query, Request
from fastapi.responses import FileResponse, HTMLResponse, RedirectResponse
from fastapi.staticfiles import StaticFiles
from fastapi.templating import Jinja2Templates
from sqlalchemy import select
from sqlalchemy.exc import IntegrityError

from app.adaptadores.whatsapp import api as whatsapp
from app.config import config
from app.db import sessao
from app.nucleo import api as nucleo
from app.painel import rotulos
from app.painel.autenticacao import (COOKIE, DURACAO, administrador, autenticar, cookie_da_sessao,
                                     gerar_hash, usuario_atual)
from app.painel.modelos import PAPEIS, Acesso, InscricaoPush, Usuario

PASTA = Path(__file__).parent
RAIZ = PASTA.parents[1]
DESENVOLVIMENTO = config.environment == "development"



async def _mesma_origem(request: Request) -> None:
    """Contra CSRF, além do cookie SameSite=Lax: POST vindo de outro site é recusado."""
    origem = request.headers.get("origin")
    if request.method == "POST" and origem and urlsplit(origem).netloc != request.url.netloc:
        raise HTTPException(403, "Origem não confere.")


router = APIRouter(dependencies=[Depends(_mesma_origem)])
router.mount("/painel/static", StaticFiles(directory=PASTA / "static"), name="painel_static")
modelos = Jinja2Templates(directory=PASTA / "templates")
modelos.env.filters.update(rotulos.FILTROS)
modelos.env.globals.update(
    papeis=PAPEIS, modos=rotulos.MODOS, motivos=rotulos.MOTIVOS, quem=rotulos.QUEM,
    tipos=rotulos.TIPOS_MENSAGEM, tipos_texto=rotulos.TIPOS_TEXTO, simulador=DESENVOLVIMENTO,
    equipe_simulador=whatsapp.EQUIPE_NO_SIMULADOR, atalhos=nucleo.atalhos,
    vapid_publica=config.push_vapid_publica, prompt_da_fala=rotulos.prompt_da_fala,
    duvida_aberta=rotulos.duvida_aberta,
)


async def _nomes() -> dict[str, str]:
    async with sessao() as s:
        return dict((await s.execute(select(Usuario.login, Usuario.nome))).all())


async def pagina(request: Request, modelo: str, usuario: Usuario, secao: str, **contexto) -> HTMLResponse:
    abertas = await nucleo.listar_pendencias({"aberta": True})
    return modelos.TemplateResponse(request, modelo, {
        "usuario": usuario, "secao": secao, "pendencias_abertas": len(abertas),
        "nomes": await _nomes(), "agora": nucleo.agora(), **contexto,
    })


def _ir(url: str) -> RedirectResponse:
    return RedirectResponse(url, status_code=303)


# ---------------------------------------------------------------- entrada

@router.get("/painel")
async def inicio():
    return _ir("/painel/conversas")


@router.get("/painel/entrar")
async def entrar(request: Request):
    return modelos.TemplateResponse(request, "entrar.html", {})


@router.post("/painel/entrar")
async def entrar_enviar(request: Request, login: str = Form(), senha: str = Form()):
    usuario = await autenticar(login.strip(), senha)
    if not usuario:
        return modelos.TemplateResponse(
            request, "entrar.html", {"erro": "Login ou senha não conferem.", "login": login}, status_code=401)
    resposta = _ir("/painel/conversas")
    resposta.set_cookie(COOKIE, cookie_da_sessao(usuario), max_age=DURACAO, httponly=True,
                        samesite="lax", secure=not DESENVOLVIMENTO, path="/")
    return resposta


@router.post("/painel/sair")
async def sair():
    resposta = _ir("/painel/entrar")
    resposta.delete_cookie(COOKIE, path="/")
    return resposta


# ---------------------------------------------------------------- conversas

@router.get("/painel/conversas")
async def conversas(request: Request, busca: str = "", filtro: str = "",
                    usuario: Usuario = Depends(usuario_atual)):
    filtro_nucleo = {"busca": busca.strip() or None,
                     "modo": filtro if filtro in rotulos.MODOS else None,
                     "com_coordenadora": True if filtro == "coordenadora" else None}
    lista = await nucleo.listar_conversas(filtro_nucleo)
    destaque = sorted((c for c in lista if c.com_coordenadora),
                      key=lambda c: (c.motivo_coordenadora != "crise", -_instante(c.coordenadora_desde)))
    demais = [c for c in lista if not c.com_coordenadora]
    return await pagina(request, "conversas.html", usuario, "conversas",
                        busca=busca, filtro=filtro, destaque=destaque, demais=demais)


def _instante(momento: datetime | None) -> float:
    return momento.timestamp() if momento else 0


MOTIVO_VALE = timedelta(hours=2)


async def _obter(conversa_id: int):
    achada = await nucleo.obter_conversa(conversa_id)
    if not achada:
        raise HTTPException(404, "Conversa não encontrada.")
    return achada


async def _liberada(usuario: Usuario, conversa) -> bool:
    if usuario.papel != "equipe" or conversa.assumida_por == usuario.login:
        return True
    async with sessao() as s:
        return bool(await s.scalar(select(Acesso.id).where(
            Acesso.usuario_id == usuario.id, Acesso.conversa_id == conversa.id, Acesso.motivo.is_not(None),
            Acesso.quando > nucleo.agora() - MOTIVO_VALE)))


async def _liberada_ou_403(conversa_id: int, usuario: Usuario) -> None:
    conversa, _ = await _obter(conversa_id)
    if not await _liberada(usuario, conversa):
        raise HTTPException(403, "Abra a conversa com um motivo antes.")


async def _abrir(request: Request, conversa_id: int, usuario: Usuario, motivo: str | None,
                 erro: str | None = None, digitado: dict[int, str] | None = None):
    """Abre a conversa e registra o acesso (LGPD, Q16). Quem é da equipe precisa de um motivo, dado
    agora ou nas últimas duas horas. `erro` e `digitado` (pelo id da pendência): a resposta a uma
    dúvida que não saiu."""
    conversa, mensagens = await _obter(conversa_id)
    if not motivo and not await _liberada(usuario, conversa):
        return await pagina(request, "motivo.html", usuario, "conversas", conversa_id=conversa_id)
    async with sessao() as s:
        s.add(Acesso(usuario_id=usuario.id, conversa_id=conversa_id, motivo=motivo))
        await s.commit()
    pendencias = await nucleo.listar_pendencias({"aberta": True, "conversa_id": conversa_id})
    janela = rotulos.JANELA_FECHADA.get(request.query_params.get("janela_fechada", ""))
    trocada = rotulos.etapa_trocada(conversa) if request.query_params.get("etapa_trocada") else None
    aviso = ("erro", erro or janela) if erro or janela else ("ok", trocada) if trocada else None
    return await pagina(request, "conversa.html", usuario, "conversas", conversa=conversa,
                        aviso=aviso, mensagens=mensagens, pendencias=pendencias, digitado=digitado or {},
                        destinos=rotulos.destinos(nucleo.destinos(conversa)), **rotulos.estado(conversa))


@router.get("/painel/conversas/{conversa_id}")
async def conversa(request: Request, conversa_id: int, usuario: Usuario = Depends(usuario_atual)):
    return await _abrir(request, conversa_id, usuario, None)


@router.post("/painel/conversas/{conversa_id}/motivo")
async def conversa_com_motivo(request: Request, conversa_id: int, motivo: str = Form(min_length=5),
                              usuario: Usuario = Depends(usuario_atual)):
    return await _abrir(request, conversa_id, usuario, motivo.strip())


@router.get("/painel/conversas/{conversa_id}/mensagens")
async def conversa_mensagens(request: Request, conversa_id: int, usuario: Usuario = Depends(usuario_atual)):
    await _liberada_ou_403(conversa_id, usuario)
    conversa, mensagens = await _obter(conversa_id)
    return modelos.TemplateResponse(request, "_mensagens.html",
                                    {"mensagens": mensagens, "nomes": await _nomes(), "usuario": usuario})


@router.post("/painel/conversas/{conversa_id}/assumir")
async def assumir(conversa_id: int, usuario: Usuario = Depends(usuario_atual)):
    await _liberada_ou_403(conversa_id, usuario)
    await nucleo.assumir(conversa_id, usuario.login)
    return _ir(f"/painel/conversas/{conversa_id}")


@router.post("/painel/conversas/{conversa_id}/devolver")
async def devolver(conversa_id: int, usuario: Usuario = Depends(usuario_atual)):
    await _liberada_ou_403(conversa_id, usuario)
    await nucleo.devolver(conversa_id, usuario.login)
    return _ir(f"/painel/conversas/{conversa_id}")


@router.post("/painel/conversas/{conversa_id}/escrever")
async def escrever(conversa_id: int, texto: str = Form(), usuario: Usuario = Depends(usuario_atual)):
    await _liberada_ou_403(conversa_id, usuario)
    try:
        await nucleo.enviar_como_coordenadora(conversa_id, usuario.login, texto.replace("\r\n", "\n"))
    except nucleo.JanelaFechada:
        return _ir(f"/painel/conversas/{conversa_id}?janela_fechada=mensagem")
    return _ir(f"/painel/conversas/{conversa_id}")


@router.post("/painel/conversas/{conversa_id}/etapa")
async def por_na_etapa(conversa_id: int, destino: str = Form(), usuario: Usuario = Depends(usuario_atual)):
    await _liberada_ou_403(conversa_id, usuario)
    try:
        await nucleo.colocar_na_etapa(conversa_id, usuario.login, destino)
    except nucleo.JanelaFechada:
        return _ir(f"/painel/conversas/{conversa_id}?janela_fechada=etapa")
    except ValueError as erro:
        raise HTTPException(400, str(erro))
    return _ir(f"/painel/conversas/{conversa_id}?etapa_trocada=1")


# ---------------------------------------------------------------- pendências

@router.get("/painel/pendencias")
async def pendencias(request: Request, resolvidas: bool = False, usuario: Usuario = Depends(usuario_atual)):
    return await _pendencias(request, resolvidas, usuario)


async def _pendencias(request: Request, resolvidas: bool, usuario: Usuario, erro: str | None = None,
                      digitado: dict[int, str] | None = None) -> HTMLResponse:
    lista = await nucleo.listar_pendencias({"aberta": not resolvidas})
    duvidas = {p.id for p in lista if rotulos.duvida_aberta(p)
               and (usuario.papel != "equipe" or await _liberada(usuario, (await _obter(p.conversa_id))[0]))}
    horarios = {p.id: await nucleo.opcoes_da_pendencia(p) for p in lista if p.aberta and p.tipo == "presencial"}
    grupos: dict[str, list] = {}
    for p in sorted(lista, key=lambda p: (p.prazo is None, p.prazo or p.aberta_em)):
        grupos.setdefault(rotulos.grupo_da_pendencia(p), []).append(p)
    ordem = list(rotulos.GRUPOS_PENDENCIA)
    return await pagina(request, "pendencias.html", usuario, "pendencias", resolvidas=resolvidas,
                        horarios=horarios, duvidas=duvidas, digitado=digitado or {},
                        aviso=("erro", erro) if erro else None,
                        grupos=sorted(grupos.items(), key=lambda g: ordem.index(g[0])))


@router.post("/painel/pendencias/{pendencia_id}/resolver")
async def resolver(pendencia_id: int, nota: str = Form(), usuario: Usuario = Depends(usuario_atual)):
    await nucleo.resolver_pendencia(pendencia_id, usuario.login, nota.strip())
    return _ir("/painel/pendencias")


@router.post("/painel/pendencias/{pendencia_id}/presencial")
async def presencial(request: Request, pendencia_id: int, horario: str = Form(""),
                     usuario: Usuario = Depends(usuario_atual)):
    """"Enviar", com o horário escolhido, ou "Não achei", sem ele."""
    try:
        await nucleo.responder_pendencia(pendencia_id, horario or None, usuario.login)
    except ValueError as erro:
        return await _pendencias(request, False, usuario, str(erro))
    return _ir("/painel/pendencias")


@router.post("/painel/pendencias/{pendencia_id}/duvida")
async def responder_duvida(request: Request, pendencia_id: int, texto: str = Form(), volta: str = Form(""),
                           usuario: Usuario = Depends(usuario_atual)):
    """A resposta à dúvida, da lista de pendências ou do alto da conversa (`volta=conversa`). Se não
    saiu, a mesma tela, com o aviso e o que foi digitado."""
    conversa_id = await _conversa_da_duvida(pendencia_id)
    await _liberada_ou_403(conversa_id, usuario)
    texto = _sem_cr(texto)
    try:
        await nucleo.responder_duvida(pendencia_id, usuario.login, texto)
    except (nucleo.JanelaFechada, ValueError) as motivo:
        erro = rotulos.JANELA_FECHADA["mensagem"] if isinstance(motivo, nucleo.JanelaFechada) else str(motivo)
        if volta == "conversa":
            return await _abrir(request, conversa_id, usuario, None, erro, {pendencia_id: texto})
        return await _pendencias(request, False, usuario, erro, {pendencia_id: texto})
    return _ir(f"/painel/conversas/{conversa_id}" if volta == "conversa" else "/painel/pendencias")


async def _conversa_da_duvida(pendencia_id: int) -> int:
    async with sessao() as s:
        p = await s.get(nucleo.Pendencia, pendencia_id)
    if p is None or not p.conversa_id or p.dados.get("motivo") != "duvida":
        raise HTTPException(404, "Dúvida não encontrada.")
    return p.conversa_id


# ---------------------------------------------------------------- configuração

@router.get("/painel/configuracao")
async def configuracao(request: Request, usuario: Usuario = Depends(administrador)):
    return await _configuracao(request, usuario)


async def _configuracao(request: Request, usuario: Usuario, erro: str | None = None):
    contexto = rotulos.configuracao(await nucleo.ler_valores())
    aviso = ("erro", erro) if erro else ("ok", "Salvo.") if request.query_params.get("salvo") else None
    return await pagina(request, "configuracao.html", usuario, "configuracao", aviso=aviso, **contexto)


@router.post("/painel/configuracao")
async def configuracao_salvar(request: Request, usuario: Usuario = Depends(administrador)):
    formulario = await request.form()
    atuais = {v["chave"]: v for v in await nucleo.ler_valores()}
    for chave in str(formulario.get("campos", "")).split(","):
        if chave not in atuais:
            continue
        try:
            novo = rotulos.converter(atuais[chave]["semente"], formulario.get(chave))
        except ValueError:
            return await _configuracao(request, usuario, f"Valor inválido em “{rotulos.rotulo(chave)}”.")
        if novo != atuais[chave]["valor"]:
            try:
                await nucleo.salvar_valor(chave, novo, usuario.login)
            except nucleo.ValorInvalido as erro:
                return await _configuracao(request, usuario, str(erro))
    return _ir("/painel/configuracao?salvo=1")


# ---------------------------------------------------------------- prompts e textos fixos

@router.get("/painel/textos")
async def textos(request: Request, busca: str = "", filtro: str = "", usuario: Usuario = Depends(administrador)):
    lista = [t for t in await nucleo.listar_textos()
             if busca.lower() in t.nome.lower()
             and (filtro != "editados" or t.editado and t.tipo != "novo")
             and (filtro != "a_escrever" or not t.disponivel) and (filtro != "novos" or t.tipo == "novo")]
    grupos: dict[str, list] = {}
    for t in lista:
        grupos.setdefault(rotulos.grupo_do_texto(t), []).append(t)
    return await pagina(request, "textos.html", usuario, "textos", busca=busca, filtro=filtro,
                        grupos=list(grupos.items()))


async def _texto(nome: str):
    for t in await nucleo.listar_textos():
        if t.nome == nome:
            return t
    raise HTTPException(404, "Texto não encontrado.")


def _sem_cr(campo) -> str:
    """O navegador manda as quebras de linha da caixa como CRLF; o texto guarda LF, como o arquivo."""
    return str(campo or "").replace("\r\n", "\n")


def _botoes(formulario) -> list[str]:
    return [b for b in _sem_cr(formulario.get("botoes")).split("\n") if b]


async def _pagina_do_texto(request: Request, usuario: Usuario, t, **digitado) -> HTMLResponse:
    """A edição; num texto novo, também as etapas e o "quando usar". `digitado` (partes, botões,
    etapas, quando) vale por cima do texto, para não perder o que foi digitado."""
    contexto = {"partes": t.partes or [""], "botoes": t.botoes or [], "etapas": t.etapas,
                "quando": t.quando, **digitado}
    return await pagina(request, "texto.html", usuario, "textos", t=t,
                        historico=await nucleo.historico_texto(t.nome),
                        grupos_de_etapas=rotulos.etapas_de_texto(nucleo.etapas_de_texto_novo()),
                        **contexto)


@router.get("/painel/textos/novo")
async def texto_novo(request: Request, usuario: Usuario = Depends(administrador)):
    return await pagina(request, "texto_novo.html", usuario, "textos", slug="", etapas=[], quando="",
                        conteudo="", botoes=[],
                        grupos_de_etapas=rotulos.etapas_de_texto(nucleo.etapas_de_texto_novo()))


@router.post("/painel/textos/novo")
async def texto_novo_criar(request: Request, usuario: Usuario = Depends(administrador)):
    formulario = await request.form()
    slug, conteudo = str(formulario.get("slug", "")).strip(), _sem_cr(formulario.get("parte"))
    etapas, quando, botoes = formulario.getlist("etapa"), _sem_cr(formulario.get("quando")), _botoes(formulario)
    try:
        await nucleo.criar_texto_novo(f"novo.{slug}", etapas, quando, conteudo, botoes, usuario.login)
    except nucleo.TextoInvalido as erro:
        return await pagina(request, "texto_novo.html", usuario, "textos", slug=slug, etapas=etapas,
                            quando=quando, conteudo=conteudo, botoes=botoes, erros=erro.problemas,
                            grupos_de_etapas=rotulos.etapas_de_texto(nucleo.etapas_de_texto_novo()))
    return _ir(f"/painel/textos/novo.{slug}?salvo=1")


@router.get("/painel/textos/{nome:path}")
async def texto(request: Request, nome: str, usuario: Usuario = Depends(administrador)):
    return await _pagina_do_texto(request, usuario, await _texto(nome),
                                  aviso=("ok", "Salvo.") if request.query_params.get("salvo") else None)


@router.post("/painel/textos/{nome:path}/pacote")
async def texto_pacote(nome: str, usuario: Usuario = Depends(administrador)):
    if (await _texto(nome)).tipo == "novo":
        raise HTTPException(404, "Texto criado pela equipe não tem versão do pacote.")
    await nucleo.salvar_texto(nome, None, None, usuario.login)
    return _ir(f"/painel/textos/{nome}?salvo=1")


@router.post("/painel/textos/{nome:path}")
async def texto_salvar(request: Request, nome: str, usuario: Usuario = Depends(administrador)):
    t = await _texto(nome)
    formulario = await request.form()
    partes = [_sem_cr(p) for p in formulario.getlist("parte")]
    botoes = _botoes(formulario) if "botoes" in formulario else t.botoes
    if t.tipo == "novo":
        etapas, quando = formulario.getlist("etapa"), _sem_cr(formulario.get("quando"))
        try:
            if partes != t.partes or (botoes or None) != t.botoes:
                await nucleo.salvar_texto(nome, partes[0], botoes, usuario.login)
            await nucleo.mudar_texto_novo(nome, etapas, quando)
        except nucleo.TextoInvalido as erro:
            return await _pagina_do_texto(request, usuario, await _texto(nome), partes=partes,
                                          botoes=botoes, etapas=etapas, quando=quando,
                                          erros=erro.problemas)
        return _ir(f"/painel/textos/{nome}?salvo=1")
    if partes == t.pacote and (botoes or None) == t.botoes_pacote:
        if t.editado:
            await nucleo.salvar_texto(nome, None, None, usuario.login)
        return _ir(f"/painel/textos/{nome}?salvo=1")
    try:
        await nucleo.salvar_texto(nome, partes[0] if len(partes) == 1 else partes, botoes, usuario.login)
    except nucleo.TextoInvalido as erro:
        return await _pagina_do_texto(request, usuario, t, partes=partes, botoes=botoes or [],
                                      erros=erro.problemas)
    return _ir(f"/painel/textos/{nome}?salvo=1")


# ---------------------------------------------------------------- funil

@router.get("/painel/funil")
async def funil(request: Request, dias: int = 30, usuario: Usuario = Depends(usuario_atual)):
    dias = dias if dias in rotulos.PERIODOS else 30
    linhas = await nucleo.funil((nucleo.agora() - timedelta(days=dias), nucleo.agora()))
    return await pagina(request, "funil.html", usuario, "funil", dias=dias, **rotulos.funil(linhas))


# ---------------------------------------------------------------- usuários e acessos

@router.get("/painel/usuarios")
async def usuarios(request: Request, usuario: Usuario = Depends(administrador), erro: str | None = None):
    async with sessao() as s:
        lista = (await s.scalars(select(Usuario).order_by(Usuario.ativo.desc(), Usuario.nome))).all()
    aviso = ("erro", erro) if erro else ("ok", "Salvo.") if request.query_params.get("salvo") else None
    return await pagina(request, "usuarios.html", usuario, "usuarios", lista=lista, aviso=aviso)


@router.post("/painel/usuarios")
async def usuario_criar(request: Request, nome: str = Form(), login: str = Form(), senha: str = Form(),
                        papel: str = Form(), usuario: Usuario = Depends(administrador)):
    if papel not in PAPEIS or len(senha) < 8:
        return await usuarios(request, usuario, "Papel inválido ou senha com menos de 8 caracteres.")
    try:
        async with sessao() as s:
            s.add(Usuario(nome=nome.strip(), login=login.strip().lower(), senha_hash=gerar_hash(senha), papel=papel))
            await s.commit()
    except IntegrityError:
        return await usuarios(request, usuario, "Já existe alguém com esse login.")
    return _ir("/painel/usuarios?salvo=1")


@router.post("/painel/usuarios/{usuario_id}")
async def usuario_editar(request: Request, usuario_id: int, nome: str = Form(), papel: str = Form(),
                         ativo: bool = Form(), senha: str = Form(""), usuario: Usuario = Depends(administrador)):
    if papel not in PAPEIS or (senha and len(senha) < 8):
        return await usuarios(request, usuario, "Papel inválido ou senha com menos de 8 caracteres.")
    if usuario_id == usuario.id and (papel != "administrador" or not ativo):
        return await usuarios(request, usuario, "Você não pode tirar o seu próprio acesso de administração.")
    async with sessao() as s:
        alvo = await s.get(Usuario, usuario_id)
        if not alvo:
            raise HTTPException(404, "Usuário não encontrado.")
        alvo.nome, alvo.papel, alvo.ativo = nome.strip(), papel, ativo
        if senha:
            alvo.senha_hash = gerar_hash(senha)
        await s.commit()
    return _ir("/painel/usuarios?salvo=1")


@router.get("/painel/acessos")
async def acessos(request: Request, usuario: Usuario = Depends(administrador)):
    limite = 300
    async with sessao() as s:
        linhas = (await s.execute(
            select(Acesso.quando, Acesso.conversa_id, Acesso.motivo, Usuario.nome)
            .join(Usuario, Usuario.id == Acesso.usuario_id).order_by(Acesso.id.desc()).limit(limite)
        )).all()
    return await pagina(request, "acessos.html", usuario, "acessos", acessos=linhas, limite=limite)


# ---------------------------------------------------------------- notificação

@router.post("/painel/push/inscrever")
async def push_inscrever(request: Request, usuario: Usuario = Depends(usuario_atual)):
    dados = await request.json()
    async with sessao() as s:
        existente = await s.scalar(select(InscricaoPush).where(InscricaoPush.endpoint == dados["endpoint"]))
        if existente:
            existente.usuario_id = usuario.id
        else:
            s.add(InscricaoPush(usuario_id=usuario.id, endpoint=dados["endpoint"],
                                p256dh=dados["keys"]["p256dh"], auth=dados["keys"]["auth"]))
        await s.commit()
    return {"ok": True}


@router.get("/painel/sw.js")
async def service_worker():
    return FileResponse(PASTA / "static" / "sw.js", media_type="text/javascript",
                        headers={"Cache-Control": "no-cache"})


@router.get("/privacidade")
async def privacidade():
    return FileResponse(RAIZ / "docs" / "pagina-de-privacidade.html", media_type="text/html")


# ---------------------------------------------------------------- simulador

ESPERA_DIGITANDO = timedelta(minutes=2)


async def _pode_simular(usuario: Usuario = Depends(usuario_atual)) -> Usuario:
    """Em development, toda a equipe; em produção, só a administração."""
    if not DESENVOLVIMENTO and usuario.papel != "administrador":
        raise HTTPException(404)
    return usuario


def _do_simulador(telefone: str) -> str:
    """Só telefone do simulador (DDD 00): nada sai para o WhatsApp e a conversa conta como teste."""
    if not whatsapp.simulado(telefone):
        raise HTTPException(404)
    return telefone


def _digitando(conversa, mensagens) -> bool:
    """A pessoa escreveu por último, há pouco, e a Sofia ainda não respondeu."""
    return bool(conversa and mensagens and not conversa.com_coordenadora
                and mensagens[-1].autor == "pessoa"
                and nucleo.agora() - mensagens[-1].criada_em < ESPERA_DIGITANDO)


async def _conversa_do_telefone(telefone: str):
    for c in await nucleo.listar_conversas({"busca": telefone}):
        if c.telefone == telefone:
            return await _obter(c.id)
    return None, []


def _telefone_ficticio() -> str:
    return whatsapp.PREFIXO_SIMULADOR + "9" + "".join(random.choices("0123456789", k=8))


@router.get("/painel/simulador")
async def simulador(request: Request, telefone: str = "", busca: str = "",
                    pag: int = Query(1, ge=1), usuario: Usuario = Depends(_pode_simular)):
    """Sem telefone, a lista das conversas simuladas; com ele, a conversa."""
    telefone = "".join(filter(str.isdigit, telefone))
    if not whatsapp.simulado(telefone):
        filtro = {"simulador": True, "busca": busca}
        lista = await nucleo.listar_conversas({**filtro, "pagina": pag})
        tem_mais = len(lista) == nucleo.POR_PAGINA and \
            bool(await nucleo.listar_conversas({**filtro, "pagina": pag + 1}))
        return await pagina(request, "simulador_lista.html", usuario, "simulador", lista=lista,
                            ultimas=await nucleo.ultimas_mensagens(lista), busca=busca, pag=pag,
                            tem_mais=tem_mais, novo_telefone=_telefone_ficticio())
    return await _conversa_simulada(request, usuario, telefone)


async def _conversa_simulada(request: Request, usuario: Usuario, telefone: str,
                             erro: str | None = None) -> HTMLResponse:
    conversa, mensagens = await _conversa_do_telefone(telefone)
    estado = rotulos.estado(conversa) if conversa else {}
    return await pagina(request, "simulador.html", usuario, "simulador", telefone=telefone,
                        novo_telefone=_telefone_ficticio(), conversa=conversa, mensagens=mensagens,
                        erro=erro, clicavel=True, digitando=_digitando(conversa, mensagens), **estado)


@router.get("/painel/simulador/mensagens")
async def simulador_mensagens(request: Request, telefone: str, usuario: Usuario = Depends(_pode_simular)):
    conversa, mensagens = await _conversa_do_telefone(_do_simulador(telefone))
    return modelos.TemplateResponse(request, "_mensagens.html", {
        "mensagens": mensagens, "nomes": await _nomes(), "clicavel": True, "usuario": usuario,
        "digitando": _digitando(conversa, mensagens)})


@router.get("/painel/simulador/estado")
async def simulador_estado(request: Request, telefone: str, usuario: Usuario = Depends(_pode_simular)):
    conversa, _ = await _conversa_do_telefone(_do_simulador(telefone))
    estado = rotulos.estado(conversa) if conversa else {}
    return modelos.TemplateResponse(request, "_estado_simulador.html", {
        "telefone": telefone, "conversa": conversa, **estado})


@router.post("/painel/simulador")
async def simulador_enviar(telefone: str = Form(), texto: str = Form(""), botao: str = Form(""),
                           usuario: Usuario = Depends(_pode_simular)):
    _do_simulador(telefone)
    resposta_a, botao_id, titulo = botao.split("|", 2) if botao else ("", "", "")
    await nucleo.receber(nucleo.MensagemRecebida(
        telefone=telefone, wamid=f"simulador.{secrets.token_hex(8)}", quando=nucleo.agora(),
        tipo="botao" if botao else "texto", texto=titulo if botao else texto.replace("\r\n", "\n"),
        botao_id=botao_id or None, midia_id=None, mime=None, nome_perfil="Pessoa Simulada",
        resposta_a=resposta_a or None,
    ))
    return _ir(f"/painel/simulador?telefone={telefone}")


@router.post("/painel/simulador/atalho")
async def simulador_atalho(request: Request, telefone: str = Form(), chave: str = Form(),
                           usuario: Usuario = Depends(_pode_simular)):
    try:
        await nucleo.usar_atalho(_do_simulador(telefone), chave)
    except ValueError as erro:
        return await _conversa_simulada(request, usuario, telefone, str(erro))
    return _ir(f"/painel/simulador?telefone={telefone}")


@router.post("/painel/simulador/recomecar")
async def simulador_recomecar(telefone: str = Form(), usuario: Usuario = Depends(_pode_simular)):
    await nucleo.apagar_conversa(_do_simulador(telefone))
    return _ir(f"/painel/simulador?telefone={telefone}")
