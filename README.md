# RagBeginner

一个面向初学者的 RAG（Retrieval-Augmented Generation，检索增强生成）学习项目。

本项目使用 **FastAPI 作为后端服务**，但不使用 LangChain、LlamaIndex 等现成 RAG 框架。项目会尽量用基础模块拆开 RAG 的每个环节，帮助你理解文档读取、文本切分、向量化、向量检索、Prompt 构造和大模型调用之间的关系。

## 项目目标

- 用 FastAPI 提供清晰的 HTTP API。
- 从零实现一个最小可运行的 RAG 流程。
- 不依赖 LangChain 等高级编排框架。
- 让每一层职责清楚，适合初学者阅读和调试。
- 后续可以平滑扩展到前端页面、数据库、向量数据库和多轮对话。

## 什么是 RAG

RAG 是一种让大模型结合外部知识回答问题的方法。

普通大模型只能依赖训练时学到的知识和当前输入的上下文。RAG 会在用户提问后，先从本地文档或知识库中检索相关内容，再把这些内容和用户问题一起交给大模型生成答案。

典型流程：

1. 准备文档。
2. 将文档切分成较小文本块。
3. 将文本块转换成向量。
4. 保存文本块和向量索引。
5. 用户通过 API 提问。
6. 将问题转换成向量。
7. 检索最相关的文本块。
8. 将检索结果拼接进 Prompt。
9. 调用大模型生成答案。
10. 通过 API 返回答案和引用来源。

## 技术选型

- 后端框架：FastAPI
- API 数据校验：Pydantic
- Web 服务：Uvicorn
- 向量计算：NumPy
- 环境变量：python-dotenv
- 大模型接口：OpenAI API 或其他兼容接口
- RAG 框架：不使用 LangChain、LlamaIndex、Haystack 等

## 推荐项目结构

```text
RagBeginner/
├── README.md
├── requirements.txt
├── .env.example
├── data/
│   ├── raw/                         # 原始文档，如 txt、md、pdf
│   └── processed/                   # 清洗或切分后的中间结果
├── storage/
│   ├── documents.json               # 文本块与元数据
│   └── vectors.npy                  # 向量数据，初学阶段可用 numpy 保存
├── src/
│   ├── __init__.py
│   ├── main.py                      # FastAPI 应用入口
│   ├── config.py                    # 配置读取
│   ├── api/
│   │   ├── __init__.py
│   │   ├── routes.py                # API 路由
│   │   └── schemas.py               # 请求和响应模型
│   ├── document_loader.py           # 文档读取层
│   ├── text_splitter.py             # 文本切分层
│   ├── embedding.py                 # 向量化层
│   ├── vector_store.py              # 向量存储与相似度检索层
│   ├── retriever.py                 # 检索编排层
│   ├── prompt_builder.py            # Prompt 构造层
│   ├── llm.py                       # 大模型调用层
│   └── rag_pipeline.py              # RAG 主流程编排层
└── tests/
    ├── test_text_splitter.py
    ├── test_vector_store.py
    └── test_retriever.py
```

## 分层设计

### 1. API 层

建议文件：

- `src/main.py`
- `src/api/routes.py`
- `src/api/schemas.py`

职责：

- 创建 FastAPI 应用。
- 定义 HTTP 接口。
- 校验请求参数。
- 返回统一响应结构。
- 不直接处理文档切分、向量检索和 LLM 调用细节。

推荐接口：

```text
GET  /health
POST /api/v1/ask
POST /api/v1/index/rebuild
```

`POST /api/v1/ask` 示例请求：

```json
{
  "question": "RAG 的基本流程是什么？",
  "top_k": 3
}
```

示例响应：

```json
{
  "answer": "RAG 的基本流程包括文档读取、切分、向量化、检索、构造 Prompt 和调用大模型生成答案。",
  "sources": [
    {
      "source": "data/raw/example.txt",
      "chunk_index": 0,
      "score": 0.87,
      "text": "RAG 是..."
    }
  ]
}
```

### 2. 配置层

建议文件：

- `src/config.py`
- `.env.example`

职责：

- 管理 API Key。
- 管理模型名称。
- 管理数据目录、索引目录。
- 管理 `top_k`、chunk size、overlap 等参数。

### 3. 文档读取层

建议文件：

- `src/document_loader.py`

职责：

- 从 `data/raw/` 读取原始文档。
- 将不同格式文档统一转换成纯文本。
- 返回带元数据的文档对象。

初学阶段建议先支持 `.txt` 和 `.md`，PDF 放到后续迭代。

### 4. 文本切分层

建议文件：

- `src/text_splitter.py`

职责：

- 将长文档切分成 chunk。
- 保留每个 chunk 的来源信息。
- 支持 chunk size 和 overlap。

### 5. 向量化层

建议文件：

- `src/embedding.py`

职责：

- 将文本转换成 embedding 向量。
- 隔离具体 embedding 服务。
- 对外提供 `embed_text` 和 `embed_texts`。

### 6. 向量存储层

建议文件：

- `src/vector_store.py`

