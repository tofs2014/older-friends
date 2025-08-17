import asyncio
import os
from httpx import AsyncClient
from app.main import app

import pytest


def _auth_headers():
    key = os.getenv("APP_API_KEY")
    if key:
        return {"Authorization": f"Bearer {key}"}
    return {}


@pytest.mark.asyncio
async def test_health():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get("/api/v1/health")
        assert r.status_code == 200
        assert r.json()["status"] == "ok"


@pytest.mark.asyncio
async def test_chat():
    headers = _auth_headers()
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.post("/api/v1/ai/chat", json={"message": "hello"}, headers=headers)
        assert r.status_code == 200
        data = r.json()
        assert "reply" in data


@pytest.mark.asyncio
async def test_models_and_themes():
    headers = _auth_headers()
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get('/api/v1/ai/models', headers=headers)
        assert r.status_code == 200
        assert 'models' in r.json()
        r = await ac.get('/api/v1/ai/story/themes', headers=headers)
        assert r.status_code == 200
        assert 'themes' in r.json()
