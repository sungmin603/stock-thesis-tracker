# Agent Tasks

## Backend Market Data Provider

- Improve ticker normalization.
- Add provider-level caching.
- Add alternate providers behind the same interface.

## Backend Thesis API

- Add thesis review history endpoints.
- Add filtering by ticker, status, and position level.
- Add stronger validation for list lengths and text size.

## Frontend Thesis Creation Page

- Improve editable list controls.
- Add autosave for in-progress drafts.
- Add richer loading and error states.

## Frontend Dashboard

- Add filters and sorting.
- Add status transition controls.
- Add review due reminders.

## Tests

- Add route-level tests with dependency overrides.
- Add service tests for provider failure paths.
- Add frontend component tests.

## Docs

- Keep API examples in sync with generated OpenAPI.
- Add deployment notes when hosting is selected.

## Refactoring

- Extract shared enum contracts.
- Add repository layer only if query complexity grows.
- Add authentication when the product moves beyond local PoC.