职责：

- 保存 chunk 和对应向量。
- 加载已有索引。
- 计算余弦相似度。
- 返回 top k 检索结果。

初学阶段可以用：

- `documents.json` 保存文本块和元数据。
- `vectors.npy` 保存向量。
- NumPy 计算相似度。

### 7. 检索层

建议文件：

- `src/retriever.py`

职责：

- 接收用户问题。
- 调用 embedding 层生成问题向量。
- 调用 vector store 找到相关 chunk。
- 返回排序后的检索结果。

### 8. Prompt 构造层

建议文件：

- `src/prompt_builder.py`

职责：

- 将用户问题和检索上下文拼成 Prompt。
- 约束模型只根据上下文回答。
- 当资料不足时，让模型明确说明无法确定。

示例模板：

```text
你是一个严谨的知识库问答助手。
请只根据下面提供的上下文回答问题。
如果上下文中没有答案，请回答“根据已有资料无法确定”。

上下文：
{context}

问题：
{question}

回答：
```

### 9. 大模型调用层

建议文件：

- `src/llm.py`

职责：

- 封装大模型 API 调用。
- 接收 Prompt。
- 返回模型回答。

这一层不负责检索、不负责拼 Prompt、不负责读文件。

### 10. RAG 编排层

建议文件：

- `src/rag_pipeline.py`

职责：

- 串起完整问答流程。
- 调用 retriever 获取上下文。
- 调用 prompt_builder 构造 Prompt。
- 调用 llm 生成答案。
- 返回答案和引用来源。

API 层只调用这一层，不直接关心底层实现。

## 后端启动方式

安装依赖：

```bash
pip install -r requirements.txt
```

复制环境变量文件：

```bash
copy .env.example .env
```

启动 FastAPI：

```bash
uvicorn src.main:app --reload
```

默认访问地址：

```text
http://127.0.0.1:8000
```

接口文档：

```text
http://127.0.0.1:8000/docs
```

健康检查：

```bash
curl http://127.0.0.1:8000/health
```

问答接口：

```bash
curl -X POST http://127.0.0.1:8000/api/v1/ask ^
  -H "Content-Type: application/json" ^
  -d "{\"question\":\"RAG 是什么？\",\"top_k\":3}"
```

## 推荐实现顺序

### 第一步：搭建 FastAPI 后端骨架

1. 创建 `src/main.py`。
2. 创建 `src/api/routes.py`。
3. 创建 `src/api/schemas.py`。
4. 实现 `/health`。
5. 实现 `/api/v1/ask` 的占位返回。

### 第二步：跑通本地知识库索引

1. 创建 `data/raw/example.txt`。
2. 实现 `document_loader.py`。
3. 实现 `text_splitter.py`。
4. 实现 `embedding.py`。
5. 实现 `vector_store.py`。
6. 实现 `/api/v1/index/rebuild`。

### 第三步：跑通完整 RAG 问答

1. `/api/v1/ask` 接收问题。
2. retriever 检索相关 chunk。
3. prompt_builder 构造 Prompt。
4. llm 调用模型。
5. API 返回答案和来源。

### 第四步：增强可用性

- 支持 Markdown。
- 支持 PDF。
- 增加错误处理。
- 增加日志。
- 增加单元测试。
- 增加简单前端页面。

## 推荐最小依赖

```txt
fastapi
uvicorn
pydantic
python-dotenv
numpy
openai
```

后续可选：

```txt
pypdf
pytest
httpx
```

## 不建议初期使用

为了避免初学阶段被框架细节遮住主线，建议先不要使用：

- LangChain
- LlamaIndex
- Chroma
- Qdrant
- Milvus
- Haystack
- 复杂 Agent 框架

这些工具都很有价值，但更适合在你理解 RAG 基础流程之后再引入。

## 核心数据流

```text
构建索引：

原始文档
  -> 文档读取
  -> 文本切分
  -> Embedding 向量化
  -> 保存 documents.json 和 vectors.npy

问答请求：

HTTP 请求
  -> FastAPI 路由
  -> RAG Pipeline
  -> 问题向量化
  -> 相似度检索
  -> 取出相关上下文
  -> 构造 Prompt
  -> 调用 LLM
  -> HTTP 响应
```

## 测试建议

优先测试底层模块：

- `text_splitter.py`：确认文本切分长度和 overlap 正确。
- `vector_store.py`：确认余弦相似度排序正确。
- `retriever.py`：确认能返回 top k 结果。
- `prompt_builder.py`：确认 Prompt 包含上下文和问题。

再测试 API：

- `GET /health` 返回正常。
- `POST /api/v1/ask` 参数校验正常。
- `POST /api/v1/ask` 返回结构稳定。

## 当前状态

项目已确定使用 FastAPI 作为后端入口。

下一步建议优先完成最小闭环：

1. 后端服务能启动。
2. `/health` 能返回状态。
3. `/api/v1/ask` 能接收问题。
4. 本地文档能被读取、切分、向量化和检索。
5. 接入 LLM 后返回最终答案和来源。
