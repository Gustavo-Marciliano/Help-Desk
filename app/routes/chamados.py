
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.database.connection import get_db
from app.core.dependencies import get_usuario_atual

from app.models.usuario import Usuario
from app.schemas.chamado import ChamadoCriacao, ChamadoResposta

from app.services.chamados import criar_chamado, listar_chamados, buscar_chamado


router = APIRouter(
    prefix="/chamados",
    tags=["Chamados"]
)


@router.post(
    "/",
    response_model=ChamadoResposta,
    status_code=201
)
def abrir_chamado(
    dados: ChamadoCriacao,
    usuario: Usuario = Depends(get_usuario_atual),
    db: Session = Depends(get_db)
):
    chamado = criar_chamado(
        db=db,
        dados=dados,
        id_usuario=usuario.id
    )

    return chamado


@router.get(
    "/",
    response_model=list[ChamadoResposta]
)
def listar(
    usuario: Usuario = Depends(get_usuario_atual),
    db: Session = Depends(get_db)
):
    chamados = listar_chamados(
        db=db,
        id_usuario=usuario.id
    )

    return chamados
@router.get(
    "/{id_chamado}",
    response_model=ChamadoResposta
)
def detalhar_chamado(
    id_chamado: int,
    usuario: Usuario = Depends(get_usuario_atual),
    db: Session = Depends(get_db)
):

    chamado = buscar_chamado(
        db=db,
        id_chamado=id_chamado,
        id_usuario=usuario.id
    )

    if chamado is None:
        raise HTTPException(
            status_code=404,
            detail="Chamado não encontrado"
        )

    return chamado