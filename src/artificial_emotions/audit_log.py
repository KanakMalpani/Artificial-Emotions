"""Opt-in JSONL audit of HTTP/MCP tool names + status (stdlib-only).

Default **off**. Set ``CURIOSITY_AUDIT_LOG`` to a file path to append one JSON
object per line. Records are an allowlist (``ts``, ``channel``, ``name``,
``status``) — never request/response bodies, headers, query strings, or keys.

A local operator log for ``emotions serve`` / ``emotions-mcp``, not a SIEM.
"""

from __future__ import annotations

import json
import re
import threading
from datetime import UTC, datetime
from pathlib import Path

from artificial_emotions.config import audit_log_path

__all__ = ["record_audit"]

_LOCK = threading.Lock()
_NAME_MAX = 256
_CHANNELS = frozenset({"http", "mcp"})
_MCP_STATUS = frozenset({"ok", "error"})


def record_audit(*, channel: str, name: str, status: int | str) -> None:
    """Append one allowlisted JSONL event. No-op when unset or on I/O failure."""
    dest = audit_log_path()
    if not dest:
        return
    if channel not in _CHANNELS:
        return
    name_s = re.sub(r"[\x00-\x1f\x7f]+", " ", str(name)).strip()
    if not name_s:
        return
    if len(name_s) > _NAME_MAX:
        name_s = name_s[:_NAME_MAX]
    if isinstance(status, bool) or not isinstance(status, int | str):
        return
    if isinstance(status, int):
        status_out: int | str = status
    elif status in _MCP_STATUS:
        status_out = status
    else:
        return
    event = {
        "ts": datetime.now(UTC).strftime("%Y-%m-%dT%H:%M:%SZ"),
        "channel": channel,
        "name": name_s,
        "status": status_out,
    }
    line = json.dumps(event, separators=(",", ":"), ensure_ascii=True) + "\n"
    try:
        path = Path(dest)
        if path.is_symlink():
            return
        path.parent.mkdir(parents=True, exist_ok=True)
        with _LOCK:
            if path.is_symlink():
                return
            with path.open("a", encoding="utf-8", newline="\n") as fh:
                fh.write(line)
                fh.flush()
    except OSError:
        return
