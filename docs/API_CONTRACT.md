# API Contract

## Health

`GET /health`

```json
{ "status": "ok" }
```

## Stock Lookup

`GET /api/stocks/{ticker_or_name}`

Returns delayed/basic stock information. The path value can be a ticker or a company name. If a direct ticker lookup has no useful data, the yfinance search result is used as a fallback. Unknown fields are `null`.

## Stock Search

`GET /api/stocks/search?query=Apple`

Returns ticker candidates for a ticker or company-name query. The frontend uses this before fetching stock detail.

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

`GET /api/ai/llm-outputs?limit=20&offset=0&query=Apple`

Returns paginated LLM input/output audit records including purpose, model name, payloads, and creation time. `query` searches purpose, model name, and JSON payload text.
