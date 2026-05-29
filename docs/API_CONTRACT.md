# API Contract

## Health

`GET /health`

```json
{ "status": "ok" }
```

## Stock Lookup

`GET /api/stocks/{ticker}`

Returns delayed/basic stock information. Unknown fields are `null`.

## Thesis Draft

`POST /api/ai/thesis-draft`

Generates a structured draft for user review. It never recommends buy, sell, or hold.

## Thesis CRUD

- `POST /api/theses`
- `GET /api/theses`
- `GET /api/theses/{id}`
- `PATCH /api/theses/{id}`
- `DELETE /api/theses/{id}`

## Portfolio

`GET /api/portfolio/summary`

Returns a simple summary grouped by approximate position level for PoC use.

## Thesis Reviews

- `POST /api/theses/{id}/reviews`
- `GET /api/theses/{id}/reviews`

Review history records thesis status snapshots and review notes. Creating a review also updates the thesis status.

## Thesis Defaults

`GET /api/ai/thesis-defaults`

Returns default tracking copy grouped by thesis element. The frontend can show these defaults and apply them when no LLM provider is connected.

## LLM Audit

`GET /api/ai/llm-outputs?limit=50`

Returns recent LLM input/output audit records including purpose, model name, payloads, and creation time.
