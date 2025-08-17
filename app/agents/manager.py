from typing import Optional
from app.ai_client import make_ai_client
from app.agents.companion_agent import CompanionAgent
from app.agents.memory_agent import MemoryAgent
from app.agents.story_agent import StoryAgent


class AgentManager:
    def __init__(self):
        # create a shared AI client instance for agents
        self.ai = make_ai_client()
        from os import getenv
        openai_key = getenv("OPENAI_API_KEY")
        self.companion = CompanionAgent(ai=self.ai)
        self.memory = MemoryAgent(ai=self.ai, api_key=openai_key)
        self.story = StoryAgent(ai=self.ai)

    def get_companion(self):
        return self.companion

    def get_memory(self):
        return self.memory

    def get_story(self):
        return self.story


# singleton manager
_manager: Optional[AgentManager] = None


def get_manager() -> AgentManager:
    global _manager
    if _manager is None:
        _manager = AgentManager()
    return _manager
