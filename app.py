from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from pathlib import Path
from ai_engine import hybrid_analyze
app=FastAPI(title="HISANA Intelligence")
class Message(BaseModel):
    text: str=Field(min_length=1,max_length=12000)
@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))
@app.get("/api/health")
def health():
    return {"status":"ok"}
@app.post("/api/analyze")
def scan(message:Message):
    try:
        return hybrid_analyze(message.text)
    except ValueError:
        raise HTTPException(422,"Invalid message")
