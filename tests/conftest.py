import asyncio
import sys
import pytest


@pytest.fixture(scope='session')
def event_loop():
    """Create an instance of the event loop for the session.

    On Windows, use SelectorEventLoopPolicy for compatibility.
    """
    if sys.platform.startswith('win'):
        try:
            asyncio.set_event_loop_policy(asyncio.WindowsSelectorEventLoopPolicy())
        except Exception:
            pass
    loop = asyncio.new_event_loop()
    yield loop
    loop.close()
