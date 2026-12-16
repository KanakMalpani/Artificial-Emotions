"""Verify a live Artificial Emotions Docker Compose stack (/health, /ready, Redis limiter, soak)."""

from __future__ import annotations

import argparse
import json
import subprocess
import sys
import urllib.error
import urllib.request
from pathlib import Path
from typing import Any

_ROOT = Path(__file__).resolve().parents[1]
if str(_ROOT / "scripts") not in sys.path:
    sys.path.insert(0, str(_ROOT / "scripts"))

from http_soak import run_soak  # noqa: E402


def _get_json(
    url: str,
    *,
    headers: dict[str, str] | None = None,
) -> tuple[int, dict[str, str], dict[str, Any]]:
    req = urllib.request.Request(url, headers=headers or {}, method="GET")
    with urllib.request.urlopen(req, timeout=10.0) as resp:
        raw = resp.read().decode("utf-8")
        resp_headers = {k.lower(): v for k, v in resp.headers.items()}
        return int(resp.status), resp_headers, json.loads(raw)


def verify_live_stack(
    *,
    base_url: str,
    api_key: str,
    compose_file: str | None = "deploy/docker-compose.yml",
    requests: int = 40,
    concurrency: int = 4,
) -> dict[str, Any]:
    base = base_url.rstrip("/")

    h_status, h_headers, health = _get_json(f"{base}/health")
    if h_status != 200 or not health.get("ok"):
        raise AssertionError(f"/health check failed: status={h_status} body={health}")
    if health.get("rate_limit_backend") != "redis":
        raise AssertionError(f"Expected redis rate_limit_backend, got {health}")

    req_id = "compose-verify-req-1"
    r_status, r_headers, ready = _get_json(
        f"{base}/ready",
        headers={"X-Request-ID": req_id},
    )
    if r_status != 200 or not ready.get("ready"):
        raise AssertionError(f"/ready check failed: status={r_status} body={ready}")
    if r_headers.get("x-request-id") != req_id:
        raise AssertionError(f"Expected X-Request-ID={req_id}, got {r_headers}")
    if ready.get("checks", {}).get("rate_limit_store") is not True:
        raise AssertionError(f"Expected rate_limit_store check True, got {ready}")

    auth_status, auth_headers, _ = _get_json(
        f"{base}/v1/domains",
        headers={"X-API-Key": api_key, "X-Request-ID": "compose-auth-1"},
    )
    if auth_status != 200 or auth_headers.get("x-request-id") != "compose-auth-1":
        raise AssertionError(f"/v1/domains auth check failed: status={auth_status}")

    redis_keys: list[str] = []
    if compose_file:
        proc = subprocess.run(
            [
                "docker",
                "compose",
                "-f",
                compose_file,
                "exec",
                "-T",
                "redis",
                "redis-cli",
                "KEYS",
                "ae:rl:*",
            ],
            capture_output=True,
            text=True,
            check=True,
        )
        redis_keys = [line.strip() for line in proc.stdout.splitlines() if line.strip()]
        if not redis_keys:
            raise AssertionError("Expected at least one ae:rl:* key in Redis after /v1/domains")

    soak = run_soak(
        base_url=base,
        requests=requests,
        concurrency=concurrency,
        api_key=api_key,
    )
    return {
        "ok": True,
        "health": health,
        "ready": ready,
        "redis_keys": redis_keys,
        "soak": soak,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Verify running Docker Compose API + Redis stack")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--api-key", required=True)
    parser.add_argument("--compose-file", default="deploy/docker-compose.yml")
    parser.add_argument("--requests", type=int, default=40)
    parser.add_argument("--concurrency", type=int, default=4)
    args = parser.parse_args(argv)
    summary = verify_live_stack(
        base_url=args.base_url,
        api_key=args.api_key,
        compose_file=args.compose_file or None,
        requests=args.requests,
        concurrency=args.concurrency,
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
