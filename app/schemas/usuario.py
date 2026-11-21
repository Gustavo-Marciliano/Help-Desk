from pydantic import BaseModel, EmailStr, Field, model_validator


class UsuarioCadastro(BaseModel):
    nome: str = Field(min_length=2, max_length=100)
    email: EmailStr
    senha: str = Field(min_length=8, max_length=128)
    confirmar_senha: str

    @model_validator(mode="after")
    def verificar_senhas(self):
        if self.senha != self.confirmar_senha:
            raise ValueError("As senhas não coincidem")

        return self
    
# EmailStr valida o formato do email.
# Field define limites para os campos.
# model_validator verifica se as duas senhas são iguais.
# confirmar_senha existe apenas na entrada da API.

class UsuarioLogin(BaseModel):
    email: EmailStr
    senha: str
    
class UsuarioResposta(BaseModel):
    id: int
    nome: str
    email: EmailStr
    tipo: int
    ativo: bool

    model_config = {
        "from_attributes": True
    }
    
# UsuarioCadastro: valida nome, email, tamanho da senha e confirmação.
# UsuarioLogin: recebe apenas email e senha.
# UsuarioResposta: não expõe a senha nem o hash.
# model_validator(mode="after"): retorna self quando a validação passa.
# from_attributes=True: permite criar a resposta a partir de um objeto SQLAlchemy.