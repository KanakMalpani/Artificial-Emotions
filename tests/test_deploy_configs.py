"""Offline validation for deploy/ artifacts and HTTP ops verification scripts."""

from __future__ import annotations

import json
import subprocess
import sys
from pathlib import Path

from artificial_emotions.config import redis_url

_ROOT = Path(__file__).resolve().parents[1]


def test_deploy_artifacts_exist_and_reference_expected_settings():
    dockerfile = (_ROOT / "deploy" / "Dockerfile").read_text(encoding="utf-8")
    compose = (_ROOT / "deploy" / "docker-compose.yml").read_text(encoding="utf-8")
    caddy = (_ROOT / "deploy" / "Caddyfile").read_text(encoding="utf-8")
    deploy_doc = (_ROOT / "docs" / "DEPLOY.md").read_text(encoding="utf-8")

    assert 'pip install ".[redis]"' in dockerfile
    assert "uvicorn" in dockerfile
    assert "/health" in dockerfile

    assert "CURIOSITY_REDIS_URL" in compose
    assert "CURIOSITY_API_KEY" in compose
    assert "/ready" in compose
    assert "redis:7-alpine" in compose

    assert "reverse_proxy api:8000" in caddy
    assert "X-Request-ID" in caddy

    assert "CURIOSITY_REDIS_URL" in deploy_doc
    assert "CURIOSITY_RATE_LIMIT_FAIL_OPEN" in deploy_doc


def test_http_soak_and_verify_docker_stack_scripts_cli_help():
    for script in ("scripts/http_soak.py", "scripts/verify_docker_stack.py"):
        proc = subprocess.run(
            [sys.executable, str(_ROOT / script), "--help"],
            capture_output=True,
            text=True,
            check=True,
        )
        assert "usage:" in proc.stdout.lower()


def test_verify_docker_stack_against_mock_server(monkeypatch):
    import importlib.util

    spec = importlib.util.spec_from_file_location(
        "verify_docker_stack",
        _ROOT / "scripts" / "verify_docker_stack.py",
    )
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)

    def _fake_get_json(url: str, *, headers=None):
        if url.endswith("/health"):
            return 200, {"x-request-id": "r1"}, {"ok": True, "rate_limit_backend": "redis"}
        if url.endswith("/ready"):
            rid = (headers or {}).get("X-Request-ID", "")
            return (
                200,
                {"x-request-id": rid},
                {"ok": True, "ready": True, "checks": {"rate_limit_store": True}},
            )
        if url.endswith("/v1/domains"):
            rid = (headers or {}).get("X-Request-ID", "")
            return 200, {"x-request-id": rid}, {"domains": ["ai"]}
        raise AssertionError(f"unexpected url {url}")

    monkeypatch.setattr(mod, "_get_json", _fake_get_json)
    monkeypatch.setattr(
        mod,
        "run_soak",
        lambda **kw: {"status_counts": {"200": 4}, "p50_ms": 1.0, "p95_ms": 2.0, "p99_ms": 3.0},
    )
    res = mod.verify_live_stack(
        base_url="http://127.0.0.1:8000",
        api_key="demo",
        compose_file=None,
        requests=4,
        concurrency=1,
    )
    assert res["ok"] is True
    assert res["soak"]["status_counts"] == {"200": 4}
    assert redis_url() is None or isinstance(redis_url(), str)


def test_soak_script_json_roundtrip_helper():
    import importlib.util

    spec = importlib.util.spec_from_file_location("http_soak", _ROOT / "scripts" / "http_soak.py")
    assert spec and spec.loader
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    assert mod._percentile([10.0, 20.0, 30.0, 40.0], 0.5) == 20.0
    assert json.loads(json.dumps({"p99": mod._percentile([1.0], 0.99)}))["p99"] == 1.0
