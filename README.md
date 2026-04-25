# Information Agent

## 中文版本

Information Agent 是一个前后端一体的智能问数应用。用户可以在前端聊天页面输入自然语言问题，后端会结合元数据信息、指标信息、字段召回、SQL 生成、SQL 校验和 SQL 执行等步骤，将自然语言问题转换为可执行的数据查询，并通过流式响应把执行阶段和结果返回给前端。

这个项目适合用于电商、经营分析、数据分析教学、自然语言转 SQL、企业内部 BI 问数原型等场景。

## 核心功能

- 自然语言问数：通过聊天输入业务问题，例如“统计一下去年销售总额”。
- 流式过程展示：前端实时展示“抽取关键词”“召回字段信息”“生成 SQL”“执行 SQL”等阶段。
- 元数据驱动：后端基于 `backend/conf/meta_config.yaml` 中维护的表、字段、指标描述进行问数推理。
- 多存储组件召回：支持 MySQL、Qdrant、Elasticsearch、Embedding 服务等组件协作。
- SQL 生成与校验：通过大模型生成 SQL，并在执行前进行基础校验。
- 前后端分离：后端使用 FastAPI，前端使用 Vue 3 + Vite。
- 安全配置：真实 API Key 通过 `.env` 或环境变量读取，不提交到 GitHub。

## 技术栈

后端：

- Python 3.11+
- FastAPI
- LangChain
- LangGraph
- DeepSeek Chat Model
- SQLAlchemy
- MySQL
- Qdrant
- Elasticsearch
- Loguru
- OmegaConf

前端：

- Vue 3
- Vite
- JavaScript
- Server-Sent Events / streaming response

## 项目结构

```text
information_agent/
├── backend/                  # 后端服务
│   ├── app/
│   │   ├── agent/             # LangGraph 智能体流程
│   │   ├── api/               # FastAPI 路由
│   │   ├── clients/           # MySQL、ES、Qdrant、Embedding 客户端
│   │   ├── config/            # 配置加载与配置模型
│   │   ├── core/              # 生命周期、日志、中间件
│   │   ├── models/            # 数据模型
│   │   ├── prompt/            # Prompt 加载逻辑
│   │   ├── repositories/      # 数据访问层
│   │   ├── schemas/           # 请求响应 Schema
│   │   ├── scripts/           # 元数据构建脚本
│   │   └── service/           # 业务服务
│   ├── conf/                  # 应用配置和元数据配置
│   ├── prompts/               # 大模型提示词模板
│   ├── main.py                # FastAPI 入口
│   ├── pyproject.toml         # Python 项目依赖
│   └── uv.lock                # uv 锁定文件
├── frontend/                 # 前端应用
│   ├── src/
│   │   ├── App.vue            # 问数聊天页面
│   │   ├── main.js            # Vue 入口
│   │   └── style.css          # 全局样式
│   ├── vite.config.js         # Vite 配置和 API 代理
│   ├── package.json           # 前端依赖和脚本
│   └── package-lock.json
├── .gitignore
└── README.md
```

## 环境要求

请先准备以下环境：

- Python 3.11 或更高版本
- uv
- Node.js 18 或更高版本
- npm
- MySQL 8.x
- Qdrant
- Elasticsearch 7.x 或 8.x
- Embedding 服务，默认地址为 `http://localhost:8081`
- DeepSeek API Key

后端默认会连接以下本地服务：

| 服务 | 默认地址 | 配置位置 |
| --- | --- | --- |
| 后端 API | `http://127.0.0.1:8000` | 启动命令 |
| 前端页面 | `http://127.0.0.1:5173` | Vite 启动命令 |
| MySQL 元数据库 | `localhost:3306/meta` | `backend/conf/app_config.yaml` |
| MySQL 数仓库 | `localhost:3306/dw` | `backend/conf/app_config.yaml` |
| Qdrant | `localhost:6333` | `backend/conf/app_config.yaml` |
| Elasticsearch | `localhost:9200` | `backend/conf/app_config.yaml` |
| Embedding 服务 | `localhost:8081` | `backend/conf/app_config.yaml` |

## 后端配置

进入后端目录：

```powershell
cd backend
copy .env.example .env
```

编辑 `backend/.env`，填入真实 DeepSeek API Key：

```env
DEEPSEEK_API_KEY=sk-your-real-deepseek-api-key
```

`backend/conf/app_config.yaml` 中的密钥读取方式如下：

