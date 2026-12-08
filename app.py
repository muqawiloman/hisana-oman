from fastapi import FastAPI, HTTPException
from fastapi.responses import FileResponse, HTMLResponse
from pydantic import BaseModel, Field
from pathlib import Path
from typing import Literal
import json, os, urllib.request, threading
from fastapi.responses import JSONResponse
slots = threading.BoundedSemaphore(2)
from ai_engine import hybrid_analyze
metrics_lock=threading.Lock()
metrics={"total":0,"high":0,"medium":0,"low":0,"ai":0}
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
        result=hybrid_analyze(message.text,message.language)
        with metrics_lock:
            metrics["total"]+=1
            score=result.get("score",0)
            metrics["high" if score>=60 else "medium" if score>=25 else "low"]+=1
            metrics["ai"]+=int(result.get("ai_status")=="completed")
        return result
    except ValueError:
        raise HTTPException(422,"Invalid message")
    finally:
        slots.release()

@app.get("/sudda",response_class=HTMLResponse)
def sudda():
    return HTMLResponse("<!doctype html><html lang=\"ar\" dir=\"rtl\"><meta charset=\"utf-8\"><meta name=\"viewport\" content=\"width=device-width,initial-scale=1\"><title>سِدّة | HISANA</title><style>*{box-sizing:border-box}body{margin:0;background:#061310;color:#e4f5ee;font:16px/1.8 Tahoma,Arial,sans-serif}header{padding:20px;border-bottom:1px solid #245447;display:flex;justify-content:space-between}a{color:#55e6ae}main{max-width:1100px;margin:auto;padding:24px}small,p{color:#a4bdb4}.grid{display:grid;grid-template-columns:repeat(2,1fr);gap:14px}.card{background:#0b201c;border:1px solid #245447;border-radius:12px;padding:20px}.num{font-size:36px;font-weight:bold;color:#55e6ae}.bar{height:12px;background:#19352e;border-radius:8px;overflow:hidden}.bar i{display:block;height:100%;background:#55e6ae}#status{color:#55e6ae}@media(max-width:450px){.card{padding:12px}.num{font-size:28px}}#matrix{position:fixed;inset:0;width:100%;height:100%;pointer-events:none;z-index:0;opacity:.32}header,main{position:relative;z-index:1}.card{background:rgba(5,20,18,.82);box-shadow:inset 0 1px 0 #2a6555}.card:before{content:'';display:block;width:22px;height:18px;border-top:3px solid #55e6ae;border-right:3px solid #55e6ae;opacity:.65}body{background:#030b0c}header{background:#061310bb}</style><canvas id=\"matrix\" aria-hidden=\"true\"></canvas><header><strong>سِدّة | مركز عمليات حصانة</strong><a href=\"/\">حصانة</a></header><main><small>SOC · AI FRAUD DEFENSE</small><h1>نظرة عامة على مؤشرات الاحتيال</h1><p>بيانات تحليل حصانة فقط، وليست معاملات بنكية. العدادات مؤقتة منذ تشغيل الخادم ولا تتضمن نصوص العملاء.</p><p id=\"status\" role=\"status\">جار الاتصال...</p><div class=\"grid\"><div class=\"card\">عمليات التحليل<div class=\"num\" id=\"total\">—</div></div><div class=\"card\">مؤشرات خطر مرتفع<div class=\"num\" id=\"high\">—</div></div><div class=\"card\">مؤشرات خطر متوسط<div class=\"num\" id=\"medium\">—</div></div><div class=\"card\">تحليلات AI مكتملة<div class=\"num\" id=\"ai\">—</div></div></div><h2>نبض التحليل</h2><div class=\"card\"><p>مؤشرات خطر منخفض: <b id=\"low\">—</b></p><div class=\"bar\"><i id=\"bar\"></i></div><p>لا يوجد ربط مصرفي أو قياس لدقة الحماية حتى الآن.</p></div></main><script>const canvas=document.getElementById('matrix'),ctx=canvas.getContext('2d');let cols=[];function resize(){canvas.width=innerWidth;canvas.height=innerHeight;cols=Array.from({length:Math.ceil(innerWidth/19)},(_,i)=>({y:Math.random()*innerHeight,dir:i%3===0?-1:1,speed:1+Math.random()*2}));}resize();addEventListener('resize',resize);function rain(){ctx.fillStyle='rgba(3,11,12,.12)';ctx.fillRect(0,0,canvas.width,canvas.height);ctx.font='16px monospace';cols.forEach((c,i)=>{ctx.fillStyle=i%4===0?'#48e9a8':'#16805d';ctx.fillText(Math.random()>.5?'1':'0',i*19,c.y);c.y+=c.dir*c.speed*4;if(c.y>canvas.height+20)c.y=-20;if(c.y< -20)c.y=canvas.height+20;});}if(!matchMedia('(prefers-reduced-motion: reduce)').matches)setInterval(rain,65);else rain();async function refresh(){try{const r=await fetch('/api/sudda/metrics',{cache:'no-store'});if(!r.ok)throw Error();const d=await r.json();for(const k of ['total','high','medium','low','ai'])document.getElementById(k).textContent=d[k];document.getElementById('bar').style.width=(d.total?100*d.low/d.total:0)+'%';document.getElementById('status').textContent='متصل · آخر تحديث '+new Date().toLocaleTimeString('ar-OM')}catch{document.getElementById('status').textContent='تعذر تحديث البيانات'}}refresh();setInterval(refresh,5000)</script></html>")
@app.get("/api/sudda/metrics")
def sudda_metrics():
    with metrics_lock:
        return JSONResponse(dict(metrics),headers={"Cache-Control":"no-store"})

from engine import analyze_sequence
@app.post("/api/intent")
def intent(message:Message):
    try:
        return analyze_sequence(message.text)
    except ValueError:
        raise HTTPException(422,"Invalid conversation")

@app.get("/mobile-demo")
def mobile_demo():
    return FileResponse(Path(__file__).with_name("mobile-demo.html"))

from siddah_engine import infer
from siddah_ml import train, predict
from siddah_corpus import split
from siddah_fusion import fuse
TRAIN, _heldout = split()
from siddah_neural import train as neural_train, predict as neural_predict
siddah_model = train(TRAIN)
siddah_neural_model = neural_train(TRAIN, epochs=15)
@app.post("/api/siddah/analyze")
def siddah_analyze(message: Message):
    if not slots.acquire(blocking=False):
        raise HTTPException(429, "Please retry shortly")
    try:
        result = infer(message.text, message.language)
        result['ml'] = predict(siddah_model, message.text)
        result['neural'] = neural_predict(siddah_neural_model, message.text)
        result['ai_status'] = 'local_ml_completed'
        result.update(fuse(result['level'], result['ml'], result['neural']))
        result['ml_training_source'] = 'synthetic_grouped_v1'
        result['training_examples'] = len(TRAIN)
        with metrics_lock:
            metrics["total"] += 1
            metrics[result["level"]] += 1
        return result
    except ValueError:
        raise HTTPException(422, "Invalid message")
    finally:
        slots.release()

@app.get("/api/siddah/status")
def siddah_status():
    return {"status":"local_models_ready","external_ai_required":False,"training_examples":len(TRAIN),"training_source":"synthetic_grouped_v1","production_ready":False}
