
from fastapi import Depends, HTTPException
from fastapi.security import HTTPBearer, HTTPAuthorizationCredentials
from sqlalchemy import select
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.security import verificar_token
from app.models.usuario import Usuario


bearer = HTTPBearer(auto_error=False)


def get_usuario_atual(
    credenciais: HTTPAuthorizationCredentials | None = Depends(bearer),
    db: Session = Depends(get_db)
) -> Usuario:

    if not credenciais:
        raise HTTPException(
            status_code=401,
            detail="Token de autenticação não fornecido",
            headers={"WWW-Authenticate": "Bearer"}
        )

    token = credenciais.credentials

    payload = verificar_token(token)

    if not payload:
        raise HTTPException(
            status_code=401,
            detail="Token inválido ou expirado",
            headers={"WWW-Authenticate": "Bearer"}
        )

    id_usuario = payload.get("sub")

    try:
        id_usuario = int(id_usuario)
    except (TypeError, ValueError):
        raise HTTPException(
            status_code=401,
            detail="Token inválido",
            headers={"WWW-Authenticate": "Bearer"}
        )

    consulta = select(Usuario).where(
        Usuario.id == id_usuario
    )

    resultado = db.execute(consulta)
    usuario = resultado.scalar_one_or_none()

    if not usuario:
        raise HTTPException(
            status_code=401,
            detail="Usuário não encontrado",
            headers={"WWW-Authenticate": "Bearer"}
        )

    if not usuario.ativo:
        raise HTTPException(
            status_code=401,
            detail="Usuário inativo",
            headers={"WWW-Authenticate": "Bearer"}
        )

    return usuario
