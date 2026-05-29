# Requirements

## Functional Requirements

- Users can fetch basic stock information by ticker.
- Users can request an LLM-assisted thesis draft.
- Users can edit draft fields before saving.
- Users can create, list, view, update, and delete theses.
- Users can assign approximate position levels: `WATCHLIST`, `SMALL`, `MEDIUM`, `LARGE`.
- Users can assign thesis status: `ACTIVE`, `WEAKENED`, `INVALID`, `EXITED`.
- The API returns deterministic mock AI output when no LLM API key is configured.

## Non-Functional Requirements

- Backend uses FastAPI, Pydantic v2, SQLAlchemy 2.x async, and Alembic.
- Frontend uses React, Vite, TypeScript, and pnpm.
- PostgreSQL runs locally through Docker Compose.
- External market data failures should not crash the API.
- Missing market data should return `null` fields where possible.
- Tests must not depend on live market data or live LLM calls.

## Out of Scope

- Brokerage API integration
- Real-time data feeds
- Tax reporting
- Financial recommendation ranking
- User accounts and permissions
- Automated trading
