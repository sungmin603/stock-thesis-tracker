# Architecture

## Monorepo

The repository is organized into deployable applications and shared packages:

- `apps/api`: FastAPI service, database models, providers, and tests
- `apps/web`: React/Vite app
- `packages/shared-types`: TypeScript API-facing types
- `packages/ui`: lightweight shared UI components
- `contracts`: generated OpenAPI and sample JSON payloads

## Backend Layers

- API routes validate HTTP inputs and responses.
- Services coordinate business workflows.
- Providers isolate external systems such as yfinance and OpenAI-compatible APIs.
- Models define database persistence.
- Schemas define request and response contracts.

## Provider Pattern

Market data and LLMs are accessed through small interfaces:

- `MarketDataProvider.get_stock(ticker)`
- `LLMProvider.generate_thesis_draft(request)`

This keeps yfinance and OpenAI-compatible APIs replaceable without changing route handlers.

## Data Flow

1. User enters ticker in web app.
2. Web calls `GET /api/stocks/{ticker}`.
3. API fetches market data through the active provider.
4. User requests a draft through `POST /api/ai/thesis-draft`.
5. API returns either LLM output or deterministic mock output.
6. User edits the draft and saves via `POST /api/theses`.
7. Dashboard lists saved theses from `GET /api/theses`.
