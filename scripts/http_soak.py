"""Lightweight stdlib HTTP soak and p50/p95/p99 latency probe for Artificial Emotions."""

from __future__ import annotations

import argparse
import concurrent.futures
import json
import math
import time
import urllib.error
import urllib.request
from typing import Any


def _percentile(sorted_vals: list[float], pct: float) -> float | None:
    if not sorted_vals:
        return None
    idx = max(0, min(len(sorted_vals) - 1, math.ceil(pct * len(sorted_vals)) - 1))
    return round(sorted_vals[idx], 3)


def _probe_once(
    url: str, *, method: str, payload: bytes | None, api_key: str | None
) -> tuple[int, float]:
    headers: dict[str, str] = {"Accept": "application/json"}
    if payload is not None:
        headers["Content-Type"] = "application/json"
    if api_key:
        headers["X-API-Key"] = api_key
    req = urllib.request.Request(url, data=payload, headers=headers, method=method)
    start = time.perf_counter()
    try:
        with urllib.request.urlopen(req, timeout=10.0) as resp:
            resp.read()
            status = int(resp.status)
    except urllib.error.HTTPError as exc:
        status = int(exc.code)
    elapsed_ms = (time.perf_counter() - start) * 1000.0
    return status, elapsed_ms


def run_soak(
    *,
    base_url: str,
    requests: int,
    concurrency: int,
    api_key: str | None = None,
) -> dict[str, Any]:
    base = base_url.rstrip("/")
    assess_body = json.dumps({"signals": {"contradiction_detected": True}, "domain": "ai"}).encode(
        "utf-8"
    )

    targets = [
        (f"{base}/health", "GET", None),
        (f"{base}/v1/affect/assess", "POST", assess_body),
    ]
    latencies_ms: list[float] = []
    status_counts: dict[str, int] = {}

    with concurrent.futures.ThreadPoolExecutor(max_workers=max(1, concurrency)) as pool:
        futures = [
            pool.submit(
                _probe_once,
                targets[i % len(targets)][0],
                method=targets[i % len(targets)][1],
                payload=targets[i % len(targets)][2],
                api_key=api_key,
            )
            for i in range(max(1, requests))
        ]
        for fut in concurrent.futures.as_completed(futures):
            status, elapsed = fut.result()
            key = str(status)
            status_counts[key] = status_counts.get(key, 0) + 1
            latencies_ms.append(elapsed)

    latencies_ms.sort()
    return {
        "base_url": base,
        "n_requests": len(latencies_ms),
        "concurrency": max(1, concurrency),
        "status_counts": dict(sorted(status_counts.items())),
        "p50_ms": _percentile(latencies_ms, 0.50),
        "p95_ms": _percentile(latencies_ms, 0.95),
        "p99_ms": _percentile(latencies_ms, 0.99),
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="HTTP soak & p50/p95/p99 latency probe")
    parser.add_argument("--base-url", default="http://127.0.0.1:8000")
    parser.add_argument("--requests", type=int, default=40)
    parser.add_argument("--concurrency", type=int, default=4)
    parser.add_argument("--api-key", default=None)
    args = parser.parse_args(argv)
    summary = run_soak(
        base_url=args.base_url,
        requests=args.requests,
        concurrency=args.concurrency,
        api_key=args.api_key,
    )
    print(json.dumps(summary, indent=2))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
