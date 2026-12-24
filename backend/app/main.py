from fastapi import FastAPI
from app.triage.schemas import TriageResult,ComplaintIn
from app.triage.service import classify

app=FastAPI()



@app.get("/health")
def health():
    return{"message":"backend health is good"}


@app.post("/triage")
def triage(data: ComplaintIn):
    return classify(data.complaint)