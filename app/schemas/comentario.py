from pydantic import BaseModel, Field, model_validator

from datetime import datetime

class ComentarioCriacao(BaseModel):
    mensagem: str = Field(min_length=1)
    
    @model_validator(mode="after")
    def verificar_comentario(self):
        if not self.mensagem.strip():
            raise ValueError("O comentário não pode estar vazio.")

        return self
    
class Comentario(BaseModel):
    id: int
    mensagem: str
    id_chamado: int
    id_usuario: int
    data_criacao: datetime
     
    model_config = {
        "from_attributes": True
    }
    