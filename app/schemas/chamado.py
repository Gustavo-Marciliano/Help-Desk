from pydantic import BaseModel, Field

from datetime import datetime

class ChamadoCriacao(BaseModel):
    titulo: str = Field(min_length=3, max_length=150)
    descricao: str = Field(min_length=10)
    
class ChamadoResposta(BaseModel):
    id: int
    titulo: str
    descricao: str
    status: int
    prioridade: int
    id_usuario: int
    id_tecnico: int | None
    data_criacao: datetime
    data_atualizacao: datetime
     
    model_config = {
        "from_attributes": True
    }
    
  