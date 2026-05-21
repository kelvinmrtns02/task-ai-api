# 🤖 Task AI API

API REST que utiliza inteligência artificial para analisar e categorizar tarefas automaticamente.

## 🚀 Tecnologias
- Python 3.13
- FastAPI
- Pydantic
- IA para classificação automática de tarefas

## 📋 Endpoints
| Método | Rota | Descrição |
|--------|------|-----------|
| POST | /analisar | Analisa e categoriza uma tarefa com IA |
| GET | /health | Verifica status da API |

## ▶️ Como executar
```bash
pip install -r requirements.txt
python -m uvicorn main:app --reload
```
Acesse: http://127.0.0.1:8000/docs

## 💡 Exemplo
**Input:**
```json
{ "titulo": "Entrega urgente do projeto", "descricao": "Cliente esperando hoje" }
```
**Output:**
```json
{ "titulo": "Entrega urgente do projeto", "prioridade": "alta", "categoria": "trabalho", "justificativa": "Tarefa profissional com indicadores de urgência." }
```
