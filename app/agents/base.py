from typing import Protocol, Any


class Agent(Protocol):
    async def handle(self, payload: Any) -> Any:
        ...
