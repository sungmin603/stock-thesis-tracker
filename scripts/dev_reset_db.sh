#!/usr/bin/env bash
set -euo pipefail

ROOT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
cd "$ROOT_DIR"

docker compose down -v
rm -rf infra/postgres/data
mkdir -p infra/postgres/data
docker compose up -d postgres
docker compose run --rm api alembic upgrade head
