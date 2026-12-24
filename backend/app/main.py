from fastapi import FastAPI
from app.triage.schemas import ComplaintIn
from app.triage.service import classify
from app.database import init_db, save_complaint,get_complaints
from app.rag.services import ask
from app.rag.schemas import QuestionIn

app = FastAPI()
init_db()

@app.get("/health")
def health():
    return {"status": "ok"}

@app.post("/triage")
def triage(data: ComplaintIn):
    result = classify(data.complaint)
    row_id = save_complaint(data.complaint, result)
    return {"id": row_id, **result.model_dump()}

@app.get("/complaints")
def list_complaints():
    return get_complaints()

@app.post("/question")
def ask_question(data:QuestionIn):
    return ask(data.question)