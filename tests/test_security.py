from app.core.security import criar_token_acesso, verificar_token


def test_criar_token_acesso():
    token = criar_token_acesso(15)

    assert token is not None
    assert isinstance(token, str)


def test_verificar_token_valido():
    token = criar_token_acesso(15)

    payload = verificar_token(token)

    assert payload is not None
    assert payload["sub"] == "15"


def test_verificar_token_invalido():
    payload = verificar_token("token_invalido")

    assert payload is None