import pytest
from app.agents.manager import get_manager


@pytest.mark.asyncio
async def test_companion_agent_handle():
    manager = get_manager()
    companion = manager.get_companion()
    res = await companion.handle({"user_id": "u1", "message": "hi"})
    assert isinstance(res, dict)
    assert "reply" in res


@pytest.mark.asyncio
async def test_story_agent_handle():
    manager = get_manager()
    story = manager.get_story()
    res = await story.handle({"theme": "家庭", "length": 100})
    assert isinstance(res, dict)
    assert "story" in res
