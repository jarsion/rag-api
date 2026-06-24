# RAG API Service

轻量级独立部署的 RAG（Retrieval-Augmented Generation）API 服务。基于 FastAPI + ChromaDB + DeepSeek API，支持文档入库、语义检索和 LLM 生成回答。

## 快速开始

### 前置要求

- Python 3.10+
- DeepSeek API Key（或其他 OpenAI 兼容的 API Key）

### 安装

```bash
# 克隆仓库
git clone https://github.com/jarsion/rag-api.git
cd rag-api

# 安装依赖
pip install -r requirements.txt

# 配置环境变量
cp .env.example .env
# 编辑 .env，填入你的 DEEPSEEK_API_KEY
```

### 运行

```bash
# 首次运行前填充测试数据
python seed_data.py

# 启动服务（开发模式，热重载）
python run.py

# 生产环境
python -m uvicorn app.main:app --host 0.0.0.0 --port 8765
```

服务启动后访问 http://localhost:8765/docs 查看自动生成的 API 文档。

## API

### 健康检查

```bash
curl http://localhost:8765/health
# {"status": "ok"}
```

### 添加文档

```bash
curl -X POST http://localhost:8765/documents \
  -H "Content-Type: application/json" \
  -d '{"title": "文档标题", "content": "文档内容", "doc_id": "可选自定义ID"}'
```

### 查询

```bash
curl -X POST http://localhost:8765/query \
  -H "Content-Type: application/json" \
  -d '{"query": "你的问题", "top_k": 3}'
```

返回包含检索结果和 LLM 生成回答。

### 列出文档

```bash
curl http://localhost:8765/documents
```

### 删除文档

```bash
curl -X DELETE http://localhost:8765/documents/{doc_id}
```

## 技术栈

- **FastAPI** — Web 框架，自动生成 OpenAPI 文档
- **ChromaDB** — 向量数据库（PersistentClient 持久化）
- **DeepSeek API** — LLM 生成（兼容 OpenAI SDK）
- **中文 n-gram 混合重排序** — 向量检索后二次精排

## 架构

```
路由层 (app/main.py)        → HTTP 请求/响应，Pydantic 校验
  ↓
引擎层 (app/engine.py)      → RAGEngine 编排：search → rerank → generate
  ↓
存储层 (app/kb_store.py)    → ChromaDB 持久化操作
辅助  (app/reranker.py)     → 中文 n-gram 混合重排序
```

## 部署

支持 PM2 进程管理：

```bash
# 安装 PM2
npm install -g pm2

# 启动
pm2 start ecosystem.config.js
pm2 save
```

## License

MIT
