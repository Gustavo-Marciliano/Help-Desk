import pytest

from app.services.usuarios import (
    gerar_hash_senha,
    cadastrar_usuario,
    verificar_senha,
    contexto,
    autenticar_usuario
)
from app.schemas.usuario import UsuarioCadastro
from app.constants.usuarios import CLIENTE


def test_gerar_hash_senha():
    senha = "Senha123@"

    hash_senha = gerar_hash_senha(senha)

    assert hash_senha != senha


def test_verificar_senha_correta():
    senha = "Senha123@"

    hash_senha = gerar_hash_senha(senha)

    assert verificar_senha(senha, hash_senha)


def test_verificar_senha_incorreta():
    senha = "Senha123@"
    senha_incorreta = "Senha456@"

    hash_senha = gerar_hash_senha(senha)

    assert not verificar_senha(senha_incorreta, hash_senha)


def test_cadastrar_usuario_com_sucesso(db):
    dados = UsuarioCadastro(
        nome="Gustavo",
        email="gustavo.teste@email.com",
        senha="Senha123@",
        confirmar_senha="Senha123@"
    )

    usuario = cadastrar_usuario(db, dados)

    assert usuario.id is not None
    assert usuario.nome == "Gustavo"
    assert usuario.email == "gustavo.teste@email.com"

    assert usuario.senha != dados.senha
    assert verificar_senha(dados.senha, usuario.senha)
    assert usuario.tipo == CLIENTE


def test_cadastrar_usuario_email_duplicado(db):
    dados = UsuarioCadastro(
        nome="Gustavo",
        email="gustavo.teste@email.com",
        senha="Senha123@",
        confirmar_senha="Senha123@"
    )

    cadastrar_usuario(db, dados)

    with pytest.raises(ValueError):
        cadastrar_usuario(db, dados)
        

def test_autenticar_usuario(db):
    dados = UsuarioCadastro(
            nome="Gustavo",
            email="gustavo.teste@email.com",
            senha="Senha123@",
            confirmar_senha="Senha123@"
        )

    usuario = cadastrar_usuario(db, dados)
    
    resultado = autenticar_usuario(db, dados.email, dados.senha)
    
    assert resultado is not None
    assert resultado.email == usuario.email
    
def test_autenticar_usuario_email_inexistente(db):
    resultado = autenticar_usuario(
        db,
        "naoexiste@email.com",
        "Senha123@"
    )

    assert resultado is None
    
def test_autenticar_usuario_inativo(db):

    dados = UsuarioCadastro(
        nome="Gustavo",
        email="gustavo.teste@email.com",
        senha="Senha123@",
        confirmar_senha="Senha123@"
    )
    usuario = cadastrar_usuario(db, dados)
    usuario.ativo = False
    
    db.commit()
    db.refresh(usuario)
    
    resultado = autenticar_usuario(
        db,
        usuario.email,
        dados.senha
    )

    assert resultado is None
    

def test_autenticar_usuario_senha_incorreta(db):

    dados = UsuarioCadastro(
        nome="Gustavo",
        email="gustavo.teste@email.com",
        senha="Senha123@",
        confirmar_senha="Senha123@"
    )

    usuario = cadastrar_usuario(db, dados)
    
    resultado = autenticar_usuario(
        db,
        usuario.email,
        "SenhaAleatoria"
    )

    assert resultado is None
    