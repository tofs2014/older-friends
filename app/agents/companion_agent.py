from typing import Optional
from app.ai_client import LocalMockAI
from app.memory.store import get_memory_store


class CompanionAgent:
    def __init__(self, ai=None):
        self.ai = ai or LocalMockAI()
        self.store = get_memory_store()

    async def handle(self, payload: dict) -> dict:
        # payload expected: {"user_id": str, "message": str}
        user = payload.get("user_id") or "anon"
        message = payload.get("message")
        # record the user's message into memory store as short-term memory
        if message:
            self.store.add_memory(user, message)
        reply = await self.ai.chat(user, message)
        # record reply as well
        if reply:
            self.store.add_memory(user, reply)
        return {"reply": reply}
