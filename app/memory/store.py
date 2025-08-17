from typing import List, Dict, Any
import uuid


class MemoryStore:
    """Very small in-memory memory store for dev/testing.

    Stores simple text memories per user and supports substring-based retrieval.
    This is a stub for a real vector DB and embeddings.
    """

    def __init__(self):
        # maps user_id to list of memory records
        self._store: Dict[str, List[Dict[str, Any]]] = {}

    def add_memory(self, user_id: str, text: str) -> str:
        rec = {"id": str(uuid.uuid4()), "text": text}
        self._store.setdefault(user_id or "anon", []).append(rec)
        return rec["id"]

    def retrieve(self, user_id: str, query: str, limit: int = 3) -> List[Dict[str, Any]]:
        # naive substring match ranking
        records = self._store.get(user_id or "anon", [])
        scored = []
        q = (query or "").lower()
        for r in records:
            text = r.get("text", "").lower()
            score = 1.0 if q and q in text else 0.0
            # boost by length of overlap
            if q and score > 0:
                score += min(1.0, len(q) / max(1, len(text)))
            scored.append((score, r))
        scored.sort(key=lambda x: x[0], reverse=True)
        return [r for s, r in scored[:limit] if s > 0]


# global singleton for the running process
_GLOBAL_STORE: MemoryStore = None


def get_memory_store() -> MemoryStore:
    global _GLOBAL_STORE
    if _GLOBAL_STORE is None:
        _GLOBAL_STORE = MemoryStore()
    return _GLOBAL_STORE
