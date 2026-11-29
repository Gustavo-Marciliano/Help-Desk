
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.schemas.usuario import UsuarioCadastro, UsuarioResposta
from app.services.usuarios import cadastrar_usuario


router = APIRouter(
    prefix="/usuarios",
    tags=["Usuários"]
)


@router.post(
    "/cadastro",
    response_model=UsuarioResposta,
    status_code=201
)
def cadastro(
    dados: UsuarioCadastro,
    db: Session = Depends(get_db)
):
    try:
        usuario = cadastrar_usuario(db, dados)

        return usuario

    except ValueError as erro:
        raise HTTPException(
            status_code=400,
            detail=str(erro)
        )
