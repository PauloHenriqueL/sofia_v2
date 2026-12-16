import bcrypt
from fastapi import Depends, HTTPException, Request
from itsdangerous import BadSignature, URLSafeTimedSerializer
from sqlalchemy import func, select

from app.config import config
from app.db import sessao
from app.painel.modelos import Usuario

COOKIE = "sofia_painel"
DURACAO = 14 * 24 * 3600
_assinador = URLSafeTimedSerializer(config.secret_key, salt="painel")
_PARA_ENTRAR = HTTPException(303, headers={"Location": "/painel/entrar"})


def gerar_hash(senha: str) -> str:
    return bcrypt.hashpw(senha.encode(), bcrypt.gensalt()).decode()


def senha_confere(senha: str, senha_hash: str) -> bool:
    return bcrypt.checkpw(senha.encode(), senha_hash.encode())


def cookie_da_sessao(usuario: Usuario) -> str:
    return _assinador.dumps({"id": usuario.id})


async def autenticar(login: str, senha: str) -> Usuario | None:
    """Confere login e senha. Sem nenhum usuário no banco, o primeiro administrador nasce do .env."""
    async with sessao() as s:
        usuario = await s.scalar(select(Usuario).where(Usuario.login == login, Usuario.ativo))
        if usuario:
            return usuario if senha_confere(senha, usuario.senha_hash) else None
        nenhum = not await s.scalar(select(func.count(Usuario.id)))
        if nenhum and config.painel_user and login == config.painel_user and senha == config.painel_password:
            usuario = Usuario(login=login, nome=login, senha_hash=gerar_hash(senha), papel="administrador")
            s.add(usuario)
            await s.commit()
            return usuario
    return None


async def usuario_atual(request: Request) -> Usuario:
    try:
        dados = _assinador.loads(request.cookies.get(COOKIE, ""), max_age=DURACAO)
    except BadSignature:
        raise _PARA_ENTRAR
    async with sessao() as s:
        usuario = await s.get(Usuario, dados["id"])
    if not usuario or not usuario.ativo:
        raise _PARA_ENTRAR
    return usuario


async def administrador(usuario: Usuario = Depends(usuario_atual)) -> Usuario:
    if usuario.papel != "administrador":
        raise HTTPException(403, "Só a administração abre esta tela.")
    return usuario
