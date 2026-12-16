# Production HTTP Deployment & Operations (`v1.1-http`)

`emotions serve` by itself is plaintext HTTP (`127.0.0.1:8000` by default) with no built-in TLS termination or WAF. For multi-worker or internet-facing deployments, terminate TLS in front of the service (e.g. Caddy / nginx) and back rate limiting with Redis.

## Included Stack (`deploy/`)

- [`deploy/Dockerfile`](../deploy/Dockerfile): non-root Python 3.12 image installing `.[redis]` with a `/health` `HEALTHCHECK`.
- [`deploy/docker-compose.yml`](../deploy/docker-compose.yml): `api` + `redis` + `caddy` services with readiness gating (`/ready`).
- [`deploy/Caddyfile`](../deploy/Caddyfile): reverse proxy TLS template forwarding `X-Request-ID` to `api:8000`.

Quick start:

```bash
export CURIOSITY_API_KEY="replace-with-strong-secret"
docker compose -f deploy/docker-compose.yml up --build -d
```

## Runtime Controls

| Environment Variable | Default | Purpose |
|----------------------|---------|---------|
| `CURIOSITY_REDIS_URL` | unset (`memory`) | Enables shared `RedisRateLimitStore` (`redis://...`) across workers |
| `CURIOSITY_RATE_LIMIT_FAIL_OPEN` | `0` (`false`) | `0` returns HTTP `503 rate_limit_backend_unavailable` on Redis errors; `1` logs and allows |
| `CURIOSITY_API_KEY` | unset | Enables constant-time Bearer / `X-API-Key` auth (required before public exposure) |
| `CURIOSITY_API_RATE_LIMIT_PER_MINUTE` | `60` | Per-host sliding-window burst limit (`0` disables) |

## Observability & Probes

- **`X-Request-ID`**: incoming headers matching `^[A-Za-z0-9._-]{1,64}$` are preserved on `request.state.request_id` and echoed on every HTTP response; missing or invalid values are replaced with a UUIDv4 hex id.
- **`GET /health`**: liveness + non-secret config summary including `rate_limit_backend` (`"memory"` or `"redis"`). Never exposes `CURIOSITY_REDIS_URL` or credentials.
- **`GET /ready`**: returns HTTP `200` when catalog, profiles, and `rate_limit_store.ping()` succeed, or HTTP `503` so load balancers stop routing traffic when dependencies are degraded.

## Latency & Soak Probe (`scripts/http_soak.py`)

Run an external stdlib soak probe (reporting `p50`, `p95`, `p99`, and status counts) against a running server:

```bash
python scripts/http_soak.py --base-url http://127.0.0.1:8000 --requests 200 --concurrency 8
```

Verified locally against `uvicorn artificial_emotions.api:app` (`80/80` HTTP 200 across `/health` and `/v1/affect/assess`, `p50=21.6 ms`, `p95=178.4 ms`, `p99=188.0 ms`, `X-Request-ID` echoed).

## Compose Stack Verification (`scripts/verify_docker_stack.py`)

Once Docker Desktop / Engine is running and you have launched `docker compose -f deploy/docker-compose.yml up --build -d`, run the end-to-end stack verifier:

```bash
python scripts/verify_docker_stack.py --base-url http://127.0.0.1:8000 --api-key "$CURIOSITY_API_KEY"
```

This checks `/health` (`rate_limit_backend == "redis"`), `/ready` (`rate_limit_store == true`, `X-Request-ID` echoed), authenticated `/v1/domains` + Redis `ae:rl:*` key creation, and runs `scripts/http_soak.py`. Host port bindings default to `8000`/`80`/`443` and can be overridden via `CURIOSITY_HOST_PORT`, `CADDY_HTTP_PORT`, and `CADDY_HTTPS_PORT`.

Verified live against the containerized Compose stack (`deploy-api` + `deploy-redis` + `deploy-caddy` on `127.0.0.1:18000` with `CURIOSITY_REDIS_URL=redis://redis:6379/0` and `redis` key `ae:rl:host:172.19.0.1`): `40/40` HTTP `200` responses under `concurrency=4`, `p50=13.048 ms`, `p95=48.147 ms`, `p99=49.32 ms`.
