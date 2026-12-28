from fastapi import FastAPI, File, UploadFile, HTTPException
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from pydantic import BaseModel, Field
from typing import Literal
from pathlib import Path
from .services.document import extract, DocumentError, MAX_FILE, MAX_CHARS
from .services import rag, agents, recruitment
from .services.llm import configured, LLMError

ROOT=Path(__file__).parent
app=FastAPI(title="Portfolio AI Suite", version="1.0.0")
app.mount("/static", StaticFiles(directory=ROOT/"static"), name="static")

class Source(BaseModel):
    name:str=Field(min_length=1,max_length=180)
    text:str=Field(min_length=1,max_length=MAX_CHARS)

Mode=Literal["local","mistral"]

class RAGRequest(BaseModel):
    documents:list[Source]=Field(min_length=1,max_length=8)
    question:str=Field(min_length=2,max_length=1500)
    k:int=Field(default=4,ge=1,le=8)
    backend:Literal["tfidf","semantic"]="tfidf"
    mode:Mode="local"

class AgentRequest(BaseModel):
    task:str=Field(min_length=3,max_length=4000)
    notes:str=Field(default="",max_length=25000)
    mode:Mode="local"

class HireRequest(BaseModel):
    resume:str=Field(min_length=10,max_length=MAX_CHARS)
    jd:str=Field(min_length=10,max_length=50000)
    mode:Mode="local"

@app.get("/",include_in_schema=False)
@app.get("/knowbase",include_in_schema=False)
@app.get("/agentflow",include_in_schema=False)
@app.get("/hirelens",include_in_schema=False)
def page():
    return FileResponse(ROOT/"static/index.html")

@app.get("/api/health")
def health():
    return {"ok":True,"mistral_configured":configured()}

@app.post("/api/extract")
async def upload(file:UploadFile=File(...)):
    try:
        data=await file.read(MAX_FILE+1)
        name=Path(file.filename or "untitled.txt").name[:180]
        return {"name":name,"text":extract(name,data)}
    except DocumentError as exc:
        raise HTTPException(422,str(exc))
    finally:
        await file.close()

def handle(fn,*args):
    try:
        return fn(*args)
    except LLMError as exc:
        raise HTTPException(502,str(exc))
    except ValueError as exc:
        raise HTTPException(422,str(exc))

@app.post("/api/rag")
def rag_answer(request:RAGRequest):
    return handle(rag.answer,[s.model_dump() for s in request.documents],request.question,request.k,request.backend,request.mode)

@app.post("/api/agents")
def agent_run(request:AgentRequest):
    return handle(agents.run,request.task,request.notes,request.mode)

@app.post("/api/hire")
def hire(request:HireRequest):
    return handle(recruitment.analyze,request.resume,request.jd,request.mode)
