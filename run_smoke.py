import asyncio
from httpx import AsyncClient
from app.main import app

async def smoke():
    async with AsyncClient(app=app, base_url="http://test") as ac:
        r = await ac.get('/api/v1/health')
        print('health', r.status_code, r.json())
        r = await ac.post('/api/v1/ai/chat', json={'message': 'hello'})
        print('chat', r.status_code, r.json())

if __name__ == '__main__':
    asyncio.run(smoke())