```yaml
llm:
  model_name: deepseek-chat
  api_key: ${oc.env:DEEPSEEK_API_KEY,sk-*****}
```

这表示程序会优先读取环境变量或 `.env` 中的 `DEEPSEEK_API_KEY`。如果没有配置真实 Key，接口会返回大模型鉴权失败。

## 启动后端

```powershell
cd backend
$env:UV_CACHE_DIR="$PWD\.uv-cache"
uv run uvicorn main:app --host 127.0.0.1 --port 8000
```

启动成功后，可以访问：

```text
http://127.0.0.1:8000/openapi.json
```

核心接口：

```text
POST /api/query
```

请求示例：

```json
{
  "query": "统计一下去年销售总额"
}
```

响应采用流式格式，前端会逐步展示执行阶段和最终结果。

## 启动前端

进入前端目录并安装依赖：

```powershell
cd frontend
npm install
```

启动开发服务：

```powershell
npm run dev -- --host 127.0.0.1 --port 5173
```

访问：

```text
http://127.0.0.1:5173/
```

前端默认会把 `/api` 请求代理到：

```text
http://127.0.0.1:8000
```

如果后端端口不同，可以复制前端环境变量示例：

```powershell
copy .env.example .env
```

然后修改：

```env
VITE_API_TARGET=http://127.0.0.1:8000
```

## 构建前端

```powershell
cd frontend
npm run build
```

构建产物会生成到 `frontend/dist/`，该目录默认不会提交到 GitHub。

## 常见问题

### 1. 页面能打开，但查询时报 `Authentication Fails`

说明 DeepSeek API Key 无效或没有配置。请检查 `backend/.env`：

```env
DEEPSEEK_API_KEY=你的真实 Key
```

### 2. 前端请求失败

请确认：

- 后端是否运行在 `127.0.0.1:8000`
- 前端 `VITE_API_TARGET` 是否指向正确后端地址
- 浏览器控制台是否有代理错误

### 3. 后端启动后查询失败

请确认外部依赖服务是否正常：

- MySQL 是否启动
- `meta` 和 `dw` 数据库是否存在
- Qdrant 是否启动
- Elasticsearch 是否启动
- Embedding 服务是否启动
- DeepSeek API Key 是否有效

### 4. 不要提交哪些文件

以下内容已通过 `.gitignore` 忽略：

- `.env`
- `.venv/`
- `.uv-cache/`
- `node_modules/`
- `dist/`
- `.npm-cache/`
- 日志文件
- Python 缓存文件

请不要把真实 API Key、数据库密码或其他敏感信息提交到 GitHub。

## 当前状态

- 后端导入检查通过：`import main`
- 前端构建检查通过：`npm run build`
- 前后端可以通过 Vite 代理联通
- 完整问数功能需要有效 DeepSeek API Key 和本地数据服务支持

---

## English Version

Information Agent is a full-stack intelligent data querying application. Users can ask business questions in natural language from the frontend chat interface. The backend then uses metadata, metric definitions, field retrieval, SQL generation, SQL validation, and SQL execution to convert the question into an executable data query. Execution stages and results are streamed back to the frontend.

This project is suitable for e-commerce analytics, business intelligence prototypes, natural language to SQL experiments, data analysis education, and internal BI assistant demos.

## Features

- Natural language data querying, such as "calculate last year's total sales".
- Streaming progress display in the frontend.
- Metadata-driven reasoning based on `backend/conf/meta_config.yaml`.
- Retrieval support with MySQL, Qdrant, Elasticsearch, and an embedding service.
- SQL generation and validation powered by an LLM.
- Decoupled frontend and backend architecture.
- Safe secret handling through `.env` or environment variables.

## Tech Stack

Backend:

- Python 3.11+
- FastAPI
- LangChain
- LangGraph
- DeepSeek Chat Model
- SQLAlchemy
- MySQL
- Qdrant
- Elasticsearch
- Loguru
- OmegaConf

Frontend:

- Vue 3
- Vite
- JavaScript
- Server-Sent Events / streaming response

## Project Structure

