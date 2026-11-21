
from app.services.usuarios import gerar_hash_senha, contexto
from app.services.usuarios import cadastrar_usuario
from app.schemas.usuario import UsuarioCadastro

def test_gerar_hash_senha():
    senha = "Senha123@"

    hash_senha = gerar_hash_senha(senha)

    assert hash_senha != senha


def test_verificar_senha_correta():
    senha = "Senha123@"

    hash_senha = gerar_hash_senha(senha)

    assert contexto.verify(senha, hash_senha)


def test_verificar_senha_incorreta():
    senha = "Senha123@"
    senha_incorreta = "Senha456@"

    hash_senha = gerar_hash_senha(senha)

    assert not contexto.verify(senha_incorreta, hash_senha)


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


