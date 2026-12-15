"""Central environment / runtime configuration.

All public env knobs live here so operators and agents have one place to look.
Sensitive values are never logged.

Env reference (see also ``.env.example``)::

    LLM_API_KEY / OPENAI_API_KEY
    LLM_BASE_URL / OPENAI_BASE_URL
    LLM_MODEL / OPENAI_MODEL
    LLM_JUDGE_MODEL / LLM_JUDGE_MODELS
    LLM_JSON_MODE
    LLM_TIMEOUT_S          — chat completion timeout (default 90)
    CURIOSITY_API_KEY / ARTIFICIAL_CURIOSITY_API_KEY / CURIOSITY_API_KEYS
    CURIOSITY_CORS_ORIGINS — comma list; default empty (deny). Opt-in e.g. http://127.0.0.1:3000
    CURIOSITY_API_RATE_LIMIT_PER_MINUTE — HTTP soft limit per client host (default 60; 0 disables)
    CURIOSITY_API_QUOTA_REQUESTS — per-key HTTP budget (unset/0 = no quota, local DX)
    CURIOSITY_API_QUOTA_WINDOW_S — quota sliding window seconds (default 86400; ignored when quota off)
    CURIOSITY_AUDIT_LOG — opt-in JSONL path (HTTP/MCP names + status; default off; never bodies)
    CURIOSITY_HOST / CURIOSITY_PORT — serve defaults (loopback)
    CURIOSITY_ALLOW_NONLOCAL_BIND — 1/true/yes/on to allow 0.0.0.0 / non-loopback
    CURIOSITY_MCP_TIER     — MCP tool tier (core|investigate|affect|research|full)
    CURIOSITY_NO_MEMORY    — set to 1 to disable PersistentMemory read/write
    CURIOSITY_MEMORY_PATH  — optional override for ~/.artificial_emotions/memory.json
    CURIOSITY_TEMPERAMENT_PATH — optional override for ~/.artificial_emotions/temperament.toml
    OPENALEX_MAILTO
    S2_API_KEY / SEMANTIC_SCHOLAR_API_KEY
    LITERATURE_TIMEOUT_S   — literature HTTP timeout (default 12)
"""

from __future__ import annotations

import ipaddress
import os
from dataclasses import dataclass
from functools import lru_cache


def _env(name: str, default: str = "") -> str:
    return (os.environ.get(name) or default).strip()


def _env_float(name: str, default: float) -> float:
    raw = _env(name)
    if not raw:
        return default
    try:
        return float(raw)
    except ValueError:
        return default


def _env_int(name: str, default: int) -> int:
    raw = _env(name)
    if not raw:
        return default
    try:
        return int(raw)
    except ValueError:
        return default


def configured_api_keys() -> set[str]:
    """Opt-in HTTP API keys. Empty → auth disabled (local demos)."""
    keys: set[str] = set()
    for name in ("CURIOSITY_API_KEY", "ARTIFICIAL_CURIOSITY_API_KEY"):
        v = _env(name)
        if v:
            keys.add(v)
    multi = _env("CURIOSITY_API_KEYS")
    if multi:
        keys.update(k.strip() for k in multi.split(",") if k.strip())
    return keys


def cors_origins() -> list[str]:
    """CORS allow list. Default empty (deny). Opt-in via ``CURIOSITY_CORS_ORIGINS``."""
    raw = _env("CURIOSITY_CORS_ORIGINS", "")
    if not raw:
        return []
    if raw == "*":
        return ["*"]
    return [o.strip() for o in raw.split(",") if o.strip()]


def api_rate_limit_per_minute() -> int:
    """Per-client HTTP requests per 60s window. ``0`` disables. Default 60."""
    return max(0, _env_int("CURIOSITY_API_RATE_LIMIT_PER_MINUTE", 60))


def audit_log_path() -> str | None:
    """Opt-in JSONL path for HTTP/MCP name+status audit. Unset/empty → off."""
    raw = _env("CURIOSITY_AUDIT_LOG")
    return raw or None


def api_quota_requests() -> int:
    """Per-key HTTP request budget. ``0`` / unset disables (local DX unchanged)."""
    return max(0, _env_int("CURIOSITY_API_QUOTA_REQUESTS", 0))


def api_quota_window_s() -> int:
    """Sliding window for ``CURIOSITY_API_QUOTA_REQUESTS``. Default 86400s.

    ``0`` or invalid values fall back to 86400. Ignored when the quota is off.
    """
    raw = max(0, _env_int("CURIOSITY_API_QUOTA_WINDOW_S", 86400))
    return raw if raw > 0 else 86400


def _env_truthy(name: str) -> bool:
    return _env(name).lower() in {"1", "true", "yes", "on"}


def serve_host() -> str:
    """Bind host for ``emotions serve``. Default ``127.0.0.1``."""
    return _env("CURIOSITY_HOST", "127.0.0.1") or "127.0.0.1"


def serve_port() -> int:
    """Bind port for ``emotions serve``. Default 8000. Out-of-range → 8000."""
    raw = int(_env_float("CURIOSITY_PORT", 8000))
    if raw <= 0 or raw > 65535:
        return 8000
    return raw


