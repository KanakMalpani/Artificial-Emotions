"""Pluggable rate-limit backends (in-memory default + optional Redis store)."""

from __future__ import annotations

import importlib
import math
import threading
import time
import uuid
from collections import defaultdict, deque
from typing import Any, Protocol

__all__ = [
    "InMemoryRateLimitStore",
    "RateLimitStore",
    "RedisRateLimitStore",
    "build_rate_limit_store",
]


class RateLimitStore(Protocol):
    """Protocol for sliding-window rate-limit / quota stores."""

    backend_name: str

    def check_limit(self, bucket: str, limit: int, window_s: float) -> int | None:
        """Return Retry-After seconds if ``bucket`` reached ``limit``, else ``None``."""
        ...

    def record_hit(self, bucket: str, window_s: float) -> None:
        """Record one accepted request hit into ``bucket``."""
        ...

    def ping(self) -> bool:
        """Return True when the store backend is healthy and reachable."""
        ...


class InMemoryRateLimitStore:
    """Thread-safe single-process sliding-window rate-limit store."""

    backend_name: str = "memory"

    def __init__(self) -> None:
        self._hits: dict[str, deque[float]] = defaultdict(deque)
        self._lock = threading.Lock()

    def check_limit(self, bucket: str, limit: int, window_s: float) -> int | None:
        now = time.monotonic()
        cutoff = now - window_s
        with self._lock:
            q = self._hits[bucket]
            while q and q[0] <= cutoff:
                q.popleft()
            if len(q) >= limit:
                return max(1, math.ceil(window_s - (now - q[0])))
        return None

    def record_hit(self, bucket: str, window_s: float) -> None:
        now = time.monotonic()
        cutoff = now - window_s
        with self._lock:
            q = self._hits[bucket]
            while q and q[0] <= cutoff:
                q.popleft()
            q.append(now)

    def ping(self) -> bool:
        return True


class RedisRateLimitStore:
    """Redis sorted-set sliding-window store with lazy client resolution.

    Accepts either a Redis ``url`` (``CURIOSITY_REDIS_URL``) or an injected
    ``client`` implementing ``zremrangebyscore``, ``zcard``, ``zrange``,
    ``zadd``, ``expire``, and ``ping`` for deterministic unit tests.
    """

    backend_name: str = "redis"

    def __init__(
        self,
        *,
        url: str | None = None,
        client: Any = None,
        key_prefix: str = "ae:rl:",
    ) -> None:
        self._url = (url or "").strip() or None
        self._client = client
        self._prefix = key_prefix

    def _get_client(self) -> Any:
        if self._client is not None:
            return self._client
        if not self._url:
            raise RuntimeError("CURIOSITY_REDIS_URL is required when no Redis client is provided")
        redis_mod = importlib.import_module("redis")
        self._client = redis_mod.Redis.from_url(
            self._url,
            decode_responses=True,
            socket_connect_timeout=1.0,
            socket_timeout=1.0,
        )
        return self._client

    def _key(self, bucket: str) -> str:
        return f"{self._prefix}{bucket}"

    def check_limit(self, bucket: str, limit: int, window_s: float) -> int | None:
        client = self._get_client()
        key = self._key(bucket)
        now = time.time()
        cutoff = now - window_s
        client.zremrangebyscore(key, "-inf", cutoff)
        count = int(client.zcard(key))
        if count >= limit:
            oldest = client.zrange(key, 0, 0, withscores=True)
            if oldest:
                oldest_ts = float(oldest[0][1])
                return max(1, math.ceil(window_s - (now - oldest_ts)))
            return max(1, math.ceil(window_s))
        return None

    def record_hit(self, bucket: str, window_s: float) -> None:
        client = self._get_client()
        key = self._key(bucket)
        now = time.time()
        member = f"{now:.6f}:{uuid.uuid4().hex[:8]}"
        client.zadd(key, {member: now})
        client.expire(key, max(1, int(math.ceil(window_s)) + 5))

    def ping(self) -> bool:
        try:
            return bool(self._get_client().ping())
        except Exception:  # noqa: BLE001
            return False


def build_rate_limit_store(url: str | None = None) -> RateLimitStore:
    """Return a Redis store when ``url`` is configured, else in-memory."""
    cleaned = (url or "").strip() or None
    if cleaned:
        return RedisRateLimitStore(url=cleaned)
    return InMemoryRateLimitStore()
