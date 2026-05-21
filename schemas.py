from pydantic import BaseModel

class TarefaInput(BaseModel):
    titulo: str
    descricao: str = ""
    
class TarefaAnalise(BaseModel):
    titulo: str
    prioridade: str
    categoria: str
    justificativa: str