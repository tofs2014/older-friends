
# Older Friends AI Service

## 项目简介
本项目是一个基于 FastAPI 的“老友 AI 服务”平台，支持多轮记忆引导、图片识别、AI聊天和故事生成。适用于陪伴、回忆、互动等场景。

## 主要功能
- 多轮记忆引导：支持上传图片，AI识别图片内容并结合用户历史对话进行引导。
- AI聊天：与 AI 进行自然语言交流。
- 故事生成：根据主题自动生成温暖故事。
- 健康检查与模型查询。

## 目录结构

```
├── app/
│   ├── agents/         # 智能体（记忆、陪伴、故事）
│   ├── clients/        # OpenAI API 客户端
│   ├── memory/         # 简易内存存储
│   ├── static/         # 前端页面
│   ├── main.py         # FastAPI 主入口
│   └── ai_client.py    # AI 客户端工厂
├── tests/              # 单元测试
├── uploads/            # 用户上传图片
├── requirements.txt    # 依赖
├── .env                # 环境变量（API Key等）
```

## 快速开始

```powershell
python -m venv .venv; .\.venv\Scripts\Activate.ps1; pip install -r requirements.txt
# 编辑 .env 文件，填入 OPENAI_API_KEY 和 APP_API_KEY
C:/DEV/Older-friends/.venv/Scripts/python.exe -m uvicorn app.main:app --reload --host 127.0.0.1 --port 8000
```

访问 http://127.0.0.1:8000/ 查看前端页面。
API 文档见 http://127.0.0.1:8000/docs

## 开发者手册

1. 环境变量配置：
	- `.env` 文件需包含 `OPENAI_API_KEY`（OpenAI密钥）、`APP_API_KEY`（API认证密钥）。
2. 依赖安装：
	- `pip install -r requirements.txt`
3. 启动服务：
	- 推荐用虚拟环境 Python 启动（见上）。
4. 单元测试：
	- `pytest` 目录下有基础测试用例。
5. 前端交互：
	- `app/static/index.html` 提供多轮记忆、图片上传、AI聊天等演示。

## 设计结构说明

- `app/agents/`：
  - `memory_agent.py`：多轮记忆引导，集成图片识别（GPT-4o vision），管理用户 session。
  - `companion_agent.py`：陪伴聊天。
  - `story_agent.py`：故事生成。
- `app/clients/openai_vision_client.py`：异步图片识别 API 封装，自动 base64 编码图片，调用 OpenAI vision。
- `app/main.py`：所有 API 路由，包括 `/api/v1/ai/memory-guide-multi`（多轮记忆）、`/api/v1/ai/friend-chat`、`/api/v1/ai/story/generate` 等。
- `app/static/index.html`：前端页面，支持多轮对话、图片上传、自动填入 API Key。

## API 说明

- `/api/v1/ai/memory-guide-multi`：
  - 支持图片上传、session_id、历史对话，返回图片描述、引导语和上下文。
- `/api/v1/ai/friend-chat`：
  - AI 聊天。
- `/api/v1/ai/story/generate`：
  - 主题故事生成。

## 常见问题

- OpenAI API 报 429：请降低请求频率或检查账号额度。
- 图片识别无效：请确保 API Key 正确，且后端已用 base64 编码图片。
- API Key 每次都要输入：前端已默认填入，可直接使用。

## 贡献与扩展

欢迎开发者扩展更多智能体、丰富前端交互、接入更强模型。

---
如有问题请联系项目维护者。
