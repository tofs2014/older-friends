from app.memory.store import get_memory_store


def test_memory_store_add_and_retrieve():
    store = get_memory_store()
    uid = "test-user"
    store.add_memory(uid, "我的猫叫小白")
    store.add_memory(uid, "小时候喜欢看海")
    found = store.retrieve(uid, "猫")
    assert isinstance(found, list)
    assert len(found) >= 1
    assert "猫" in found[0]["text"]
