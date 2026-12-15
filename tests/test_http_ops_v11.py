"""Tests for v1.1-http ops: X-Request-ID, pluggable RateLimitStore, fail-closed/open, and /ready."""

from __future__ import annotations

import time

from fastapi import FastAPI
from fastapi.testclient import TestClient

from artificial_emotions.api import create_app
from artificial_emotions.api_pkg.rate_limit import (
    ERR_RATE_LIMIT_BACKEND_UNAVAILABLE,
    RateLimitMiddleware,
)
from artificial_emotions.api_pkg.rate_limit_store import (
    InMemoryRateLimitStore,
    RedisRateLimitStore,
    build_rate_limit_store,
)
from artificial_emotions.api_pkg.request_id import REQUEST_ID_HEADER
from artificial_emotions.config import clear_config_cache, rate_limit_fail_open, redis_url


class _FakeRedisClient:
    """Minimal in-memory Redis ZSET double for RedisRateLimitStore tests."""

    def __init__(self, *, healthy: bool = True, fail_ops: bool = False) -> None:
        self.healthy = healthy
        self.fail_ops = fail_ops
        self._zsets: dict[str, dict[str, float]] = {}
        self.expiries: dict[str, int] = {}

    def zremrangebyscore(self, key: str, _min_s: str | float, max_s: float) -> int:
        if self.fail_ops:
            raise ConnectionError("redis down")
        bucket = self._zsets.get(key)
        if not bucket:
            return 0
        max_val = float(max_s)
        to_del = [m for m, s in bucket.items() if s <= max_val]
        for m in to_del:
            del bucket[m]
        return len(to_del)

    def zcard(self, key: str) -> int:
        if self.fail_ops:
            raise ConnectionError("redis down")
        return len(self._zsets.get(key, {}))

    def zrange(self, key: str, start: int, stop: int, *, withscores: bool = False):
        if self.fail_ops:
            raise ConnectionError("redis down")
        items = sorted(self._zsets.get(key, {}).items(), key=lambda kv: kv[1])
        end = len(items) if stop == -1 else stop + 1
        sliced = items[start:end]
        return sliced if withscores else [m for m, _ in sliced]

    def zadd(self, key: str, mapping: dict[str, float]) -> int:
        if self.fail_ops:
            raise ConnectionError("redis down")
        bucket = self._zsets.setdefault(key, {})
        bucket.update({str(k): float(v) for k, v in mapping.items()})
        return len(mapping)

    def expire(self, key: str, ttl: int) -> bool:
        if self.fail_ops:
            raise ConnectionError("redis down")
        self.expiries[key] = int(ttl)
        return True

    def ping(self) -> bool:
        if not self.healthy:
            raise ConnectionError("ping failed")
        return True


class _RaisingStore:
    backend_name = "broken"

    def check_limit(self, bucket: str, limit: int, window_s: float) -> int | None:
        raise RuntimeError("backend unreachable")

    def record_hit(self, bucket: str, window_s: float) -> None:
        raise RuntimeError("backend unreachable")

    def ping(self) -> bool:
        return False


def test_request_id_generation_echo_sanitization_and_error_responses(monkeypatch):
    monkeypatch.setenv("CURIOSITY_API_KEY", "test-secret")
    monkeypatch.setenv("CURIOSITY_API_RATE_LIMIT_PER_MINUTE", "2")
    monkeypatch.delenv("CURIOSITY_REDIS_URL", raising=False)
    clear_config_cache()
    client = TestClient(create_app())

    # 1. Valid incoming X-Request-ID is echoed on 200
    r_ok = client.get("/health", headers={REQUEST_ID_HEADER: "req-abc_123.xyz"})
    assert r_ok.status_code == 200
    assert r_ok.headers[REQUEST_ID_HEADER] == "req-abc_123.xyz"

    # 2. Missing X-Request-ID is generated
    r_gen = client.get("/health")
    assert r_gen.status_code == 200
    gen_id = r_gen.headers.get(REQUEST_ID_HEADER)
    assert gen_id and len(gen_id) == 32

    # 3. Invalid X-Request-ID is replaced (not echoed), even on 401
    r_401 = client.get("/v1/domains", headers={REQUEST_ID_HEADER: "bad id!\r\n"})
    assert r_401.status_code == 401
    rid_401 = r_401.headers.get(REQUEST_ID_HEADER)
    assert rid_401 and rid_401 != "bad id!\r\n" and len(rid_401) == 32

    # 4. Present on 429 rate-limited response (r_401 was hit #1, next auth call is hit #2)
    auth = {"X-API-Key": "test-secret", REQUEST_ID_HEADER: "trace-429"}
    assert client.get("/v1/domains", headers=auth).status_code == 200
    r_429 = client.get("/v1/domains", headers=auth)
    assert r_429.status_code == 429
    assert r_429.headers[REQUEST_ID_HEADER] == "trace-429"


