from typing import Optional
from app.ai_client import LocalMockAI
from app.memory.store import get_memory_store
from app.clients.openai_vision_client import OpenAIVisionClient


class MemoryAgent:
    def __init__(self, ai=None, api_key: Optional[str] = None):
        self.ai = ai or LocalMockAI()
        self.store = get_memory_store()
        self.vision_client = OpenAIVisionClient(api_key) if api_key else None
        self.sessions = {}  # session_id -> list of (user, system) messages

    async def handle(self, payload: dict) -> dict:
        # payload expected: {"session_id": str, "user_id": str, "image_path": str | None, "hint": str | None, "history": list}
        session_id = payload.get("session_id") or payload.get("user_id") or "anon"
        hint = payload.get("hint") or "看起来像一件熟悉的物品"
        image_path = payload.get("image_path")
        history = payload.get("history") or []
        # Step 1: 图片识别
        image_desc = None
        if image_path and self.vision_client:
            image_desc = await self.vision_client.describe_image(image_path, hint)
        # Step 2: 多轮上下文
        if session_id not in self.sessions:
            self.sessions[session_id] = []
        if image_desc:
            self.sessions[session_id].append({"user": hint, "system": image_desc})
        else:
            self.sessions[session_id].append({"user": hint, "system": None})
        # Step 3: 生成引导语
        if image_desc:
            guidance = f"根据图片内容：{image_desc}，请分享您的美好回忆。"
        else:
            guidance = f"(agent) 基于提示：{hint}。我可以继续问一些问题来帮助回忆。"
        return {
            "guidance": guidance,
            "context": self.sessions[session_id],
            "final_memory": None
        }
