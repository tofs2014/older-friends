
import os
import httpx
import base64
from typing import Optional

class OpenAIVisionClient:
    def __init__(self, api_key: Optional[str] = None, model: str = "gpt-4o"):
        self.api_key = api_key or os.getenv("OPENAI_API_KEY")
        self.model = model
        self.base = os.getenv("OPENAI_API_BASE") or "https://api.openai.com/v1"
        self.timeout = float(os.getenv("OPENAI_TIMEOUT", "30"))

    async def describe_image(self, image_path: str, prompt: Optional[str] = None) -> str:
        url = f"{self.base}/chat/completions"
        headers = {
            "Authorization": f"Bearer {self.api_key}",
            "Content-Type": "application/json",
        }
        with open(image_path, "rb") as img_file:
            image_bytes = img_file.read()
        image_b64 = base64.b64encode(image_bytes).decode("utf-8")
        messages = [
            {"role": "user", "content": [
                {"type": "text", "text": prompt or "请描述这张图片。"},
                {"type": "image_url", "image_url": {"url": f"data:image/jpeg;base64,{image_b64}"}}
            ]}
        ]
        payload = {
            "model": self.model,
            "messages": messages,
            "max_tokens": 512
        }
        async with httpx.AsyncClient(timeout=self.timeout) as client:
            resp = await client.post(url, json=payload, headers=headers)
            resp.raise_for_status()
            data = resp.json()
        try:
            return data["choices"][0]["message"]["content"].strip()
        except Exception:
            return str(data)
