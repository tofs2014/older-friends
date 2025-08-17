import os
import pytest

pytestmark = pytest.mark.skipif(not os.getenv('OPENAI_API_KEY'), reason='OPENAI_API_KEY not set')

import asyncio
from app.clients.openai_client import OpenAIClient


@pytest.mark.asyncio
async def test_openai_client_chat_basic():
    client = OpenAIClient()
    resp = await client.chat(None, 'Say hello in Chinese in one sentence')
    assert isinstance(resp, str)
    assert len(resp) > 0
