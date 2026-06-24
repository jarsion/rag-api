from openai import OpenAI, APIError
from . import config
from .kb_store import KnowledgeStore
from .reranker import hybrid_rerank
from typing import Optional


class RAGEngine:
    """RAG 引擎：知识库检索 + LLM 回答生成"""

    def __init__(self):
        self.store = KnowledgeStore(config.CHROMA_DB_PATH)
        self.client = OpenAI(
            api_key=config.DEEPSEEK_API_KEY,
            base_url=config.DEEPSEEK_BASE_URL,
        )
        self.model = "deepseek-chat"

    def add_document(self, title: str, content: str, doc_id: Optional[str] = None) -> str:
        return self.store.add_document(title, content, doc_id)

    def list_documents(self) -> list[dict]:
        return self.store.list_documents()

    def delete_document(self, doc_id: str) -> bool:
        return self.store.delete_document(doc_id)

    def query(self, query: str, top_k: int = 5) -> dict:
        """检索 + 混合重排序 + 生成"""
        hits = self.store.search(query, top_k * 2)
        if not hits:
            return {"query": query, "results": [], "answer": "知识库中未找到相关内容。"}
        hits = hybrid_rerank(query, hits)
        hits = hits[:top_k]
        context = self._format_context(hits)
        answer = self._generate(query, context)
        return {"query": query, "results": hits, "answer": answer}

    def _format_context(self, hits: list[dict]) -> str:
        """将检索结果格式化为上下文文本"""
        chunks = []
        for i, hit in enumerate(hits, 1):
            chunks.append(f"[{i}] {hit['title']}\n{hit['content']}")
        return "\n\n---\n\n".join(chunks)

    def _generate(self, query: str, context: str) -> str:
        """调用 LLM 生成回答"""
        system_prompt = "你是一个知识库助手。请基于以下参考资料回答用户问题。如果参考资料不足以回答问题，请如实说明。"
        user_prompt = f"参考资料：\n{context}\n\n问题：{query}"
        try:
            resp = self.client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": system_prompt},
                    {"role": "user", "content": user_prompt},
                ],
                temperature=0.3,
                max_tokens=1024,
            )
            return resp.choices[0].message.content
        except APIError as e:
            return f"生成回答时 API 错误：{e.message}"
        except Exception:
            return "生成回答时出错，请稍后重试。"
