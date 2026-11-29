from datetime import datetime, timedelta, timezone
import jwt

from app.core.config import settings

ALGORITHM = "HS256"
ACCESS_TOKEN_EXPIRE_MINUTES = 30

def criar_token_acesso(id_usuario: int) -> str:
    expiracao = datetime.now(timezone.utc) + timedelta(
        minutes=ACCESS_TOKEN_EXPIRE_MINUTES
    )

    payload = {
        "sub": str(id_usuario),
        "exp": expiracao
    }

    token = jwt.encode(
        payload,
        settings.SECRET_KEY,
        algorithm=ALGORITHM
    )

    return token

# id_usuario: identifica o usuário dono do token.
# datetime.now(timezone.utc): obtém o horário atual em UTC.
# timedelta(minutes=30): define a validade de 30 minutos.
# sub: campo padrão do JWT usado para identificar o sujeito do token. Aqui, o usuário.
# exp: informa quando o token expira.
# jwt.encode(): gera o token usando a chave secreta e o algoritmo definido.

def verificar_token(token: str) -> dict | None:
    try:
        payload = jwt.decode(
            token,
            settings.SECRET_KEY,
            algorithms=[ALGORITHM]
        )

        return payload

    except jwt.InvalidTokenError:
        return None