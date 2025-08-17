from typing import Protocol, Optional, List
import os

from app.clients.openai_client import OpenAIClient


class AIClient(Protocol):
    async def chat(self, user_id: Optional[str], message: str) -> str:
        ...

    async def generate_story(self, theme: str, length: int) -> str:
        ...


class LocalMockAI:
    async def chat(self, user_id: Optional[str], message: str) -> str:
        user = user_id or "anon"
        return f"(local-mock) 你好 {user}，我听到你说：{message}。我会陪着你。"

    async def generate_story(self, theme: str, length: int) -> str:
        return f"(local-mock) 这是一个关于 {theme} 的短故事，目标长度 {length} 字。"


def available_models() -> List[str]:
    """Return list of available models in this scaffold.

    To actually enable `gpt-5-mini` you must have OpenAI preview access and set
    USE_GPT5_PREVIEW=1 plus a valid OPENAI_API_KEY in the environment.
    """
    base = ["gpt-4o-mini"]
    if os.getenv("USE_GPT5_PREVIEW") in ("1", "true", "True") and os.getenv("OPENAI_API_KEY"):
        base.append("gpt-5-mini (preview)")
    return base


def make_ai_client():
    """Factory: return OpenAIClient if OPENAI_API_KEY present else LocalMockAI."""
    if os.getenv("OPENAI_API_KEY"):
        try:
            return OpenAIClient()
        except Exception:
            # If OpenAI client fails to initialize, fallback to local mock but log a message
            return LocalMockAI()
    return LocalMockAI()
