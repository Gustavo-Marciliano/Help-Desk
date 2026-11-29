from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.usuario import UsuarioLogin, UsuarioResposta
from app.schemas.token import TokenResposta
from app.services.usuarios import autenticar_usuario
from app.core.security import criar_token_acesso
from app.core.dependencies import get_usuario_atual

from app.models.usuario import Usuario

router = APIRouter(
    prefix="/auth",
    tags=["Autenticação"]
)


@router.post("/login", response_model=TokenResposta)
def login(
    dados: UsuarioLogin,
    db: Session = Depends(get_db)
):
    usuario = autenticar_usuario(
        db,
        dados.email,
        dados.senha
    )

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="E-mail ou senha inválidos",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = criar_token_acesso(usuario.id)

    return {
        "access_token": token,
        "token_type": "bearer"
    }
    
    
@router.get(
    "/me",
    response_model=UsuarioResposta
)
def usuario_atual(
    usuario: Usuario = Depends(get_usuario_atual)
):
    return usuario