```text
information_agent/
├── backend/                  # Backend service
│   ├── app/
│   │   ├── agent/             # LangGraph agent workflow
│   │   ├── api/               # FastAPI routers
│   │   ├── clients/           # MySQL, ES, Qdrant, and embedding clients
│   │   ├── config/            # Configuration loading
│   │   ├── core/              # Lifespan, logging, and middleware
│   │   ├── models/            # Data models
│   │   ├── prompt/            # Prompt loading
│   │   ├── repositories/      # Data access layer
│   │   ├── schemas/           # Request and response schemas
│   │   ├── scripts/           # Metadata build scripts
│   │   └── service/           # Business services
│   ├── conf/                  # App and metadata configuration
│   ├── prompts/               # LLM prompt templates
│   ├── main.py                # FastAPI entrypoint
│   ├── pyproject.toml         # Python dependencies
│   └── uv.lock                # uv lock file
├── frontend/                 # Frontend application
│   ├── src/
│   │   ├── App.vue            # Chat UI
│   │   ├── main.js            # Vue entrypoint
│   │   └── style.css          # Global styles
│   ├── vite.config.js         # Vite config and API proxy
│   ├── package.json           # Frontend scripts and dependencies
│   └── package-lock.json
├── .gitignore
└── README.md
```

## Requirements

Please install or prepare the following tools and services:

- Python 3.11 or later
- uv
- Node.js 18 or later
- npm
- MySQL 8.x
- Qdrant
- Elasticsearch 7.x or 8.x
- Embedding service, default address: `http://localhost:8081`
- DeepSeek API Key

Default local service addresses:

| Service | Default Address | Config Location |
| --- | --- | --- |
| Backend API | `http://127.0.0.1:8000` | Startup command |
| Frontend UI | `http://127.0.0.1:5173` | Vite startup command |
| MySQL metadata database | `localhost:3306/meta` | `backend/conf/app_config.yaml` |
| MySQL data warehouse | `localhost:3306/dw` | `backend/conf/app_config.yaml` |
| Qdrant | `localhost:6333` | `backend/conf/app_config.yaml` |
| Elasticsearch | `localhost:9200` | `backend/conf/app_config.yaml` |
| Embedding service | `localhost:8081` | `backend/conf/app_config.yaml` |

## Backend Configuration

Go to the backend directory:

```powershell
cd backend
copy .env.example .env
```

Edit `backend/.env` and provide your real DeepSeek API Key:

```env
DEEPSEEK_API_KEY=sk-your-real-deepseek-api-key
```

The backend reads the key with OmegaConf:

```yaml
llm:
  model_name: deepseek-chat
  api_key: ${oc.env:DEEPSEEK_API_KEY,sk-*****}
```

If the key is missing or invalid, the query API will return an LLM authentication error.

## Run Backend

```powershell
cd backend
$env:UV_CACHE_DIR="$PWD\.uv-cache"
uv run uvicorn main:app --host 127.0.0.1 --port 8000
```

After startup, check:

```text
http://127.0.0.1:8000/openapi.json
```

Main API:

```text
POST /api/query
```

Request example:

```json
{
  "query": "calculate last year's total sales"
}
```

The response is streamed, and the frontend renders each execution stage.

## Run Frontend

Install dependencies:

```powershell
cd frontend
npm install
```

Start the development server:

```powershell
npm run dev -- --host 127.0.0.1 --port 5173
```

Open:

```text
http://127.0.0.1:5173/
```

By default, frontend `/api` requests are proxied to:

```text
http://127.0.0.1:8000
```

To change the backend address:

```powershell
copy .env.example .env
```

Then edit:

```env
VITE_API_TARGET=http://127.0.0.1:8000
```

## Build Frontend

```powershell
cd frontend
npm run build
```

The production build is generated in `frontend/dist/`, which is ignored by Git.

## Troubleshooting

### 1. The UI opens, but query returns `Authentication Fails`

The DeepSeek API Key is missing or invalid. Check `backend/.env`:

```env
DEEPSEEK_API_KEY=your-real-key
```

### 2. Frontend API request fails

Please check:

- The backend is running on `127.0.0.1:8000`
- `VITE_API_TARGET` points to the correct backend
- The browser console does not show proxy errors

### 3. Backend query fails

Please verify all external services:

- MySQL is running
- `meta` and `dw` databases exist
- Qdrant is running
- Elasticsearch is running
- The embedding service is running
- The DeepSeek API Key is valid

### 4. Files that should not be committed

The following files and folders are ignored:

- `.env`
- `.venv/`
- `.uv-cache/`
- `node_modules/`
- `dist/`
- `.npm-cache/`
- log files
- Python cache files

Do not commit real API keys, database passwords, or other sensitive information.

## Current Status

- Backend import check passed: `import main`
- Frontend build check passed: `npm run build`
- Frontend and backend can communicate through the Vite proxy
- Full query execution requires a valid DeepSeek API Key and local data services
