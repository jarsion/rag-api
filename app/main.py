from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import JSONResponse
from . import config
from .models import DocumentInput, DocumentResponse, QueryInput, QueryResponse
from .engine import RAGEngine
from contextlib import asynccontextmanager

engine: RAGEngine | None = None


@asynccontextmanager
async def lifespan(app: FastAPI):
    global engine
    engine = RAGEngine()
    yield


app = FastAPI(title="RAG API Service", version="0.1.0", lifespan=lifespan)


@app.exception_handler(Exception)
async def global_exception_handler(request: Request, exc: Exception):
    """捕获未预期的全局异常，避免暴露堆栈"""
    if isinstance(exc, HTTPException):
        raise exc
    return JSONResponse(
        status_code=500,
        content={"detail": "服务器内部错误，请稍后重试"},
    )


@app.get("/health")
async def health():
    return {"status": "ok"}


@app.post("/documents", response_model=dict)
async def add_document(doc: DocumentInput):
    did = engine.add_document(doc.title, doc.content, doc.doc_id)
    return {"doc_id": did, "message": "文档添加成功"}


@app.get("/documents", response_model=list[DocumentResponse])
async def list_documents():
    return engine.list_documents()


@app.delete("/documents/{doc_id}")
async def delete_document(doc_id: str):
    ok = engine.delete_document(doc_id)
    if not ok:
        raise HTTPException(status_code=404, detail="文档不存在")
    return {"message": "删除成功"}


@app.post("/query", response_model=QueryResponse)
async def query_documents(q: QueryInput):
    """检索知识库并生成回答"""
    result = engine.query(q.query, q.top_k)
    return result
