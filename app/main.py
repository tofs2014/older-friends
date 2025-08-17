from fastapi import FastAPI, HTTPException, Depends, Header, status, UploadFile, File, Form
import aiofiles
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles
from fastapi.middleware.cors import CORSMiddleware
from pydantic import BaseModel
from typing import List, Optional
import os
from dotenv import load_dotenv

from app.ai_client import LocalMockAI, available_models, make_ai_client
from app.agents.manager import get_manager

load_dotenv()

app = FastAPI(title="Older Friends AI Service", version="0.1.0")

# Development CORS (allow browser testing). Tighten in production.
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

# Mount static files for the simple web UI and uploads
app.mount("/static", StaticFiles(directory="app/static"), name="static")


class HealthSimple(BaseModel):
    status: str


class HealthDetailed(BaseModel):
    status: str
    services: dict


class ChatRequest(BaseModel):
    user_id: Optional[str]
    message: str


class ChatResponse(BaseModel):
    reply: str


def get_ai_client():
    # Use factory that chooses OpenAIClient if configured, otherwise LocalMockAI
    return make_ai_client()


async def require_api_key(authorization: str = Header(None)):
    """Require an API key via Authorization: Bearer <key> header when APP_API_KEY is set.

    If APP_API_KEY is not configured, allow access for local development.
    """
    app_key = os.getenv("APP_API_KEY")
    if not app_key:
        # no app key configured, allow access (dev mode)
        return True
    if not authorization:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Missing Authorization header")
    if not authorization.lower().startswith("bearer "):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid Authorization header")
    token = authorization.split(" ", 1)[1]
    if token != app_key:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Invalid API key")
    return True


@app.get("/api/v1/health", response_model=HealthSimple)
def health():
    return {"status": "ok"}


@app.get("/", include_in_schema=False)
def home():
    # serve the simple frontend
    return FileResponse("app/static/index.html")


@app.get("/api/v1/health/detailed", response_model=HealthDetailed)
def health_detailed():
    services = {
        "openai": os.getenv("OPENAI_API_KEY") is not None,
        "database": True,  # placeholder
    }
    return {"status": "ok", "services": services}


@app.post("/api/v1/ai/chat", response_model=ChatResponse)
async def ai_chat(req: ChatRequest, ai=Depends(get_ai_client), _=Depends(require_api_key)):
    reply = await ai.chat(req.user_id, req.message)
    return {"reply": reply}


@app.get("/api/v1/ai/models")
def models(_=Depends(require_api_key)):
    return {"models": available_models()}


class StoryRequest(BaseModel):
    theme: str
    length: Optional[int] = 300


class StoryResponse(BaseModel):
    story: str


@app.post("/api/v1/ai/story/generate", response_model=StoryResponse)
async def generate_story(req: StoryRequest, _=Depends(require_api_key)):
    manager = get_manager()
    agent = manager.get_story()
    res = await agent.handle({"theme": req.theme, "length": req.length})
    return {"story": res.get("story")}


@app.get("/api/v1/ai/story/themes")
def story_themes(_=Depends(require_api_key)):
    # Minimal set of themes; can be extended or loaded from config
    return {"themes": ["回忆","家庭","冒险","温情","历史"]}


class FriendChatRequest(BaseModel):
    user_id: Optional[str]
    message: str


class FriendChatResponse(BaseModel):
    reply: str


@app.post("/api/v1/ai/friend-chat", response_model=FriendChatResponse)
async def friend_chat(req: FriendChatRequest, _=Depends(require_api_key)):
    manager = get_manager()
    agent = manager.get_companion()
    res = await agent.handle({"user_id": req.user_id, "message": req.message})
    return {"reply": res.get("reply")}


class MemoryGuideMultiRequest(BaseModel):
    session_id: Optional[str]
    user_id: Optional[str]
    hint: Optional[str]
    history: Optional[list]

class MemoryGuideMultiResponse(BaseModel):
    guidance: str
    context: list
    final_memory: Optional[str]

@app.post("/api/v1/ai/memory-guide-multi", response_model=MemoryGuideMultiResponse)
async def memory_guide_multi(file: UploadFile | None = File(None), hint: str | None = Form(None), session_id: str | None = Form(None), user_id: str | None = Form(None), history: str | None = Form(None), _=Depends(require_api_key)):
    # Save uploaded file if present
    upload_path = None
    if file:
        uploads_dir = os.path.abspath("uploads")
        os.makedirs(uploads_dir, exist_ok=True)
        target = os.path.join(uploads_dir, file.filename)
        async with aiofiles.open(target, "wb") as f:
            await f.write(await file.read())
        upload_path = target
    # Parse history if provided (JSON string)
    import json
    history_list = []
    if history:
        try:
            history_list = json.loads(history)
        except Exception:
            history_list = []
    manager = get_manager()
    agent = manager.get_memory()
    res = await agent.handle({
        "session_id": session_id or user_id,
        "user_id": user_id,
        "image_path": upload_path,
        "hint": hint,
        "history": history_list
    })
    return {
        "guidance": res.get("guidance"),
        "context": res.get("context"),
        "final_memory": res.get("final_memory")
    }
