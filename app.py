from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse
from pydantic import BaseModel, Field
from pathlib import Path
from typing import Literal
import json, os, urllib.request, threading
from fastapi.responses import JSONResponse
slots = threading.BoundedSemaphore(2)
from ai_engine import hybrid_analyze
app=FastAPI(title="HISANA Intelligence")
class Message(BaseModel):
    text: str=Field(min_length=1,max_length=12000)
    language: Literal['ar','en']='ar'
@app.get("/")
def home():
    return FileResponse(Path(__file__).with_name("index.html"))
@app.get("/api/health")
def health():
    return {"status":"ok"}
@app.get("/api/ai/status")
def ai_status():
    model=os.getenv("HISANA_MODEL","qwen2.5:3b")
    if os.getenv("HISANA_AI_ENABLED")!="1":
        return {"status":"disabled"}
    try:
        with urllib.request.urlopen("http://127.0.0.1:11434/api/tags",timeout=3) as r:
            names=[m.get("name") for m in json.loads(r.read(65536)).get("models",[])]
        return {"status":"available" if model in names else "model_missing","model":model}
    except Exception:
        return {"status":"unavailable"}
@app.post("/api/analyze")
def scan(message:Message):
    if not slots.acquire(blocking=False):
        raise HTTPException(429,"Please retry shortly")
    try:
        return hybrid_analyze(message.text,message.language)
    except ValueError:
        raise HTTPException(422,"Invalid message")
    finally:
        slots.release()
