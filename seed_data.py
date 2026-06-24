"""快速填充知识库测试数据"""
from app.engine import RAGEngine

DOCUMENTS = [
    {
        "title": "DeepSeek API 介绍",
        "content": "DeepSeek API 提供 chat/completions 接口，支持 function calling、JSON mode、流式输出。"
                   "模型为 deepseek-chat，上下文窗口 64K tokens。价格：每百万 token 输入 2 元，输出 8 元。",
    },
    {
        "title": "RAG 技术概述",
        "content": "RAG（Retrieval-Augmented Generation）是一种结合信息检索和文本生成的 AI 技术。"
                   "它先从知识库中检索相关文档片段，然后让 LLM 基于这些片段生成回答，"
                   "有效降低幻觉，提高回答准确性。主要组件包括 Embedding 模型、向量数据库和 LLM。",
    },
    {
        "title": "FastAPI 快速入门",
        "content": "FastAPI 是一个现代 Python Web 框架，基于 Starlette 和 Pydantic，"
                   "支持自动生成 OpenAPI 文档、请求校验、异步处理。性能媲美 Node.js 和 Go。"
                   "使用 pip install fastapi 安装，配合 uvicorn 运行。",
    },
    {
        "title": "ChromaDB 向量数据库",
        "content": "ChromaDB 是一个开源的向量数据库，专为 AI 应用设计。支持多种 Embedding 函数，"
                   "支持余弦距离、L2 距离等相似度度量。PersistentClient 模式可将数据持久化到磁盘。"
                   "使用 get_or_create_collection 实现幂等初始化。",
    },
    {
        "title": "阿里云服务器部署指南",
        "content": "阿里云轻量应用服务器提供 Ubuntu 22.04 系统镜像。部署 Python 服务时，建议使用 PM2 "
                   "进程管理工具，支持自动重启和日志管理。配置安全组规则时开放对应端口。",
    },
]

if __name__ == "__main__":
    engine = RAGEngine()
    for doc in DOCUMENTS:
        did = engine.add_document(doc["title"], doc["content"])
        print(f"  [{did[:8]}] {doc['title']}")
    print(f"\n知识库填充完毕！共 {len(DOCUMENTS)} 篇文档")
    print(f"当前文档总数: {len(engine.list_documents())}")
