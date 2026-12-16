from services import cache as cache_module
from services.cache import TTLCache


def test_cache_returns_stored_value_before_ttl_expires(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(cache_module.time, "time", lambda: now[0])
    cache = TTLCache(ttl_seconds=60)

    cache.set("london", {"temp": 12})
    now[0] += 59

    assert cache.get("london") == {"temp": 12}


def test_cache_returns_none_after_ttl_expires(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(cache_module.time, "time", lambda: now[0])
    cache = TTLCache(ttl_seconds=60)

    cache.set("london", {"temp": 12})
    now[0] += 61

    assert cache.get("london") is None


def test_cache_drops_expired_entry_from_store(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(cache_module.time, "time", lambda: now[0])
    cache = TTLCache(ttl_seconds=60)

    cache.set("london", 1)
    now[0] += 61
    cache.get("london")

    assert "london" not in cache._store


def test_cache_returns_none_for_missing_key():
    assert TTLCache().get("paris") is None


def test_cache_set_overwrites_value_and_refreshes_ttl(monkeypatch):
    now = [1000.0]
    monkeypatch.setattr(cache_module.time, "time", lambda: now[0])
    cache = TTLCache(ttl_seconds=60)

    cache.set("london", "old")
    now[0] += 50
    cache.set("london", "new")
    now[0] += 50

    assert cache.get("london") == "new"
