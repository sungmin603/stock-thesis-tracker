.PHONY: dev-db api-dev web-dev web-local-dev test test-api test-web generate-openapi api-migrate

dev-db:
	docker compose up -d postgres
	docker compose run --rm api alembic upgrade head

api-dev:
	docker compose up api

web-dev:
	docker compose up web

web-local-dev:
	cd apps/web && pnpm dev --host 0.0.0.0

test: test-api test-web

test-api:
	docker compose run --rm api python -m pytest

test-web:
	docker compose run --rm web sh -c "corepack enable && pnpm install && pnpm --filter @stock-thesis-tracker/web test -- --run"

generate-openapi:
	docker compose run --rm api python -m app.main_export_openapi /contracts/openapi.json

api-migrate:
	docker compose run --rm api alembic upgrade head
