from pydantic import BaseModel
from typing import Optional


class DocumentInput(BaseModel):
    """入库文档请求"""
    title: str
    content: str
    doc_id: Optional[str] = None


class DocumentResponse(BaseModel):
    """文档响应"""
    doc_id: str
    title: str
    content_preview: str


class QueryInput(BaseModel):
    """查询请求"""
    query: str
    top_k: int = 5


class QueryResult(BaseModel):
    """单条检索结果"""
    doc_id: str
    title: str
    content: str
    score: float
    vector_score: float = 0
    ngram_score: float = 0
    final_score: float = 0


class QueryResponse(BaseModel):
    """查询响应"""
    query: str
    results: list[QueryResult] = []
    answer: str = ""
