from typing import Optional
from app.ai_client import LocalMockAI


class StoryAgent:
    def __init__(self, ai=None):
        self.ai = ai or LocalMockAI()

    async def handle(self, payload: dict) -> dict:
        theme = payload.get("theme") or "温暖的回忆"
        length = payload.get("length") or 300
        story = await self.ai.generate_story(theme, length)
        return {"story": story}
