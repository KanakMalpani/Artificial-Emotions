"""Opt-in JSONL audit of HTTP/MCP tool names + status.

Default **off**. Set ``CURIOSITY_AUDIT_LOG`` to a file path to append one JSON
object per line. Records are an allowlist (``ts``, ``channel``, ``name``,
``status``) — never request/response bodies, headers, query strings, or keys.

A local operator log for ``emotions serve`` / ``emotions-mcp``, not a SIEM.
"""

from __future__ import annotations

from fastapi import Request
from starlette.middleware.base import BaseHTTPMiddleware

from artificial_emotions.api_pkg.security import is_auth_open_path, normalize_request_path
from artificial_emotions.audit_log import record_audit
from artificial_emotions.config import audit_log_path

__all__ = ["AuditMiddleware", "record_audit"]


class AuditMiddleware(BaseHTTPMiddleware):
    """Log HTTP method+path and status when ``CURIOSITY_AUDIT_LOG`` is set.

    Probe/open paths match the auth open list and are skipped. Query strings
    and bodies are never recorded. Outermost so 401/429 still appear.
    """

    async def dispatch(self, request: Request, call_next):
        if not audit_log_path():
            return await call_next(request)
        if is_auth_open_path(request.url.path):
            return await call_next(request)
        path = normalize_request_path(request.url.path)
        name = f"{request.method} {path}"
        try:
            response = await call_next(request)
        except Exception:
            record_audit(channel="http", name=name, status=500)
            raise
        record_audit(channel="http", name=name, status=int(response.status_code))
        return response
