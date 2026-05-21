from fastapi import FastAPI, HTTPException
from schemas import TarefaInput, TarefaAnalise
from ai_service import analisar_tarefa

app = FastAPI(
    title="Task AI API",
    description="API que usa IA para analisar e categorizar tarefas automaticamente",
    version="1.0.0"
)

@app.post("/analisar", response_model=TarefaAnalise)
def analisar(tarefa: TarefaInput):
    try:
        resultado = analisar_tarefa(tarefa.titulo, tarefa.descricao)
        return TarefaAnalise(titulo=tarefa.titulo, **resultado)
    except Exception as e:
        raise HTTPException(status_code=500, detail=f"Erro na análise: {str(e)}")

@app.get("/health")
def health():
    return {"status": "ok", "service": "Task AI API"}