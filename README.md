# Information Agent

前后端一体的问数应用仓库。

## 目录结构

- `backend/`: FastAPI + LangGraph 后端服务
- `frontend/`: Vue 3 + Vite 前端页面

## 本地运行

后端：

```powershell
cd backend
copy .env.example .env
# 编辑 .env，填入 DEEPSEEK_API_KEY
$env:UV_CACHE_DIR="$PWD\.uv-cache"
uv run uvicorn main:app --host 127.0.0.1 --port 8000
```

前端：

```powershell
cd frontend
npm install
npm run dev -- --host 127.0.0.1 --port 5173
```

前端默认代理到 `http://127.0.0.1:8000`。如需修改，复制 `frontend/.env.example` 为 `frontend/.env` 并设置 `VITE_API_TARGET`。
智能问数