def resolve_serve_bind(host: str | None, port: int | None) -> tuple[str, int]:
    """CLI ``--host`` / ``--port`` override env; empty host falls back to env."""
    resolved_host = (host or "").strip() or serve_host()
    resolved_port = port if port is not None else serve_port()
    return resolved_host, resolved_port


def allow_nonlocal_bind() -> bool:
    """Opt-in for non-loopback binds (``0.0.0.0``, ``::``, LAN). Default off."""
    return _env_truthy("CURIOSITY_ALLOW_NONLOCAL_BIND")


def redis_url() -> str | None:
    """Optional Redis URL (``CURIOSITY_REDIS_URL``) for shared rate-limit state."""
    raw = _env("CURIOSITY_REDIS_URL")
    return raw or None


def rate_limit_fail_open() -> bool:
    """If True, allow requests through when the rate-limit backend fails (default False)."""
    return _env_truthy("CURIOSITY_RATE_LIMIT_FAIL_OPEN")


def bind_is_loopback(host: str) -> bool:
    """True for loopback IPs and ``localhost``. ``0.0.0.0`` / ``::`` are not."""
    raw = (host or "").strip().strip("[]")
    if not raw:
        return False
    if raw.lower().rstrip(".") == "localhost":
        return True
    try:
        ip = ipaddress.ip_address(raw)
    except ValueError:
        return False
    return bool(ip.is_loopback)


def refuse_nonlocal_bind_reason(host: str) -> str | None:
    """Refusal text when ``emotions serve`` would bind beyond loopback without opt-in.

    Direct ``uvicorn --host 0.0.0.0`` bypasses this CLI guard — that is residual
    operator risk, not TLS or a WAF.
    """
    if bind_is_loopback(host) or allow_nonlocal_bind():
        return None
    return (
        f"Refusing non-loopback bind {host!r}. `emotions serve` defaults to "
        "127.0.0.1. To bind 0.0.0.0 or another non-local address, set "
        "CURIOSITY_ALLOW_NONLOCAL_BIND=1 and set CURIOSITY_API_KEY before "
        "exposing the port. This is still plaintext local-v1 HTTP — not TLS, "
        "not a WAF, not multi-tenant, and not production. See "
        "docs/THREAT_MODEL.md. Direct `uvicorn --host 0.0.0.0` bypasses this "
        "CLI guard."
    )


@dataclass(frozen=True)
class AppConfig:
    """Resolved runtime settings (non-secret summary safe to expose in /health)."""

    api_keys_configured: bool = False
    cors_origins: tuple[str, ...] = ()
    api_rate_limit_per_minute: int = 60
    api_quota_requests: int = 0
    api_quota_window_s: int = 86400
    audit_log_enabled: bool = False
    host: str = "127.0.0.1"
    port: int = 8000
    llm_timeout_s: float = 90.0
    literature_timeout_s: float = 12.0
    openalex_mailto: str = "curiosity@localhost"
    s2_configured: bool = False
    version: str = "1.0.1"  # mirrored from package __version__ via get_config()

    @property
    def api_auth_required(self) -> bool:
        return self.api_keys_configured


@lru_cache(maxsize=1)
def get_config() -> AppConfig:
    """Cached snapshot of env-backed settings. Call ``clear_config_cache`` in tests."""
    from artificial_emotions import __version__

    keys = configured_api_keys()
    return AppConfig(
        api_keys_configured=bool(keys),
        cors_origins=tuple(cors_origins()),
        api_rate_limit_per_minute=api_rate_limit_per_minute(),
        api_quota_requests=api_quota_requests(),
        api_quota_window_s=api_quota_window_s(),
        audit_log_enabled=bool(audit_log_path()),
        host=serve_host(),
        port=serve_port(),
        llm_timeout_s=_env_float("LLM_TIMEOUT_S", 90.0),
        literature_timeout_s=_env_float("LITERATURE_TIMEOUT_S", 12.0),
        openalex_mailto=_env("OPENALEX_MAILTO", "curiosity@localhost") or "curiosity@localhost",
        s2_configured=bool(_env("S2_API_KEY") or _env("SEMANTIC_SCHOLAR_API_KEY")),
        version=__version__,
    )


def clear_config_cache() -> None:
    """Drop cached config (tests that mutate env)."""
    get_config.cache_clear()


def llm_timeout_s() -> float:
    return get_config().llm_timeout_s


def literature_timeout_s() -> float:
    return get_config().literature_timeout_s


__all__ = [
    "AppConfig",
    "allow_nonlocal_bind",
    "api_quota_requests",
    "api_quota_window_s",
    "api_rate_limit_per_minute",
    "audit_log_path",
    "bind_is_loopback",
    "clear_config_cache",
    "configured_api_keys",
    "cors_origins",
    "get_config",
    "llm_timeout_s",
    "literature_timeout_s",
    "rate_limit_fail_open",
    "redis_url",
    "refuse_nonlocal_bind_reason",
    "resolve_serve_bind",
    "serve_host",
    "serve_port",
]
