import json, time
from pathlib import Path
from fastapi import FastAPI
from fastapi.responses import FileResponse
from pydantic import BaseModel
from rag import answer

app = FastAPI(title="SchemeSathi")
ROOT = Path(__file__).resolve().parent.parent

class Question(BaseModel):
    question: str

class Feedback(BaseModel):
    question: str
    answer: str
    helpful: bool

@app.post("/ask")
def ask(q: Question):
    try:
        return answer(q.question)
    except Exception as e:
        print("ask failed:", str(e)[:200])
        return {"answer": "Sorry, the AI service is busy right now. Please try again in a minute.", "sources": []}

@app.post("/feedback")
def feedback(f: Feedback):
    with open(ROOT / "feedback.jsonl", "a", encoding="utf-8") as fh:
        fh.write(json.dumps({**f.model_dump(), "ts": time.time()}, ensure_ascii=False) + "\n")
    return {"ok": True}

@app.get("/")
def home():
    return FileResponse(ROOT / "frontend" / "index.html")