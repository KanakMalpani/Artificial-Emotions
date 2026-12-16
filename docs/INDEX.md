# Docs

Product documentation for **Artificial Emotions** (v1.1.0 — Alive). Start at the root [README](../README.md).

| Doc | Purpose |
|-----|---------|
| [PLUGINS.md](PLUGINS.md) | MCP / HTTP / OpenAI tools / CLI install; LangGraph host recipe (`/v1/agent/tools`) |
| [EMOTIONS.md](EMOTIONS.md) | Epistemic cues, catalog, % mixes, and the nine stances — annotation only (does not feel) |
| [LIMITS.md](LIMITS.md) | Honest bounds — what works, what doesn’t (memory defaults, imagination quarantine) |
| [THREAT_MODEL.md](THREAT_MODEL.md) | Local `emotions serve` — rate limit, CORS deny, auth opt-in, opt-in quota and audit JSONL, bind opt-in for `0.0.0.0`; not a production SLO |
| [DEPLOY.md](DEPLOY.md) | Production HTTP deployment & ops runbook — Dockerfile, Compose (`api` + `redis` + Caddy), `CURIOSITY_REDIS_URL`, `CURIOSITY_RATE_LIMIT_FAIL_OPEN`, `X-Request-ID`, `scripts/http_soak.py` |
| [ARCHITECTURE.md](ARCHITECTURE.md) | Pipeline modules, Alive continuity/imagination map, trust boundaries |
| [PROOFS.md](PROOFS.md) | Demo commands for verified behaviors |
| [DESIGN.md](DESIGN.md) | Short product invariants |
| [PLAN_ALIVE.md](PLAN_ALIVE.md) | Historical stub — Alive shipped in `[0.4.0]`; not an active plan |
| [ROADMAP.md](ROADMAP.md) | Agent playbook + roadmap — stuck? start §0→§3→§2 |
| [ROADMAP_SUMMARY.md](ROADMAP_SUMMARY.md) | 1-page summary + top wedges |
| [PUBLISHING.md](PUBLISHING.md) | Maintainer PyPI notes — last upload `artificial-emotions` 1.1.0 (tag v1.1.0) |

**Examples:** [`../examples/README.md`](../examples/README.md) · **Contributing:** [`../CONTRIBUTING.md`](../CONTRIBUTING.md)

Product how-to for affect: [`EMOTIONS.md`](EMOTIONS.md). Honest bounds: [`LIMITS.md`](LIMITS.md).
