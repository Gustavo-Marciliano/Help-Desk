from sqlalchemy import select
from sqlalchemy.orm import Session

from app.models.chamado import Chamado
from app.schemas.chamado import ChamadoCriacao
from app.constants.chamados import ABERTO, MEDIA


def criar_chamado(
    db: Session,
    dados: ChamadoCriacao,
    id_usuario: int
) -> Chamado:
    try:
        chamado = Chamado(
            titulo=dados.titulo,
            descricao=dados.descricao,
            status=ABERTO,
            prioridade=MEDIA,
            id_usuario=id_usuario
        )
    
        db.add(chamado)
        db.commit()
        db.refresh(chamado)

        return chamado

    except Exception:
        db.rollback()
        raise


def listar_chamados(db: Session, id_usuario: int):
    
    consulta = select(Chamado).where(
        Chamado.id_usuario == id_usuario
    )

    resultado = db.execute(consulta)

    chamados = resultado.scalars().all()

    return chamados


def buscar_chamado(
    db: Session,
    id_chamado: int,
    id_usuario: int
) -> Chamado | None:

    consulta = select(Chamado).where(
        Chamado.id == id_chamado,
        Chamado.id_usuario == id_usuario
    )

    resultado = db.execute(consulta)

    return resultado.scalar_one_or_none()