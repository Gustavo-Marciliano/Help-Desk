import pytest
from pydantic import ValidationError

from app.schemas.usuario import UsuarioCadastro, UsuarioLogin


def test_cadastro_com_senhas_iguais():
    usuario = UsuarioCadastro(
        nome="Gustavo",
        email="gustavo@example.com",
        senha="Senha123",
        confirmar_senha="Senha123"
    )

    assert usuario.nome == "Gustavo"


def test_cadastro_com_senhas_diferentes():
    with pytest.raises(ValidationError):
        UsuarioCadastro(
            nome="Gustavo",
            email="gustavo@example.com",
            senha="Senha123",
            confirmar_senha="Senha456"
        )


def test_login_valido():
    usuario = UsuarioLogin(
        email="gustavo@example.com",
        senha="Senha123"
    )

    assert usuario.email == "gustavo@example.com"