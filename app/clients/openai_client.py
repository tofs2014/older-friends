import os
import httpx
from typing import Optional


class OpenAIClient:
    """Minimal OpenAI async client wrapper for chat-like calls.

    Behavior:
    - Uses OPENAI_API_KEY and optional OPENAI_API_BASE
    - Default model can be overridden with OPENAI_MODEL
    - Safe: raises RuntimeError if missing key; callers should handle httpx errors
    """

    def __init__(self):
        self.api_key = os.getenv("OPENAI_API_KEY")
        if not self.api_key:
            raise RuntimeError("OPENAI_API_KEY is required for OpenAIClient")
        self.base = os.getenv("OPENAI_API_BASE") or "https://api.openai.com/v1"
        self.model = os.getenv("OPENAI_MODEL") or os.getenv("OPENAI_DEFAULT_MODEL") or "gpt-4o-mini"
        # small timeout; callers can adjust via env if needed
        self.timeout = float(os.getenv("OPENAI_TIMEOUT", "30"))

    async def chat(self, user_id: Optional[str], message: str) -> str:
        url = f"{self.base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        payload = {
            "model": self.model,
            "messages": [{"role": "user", "content": message}],
        }
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(url, json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()
        # Try to extract a sensible text from response
        try:
            return data["choices"][0]["message"]["content"].strip()
        except Exception:
            # Fallback: return raw text-ish
            return data.get("choices", [{}])[0].get("text") or str(data)

    async def generate_story(self, theme: str, length: int) -> str:
        prompt = f"请为一位老年用户用温暖、平和的语气撰写一个关于“{theme}”的故事，目标长度约 {length} 字。"
        return await self.chat(None, prompt)