def test_in_memory_rate_limit_store_sliding_window():
    store = InMemoryRateLimitStore()
    assert store.ping() is True
    assert store.check_limit("b1", 2, 1.0) is None
    store.record_hit("b1", 1.0)
    assert store.check_limit("b1", 2, 1.0) is None
    store.record_hit("b1", 1.0)
    retry = store.check_limit("b1", 2, 1.0)
    assert retry is not None and retry >= 1


def test_redis_rate_limit_store_with_fake_client():
    fake = _FakeRedisClient(healthy=True)
    store = RedisRateLimitStore(client=fake)
    assert store.backend_name == "redis"
    assert store.ping() is True

    # Two hits under limit=2 allowed; 3rd returns Retry-After >= 1
    assert store.check_limit("host:127.0.0.1", 2, 60.0) is None
    store.record_hit("host:127.0.0.1", 60.0)
    time.sleep(0.01)
    assert store.check_limit("host:127.0.0.1", 2, 60.0) is None
    store.record_hit("host:127.0.0.1", 60.0)

    retry = store.check_limit("host:127.0.0.1", 2, 60.0)
    assert retry is not None and 1 <= retry <= 60
    assert fake.expiries["ae:rl:host:127.0.0.1"] >= 60

    fake.healthy = False
    assert store.ping() is False


def test_rate_limit_fail_closed_vs_fail_open(monkeypatch):
    monkeypatch.delenv("CURIOSITY_API_KEY", raising=False)
    monkeypatch.delenv("CURIOSITY_RATE_LIMIT_FAIL_OPEN", raising=False)
    clear_config_cache()
    assert rate_limit_fail_open() is False

    app_closed = FastAPI()

    @app_closed.get("/v1/ping")
    def _ping_closed():
        return {"ok": True}

    app_closed.add_middleware(RateLimitMiddleware, limit=5, store=_RaisingStore())
    r_503 = TestClient(app_closed).get("/v1/ping")
    assert r_503.status_code == 503
    assert r_503.json()["error"]["code"] == ERR_RATE_LIMIT_BACKEND_UNAVAILABLE

    monkeypatch.setenv("CURIOSITY_RATE_LIMIT_FAIL_OPEN", "1")
    clear_config_cache()
    assert rate_limit_fail_open() is True
    r_200 = TestClient(app_closed).get("/v1/ping")
    assert r_200.status_code == 200
    assert r_200.json() == {"ok": True}


def test_health_and_ready_with_redis_backend_state(monkeypatch):
    secret_redis = "redis://user:super-secret-pass@redis.internal:6379/2"
    monkeypatch.setenv("CURIOSITY_REDIS_URL", secret_redis)
    monkeypatch.delenv("CURIOSITY_API_KEY", raising=False)
    clear_config_cache()
    assert redis_url() == secret_redis

    app = create_app()
    fake_store = RedisRateLimitStore(client=_FakeRedisClient(healthy=True))
    app.state.rate_limit_store = fake_store
    app.state.rate_limit_backend = fake_store.backend_name

    client = TestClient(app)
    r_health = client.get("/health")
    assert r_health.status_code == 200
    body = r_health.json()
    assert body["rate_limit_backend"] == "redis"
    assert "super-secret-pass" not in r_health.text
    assert "redis.internal" not in r_health.text

    r_ready_ok = client.get("/ready")
    assert r_ready_ok.status_code == 200
    assert r_ready_ok.json()["checks"]["rate_limit_store"] is True

    # Degrade Redis ping() -> /ready must return 503
    fake_store._client.healthy = False
    r_ready_bad = client.get("/ready")
    assert r_ready_bad.status_code == 503
    assert r_ready_bad.json()["ready"] is False
    assert r_ready_bad.json()["checks"]["rate_limit_store"] is False

    # build_rate_limit_store selects memory vs redis cleanly without eagerly connecting
    assert isinstance(build_rate_limit_store(None), InMemoryRateLimitStore)
    assert isinstance(build_rate_limit_store("redis://localhost:6379/0"), RedisRateLimitStore)
