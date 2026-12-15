"""Correlation / request ID middleware for HTTP endpoints (v1.1-http).

Accepts an incoming ``X-Request-ID`` header matching ``^[A-Za-z0-9._-]{1,64}$``;
generates a fresh hex UUID when absent or invalid. Attaches the resolved id to
``request.state.request_id`` and echoes ``X-Request-ID`` on every response.
"""

from __future__ import annotations

import re
import uuid

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

__all__ = ["REQUEST_ID_HEADER", "RequestIdMiddleware", "resolve_request_id"]

REQUEST_ID_HEADER = "X-Request-ID"
_VALID_REQUEST_ID_RE = re.compile(r"^[A-Za-z0-9._-]{1,64}$")


def resolve_request_id(raw: str | None) -> str:
    """Return validated incoming request id or generate a fresh UUIDv4 hex string."""
    candidate = (raw or "").strip()
    if candidate and _VALID_REQUEST_ID_RE.fullmatch(candidate):
        return candidate
    return uuid.uuid4().hex


class RequestIdMiddleware(BaseHTTPMiddleware):
    """Attach a validated/generated ``X-Request-ID`` to request state and HTTP response."""

    async def dispatch(self, request: Request, call_next):
        req_id = resolve_request_id(request.headers.get(REQUEST_ID_HEADER))
        request.state.request_id = req_id
        response = await call_next(request)
        response.headers[REQUEST_ID_HEADER] = req_id
        return response
