
from sqlalchemy import select
from sqlalchemy.orm import Session

from pwdlib import PasswordHash

from app.models.usuario import Usuario
from app.schemas.usuario import UsuarioCadastro
from app.constants.usuarios import CLIENTE


contexto = PasswordHash.recommended()


def verificar_email_existente(
    db: Session,
    email: str
) -> Usuario | None:
    consulta = select(Usuario).where(
        Usuario.email == email
    )

    resultado = db.execute(consulta)

    usuario = resultado.scalar_one_or_none()

    return usuario


def gerar_hash_senha(senha: str) -> str:
    return contexto.hash(senha)


def verificar_senha(
    senha: str,
    hash_senha: str
) -> bool:
    return contexto.verify(senha, hash_senha)


def cadastrar_usuario(
    db: Session,
    dados: UsuarioCadastro
) -> Usuario:
    usuario_existente = verificar_email_existente(
        db,
        dados.email
    )

    if usuario_existente:
        raise ValueError(
            "Já existe um usuário cadastrado com esse e-mail"
        )

    try:
        usuario = Usuario(
            nome=dados.nome,
            email=dados.email,
            senha=gerar_hash_senha(dados.senha),
            tipo=CLIENTE
        )

        db.add(usuario)
        db.commit()
        db.refresh(usuario)

        return usuario

    except Exception:
        db.rollback()
        raise


def autenticar_usuario(
    db: Session,
    email: str,
    senha: str
) -> Usuario | None:
    usuario = verificar_email_existente(
        db,
        email
    )

    if not usuario:
        return None

    if not usuario.ativo:
        return None

    senha_valida = verificar_senha(
        senha,
        usuario.senha
    )

    if not senha_valida:
        return None

    return usuario
