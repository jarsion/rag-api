import uuid
import chromadb
from chromadb.config import Settings
from typing import Optional


class KnowledgeStore:
    """ChromaDB 持久化封装"""

    def __init__(self, persist_dir: str):
        self.client = chromadb.PersistentClient(
            path=persist_dir,
            settings=Settings(anonymized_telemetry=False),
        )
        self.collection = self.client.get_or_create_collection(
            name="rag_docs",
            metadata={"hnsw:space": "cosine"},
        )

    def add_document(self, title: str, content: str, doc_id: Optional[str] = None) -> str:
        """添加一篇文档，返回文档 ID"""
        did = doc_id or str(uuid.uuid4())
        self.collection.add(
            documents=[content],
            metadatas=[{"title": title}],
            ids=[did],
        )
        return did

    def list_documents(self) -> list[dict]:
        """列出所有文档"""
        all_data = self.collection.get()
        results = []
        for i, doc_id in enumerate(all_data["ids"]):
            metadata = all_data["metadatas"][i] if all_data["metadatas"] else {}
            content = all_data["documents"][i] if all_data["documents"] else ""
            results.append({
                "doc_id": doc_id,
                "title": metadata.get("title", ""),
                "content_preview": content[:100] if content else "",
            })
        return results

    def delete_document(self, doc_id: str) -> bool:
        """删除文档，返回是否成功"""
        existing = self.collection.get(ids=[doc_id])
        if not existing["ids"]:
            return False
        self.collection.delete(ids=[doc_id])
        return True

    def search(self, query: str, top_k: int = 5) -> list[dict]:
        """向量检索"""
        count = self.collection.count()
        if count == 0:
            return []
        results = self.collection.query(
            query_texts=[query],
            n_results=min(top_k, count),
        )
        hits = []
        if results["ids"] and results["ids"][0]:
            for i, doc_id in enumerate(results["ids"][0]):
                hits.append({
                    "doc_id": doc_id,
                    "title": results["metadatas"][0][i].get("title", ""),
                    "content": results["documents"][0][i],
                    "score": results["distances"][0][i],
                })
        return hits
