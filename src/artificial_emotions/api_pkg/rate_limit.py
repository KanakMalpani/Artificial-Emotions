"""Sliding-window rate limit and optional per-key quota middleware (v1.1-http).

Supports an in-process default store (``InMemoryRateLimitStore``) or a shared
external backend (``RedisRateLimitStore`` via ``CURIOSITY_REDIS_URL``).
When the store raises, middleware fails closed (HTTP 503
``rate_limit_backend_unavailable``) by default unless
``CURIOSITY_RATE_LIMIT_FAIL_OPEN=1``.
"""

from __future__ import annotations

import hashlib

from fastapi import Request
from fastapi.responses import JSONResponse
from starlette.middleware.base import BaseHTTPMiddleware

from artificial_emotions.api_pkg.rate_limit_store import (
    InMemoryRateLimitStore,
    RateLimitStore,
)
from artificial_emotions.api_pkg.security import (
    is_auth_open_path,
    matching_configured_key,
    provided_api_key,
)
from artificial_emotions.config import (
    api_quota_requests,
    api_quota_window_s,
    api_rate_limit_per_minute,
    configured_api_keys,
    rate_limit_fail_open,
)
from artificial_emotions.errors import ERR_QUOTA_EXCEEDED, ERR_RATE_LIMITED, error_payload
from artificial_emotions.logutil import get_logger

__all__ = ["ERR_RATE_LIMIT_BACKEND_UNAVAILABLE", "RateLimitMiddleware"]

ERR_RATE_LIMIT_BACKEND_UNAVAILABLE = "rate_limit_backend_unavailable"

_WINDOW_S = 60.0
_QUOTA_BUCKET_PREFIX = b"curiosity-quota:"
logger = get_logger("api.rate_limit")


def _quota_bucket(api_key: str) -> str:
    """Stable hashed quota bucket id — never store the raw key."""
    return "quota:" + hashlib.sha256(_QUOTA_BUCKET_PREFIX + api_key.encode("utf-8")).hexdigest()


class RateLimitMiddleware(BaseHTTPMiddleware):
    """Reject excess host bursts (429 ``rate_limited``) and per-key budgets (429 ``quota_exceeded``)."""

    def __init__(
        self,
        app,
        *,
        limit: int | None = None,
        window_s: float = _WINDOW_S,
        quota_requests: int | None = None,
        quota_window_s: float | None = None,
        store: RateLimitStore | None = None,
        fail_open: bool | None = None,
    ) -> None:
        super().__init__(app)
        self._limit = api_rate_limit_per_minute() if limit is None else int(limit)
        self._window_s = float(window_s)
        self._quota_requests = (
            api_quota_requests() if quota_requests is None else max(0, int(quota_requests))
        )
        self._quota_window_s = float(
            api_quota_window_s() if quota_window_s is None else quota_window_s
        )
        self._store: RateLimitStore = store if store is not None else InMemoryRateLimitStore()
        self._fail_open_override = fail_open

    def _should_fail_open(self) -> bool:
        if self._fail_open_override is not None:
            return self._fail_open_override
        return rate_limit_fail_open()

    def _limited_response(
        self,
        *,
        code: str,
        message: str,
        limit: int,
        window_s: float,
        retry_after: int,
        scope: str,
    ) -> JSONResponse:
        return JSONResponse(
            status_code=429,
            headers={"Retry-After": str(retry_after)},
            content=error_payload(
                code,
                message,
                details={
                    "limit": limit,
                    "window_s": int(window_s),
                    "retry_after": retry_after,
                    "scope": scope,
                },
            ),
        )

    async def dispatch(self, request: Request, call_next):
        # Match auth open list: probes and docs must stay reachable under load.
        if is_auth_open_path(request.url.path):
            return await call_next(request)

        rate_on = self._limit > 0
        quota_on = self._quota_requests > 0
        if not rate_on and not quota_on:
            return await call_next(request)

        matched_key: str | None = None
        if quota_on:
            keys = configured_api_keys()
            if keys:
                matched_key = matching_configured_key(provided_api_key(request), keys)

        host = request.client.host if request.client else "unknown"
        host_bucket = f"host:{host}"
        quota_bucket = _quota_bucket(matched_key) if matched_key is not None else None

        try:
            if rate_on:
                retry_after = self._store.check_limit(host_bucket, self._limit, self._window_s)
                if retry_after is not None:
                    return self._limited_response(
                        code=ERR_RATE_LIMITED,
                        message=(
                            f"Rate limit exceeded ({self._limit} requests per "
                            f"{int(self._window_s)}s). Retry after "
                            f"{retry_after}s, or set "
                            "CURIOSITY_API_RATE_LIMIT_PER_MINUTE=0 to disable."
                        ),
                        limit=self._limit,
                        window_s=self._window_s,
                        retry_after=retry_after,
                        scope="client_host",
                    )

            if quota_bucket is not None:
                retry_after = self._store.check_limit(
                    quota_bucket,
                    self._quota_requests,
                    self._quota_window_s,
                )
                if retry_after is not None:
                    return self._limited_response(
                        code=ERR_QUOTA_EXCEEDED,
                        message=(
                            f"Per-key quota exceeded ({self._quota_requests} requests per "
                            f"{int(self._quota_window_s)}s). Retry after "
                            f"{retry_after}s, or unset CURIOSITY_API_QUOTA_REQUESTS "
                            "to disable."
                        ),
                        limit=self._quota_requests,
                        window_s=self._quota_window_s,
                        retry_after=retry_after,
                        scope="api_key",
                    )

            if rate_on:
                self._store.record_hit(host_bucket, self._window_s)
            if quota_bucket is not None:
                self._store.record_hit(quota_bucket, self._quota_window_s)
        except Exception as exc:  # noqa: BLE001
            logger.warning(
                "Rate-limit backend (%s) error: %s",
                self._store.backend_name,
                exc,
            )
            if self._should_fail_open():
                return await call_next(request)
            return JSONResponse(
                status_code=503,
                content=error_payload(
                    ERR_RATE_LIMIT_BACKEND_UNAVAILABLE,
                    "Rate-limit backend unavailable; failing closed.",
                    details={"backend": self._store.backend_name},
                ),
            )

        return await call_next(request)
