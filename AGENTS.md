# Agent Instructions

## Product Boundary

This project is an AI-assisted investment thesis tracker. It must not provide buy, sell, or hold recommendations.

LLM features may draft thesis candidates, risks, exit conditions, and review checkpoints only. The user's decision remains outside the app.

## Development Defaults

- Prefer Docker-based backend execution, tests, and migrations.
- Keep the PoC simple and extensible.
- Do not add authentication, brokerage integration, real-time market data, or automated trading unless explicitly requested.
- Use provider abstractions for market data and LLM integrations.
- Keep API contracts neutral and avoid recommendation wording.
- Service method names should not shadow Python built-ins used in annotations; prefer names like `list_theses` over `list`.

## Repository Notes

- Backend lives in `apps/api`.
- Frontend lives in `apps/web`.
- Shared TypeScript contracts live in `packages/shared-types`.
- Product and architecture docs live in `docs`.
- Future agent task breakdown lives in `docs/AGENT_TASKS.md`.
- Local Postgres bind-mounted data lives in `infra/postgres/data` and must not be committed.
