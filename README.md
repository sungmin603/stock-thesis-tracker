# Stock Thesis Tracker

AI 보조 투자 thesis 기록/점검 도구입니다.

이 앱은 매수, 매도, 보유 추천을 하지 않습니다. 사용자가 직접 투자 가설을 구조화하고, 기록하고, 시간이 지나며 다시 검토하기 위한 PoC입니다.

## 현재 상태

- Monorepo scaffold 구성 완료
- FastAPI 백엔드 기본 API 구현
- React/Vite 프론트엔드 기본 화면 및 Vitest 테스트 구성
- PostgreSQL 로컬 Docker 구성
- Postgres 데이터는 프로젝트 내부 bind mount 사용
- LLM provider는 defaults, OpenAI/GPT, Gemini, Claude, OpenAI-compatible 선택 가능
- LLM API 키가 없거나 호출 실패 시 tracking 요소별 기본 문구 반환
- Docker Compose로 API, Web, Postgres 실행 가능
- Thesis review history API 및 프론트엔드 조회/작성 화면 추가
- LLM output audit 로그에 사용 모델명 저장 및 관리자 조회 화면/API 추가
- GitHub Actions CI, OpenAPI PR 체크, CD candidate workflow 추가

## 실행 방법

처음 실행 전 환경 파일을 준비합니다. 앱과 Docker Compose는 실제 실행 시 `.env`를 읽습니다.

`.env.sample`과 `.env.example`은 템플릿입니다. 둘 중 하나를 복사해서 `.env`를 만들면 됩니다.

```bash
cp .env.sample .env
```

Postgres를 띄우고 migration을 적용합니다.

```bash
make dev-db
```

API 서버를 실행합니다.

```bash
make api-dev
```

프론트엔드를 Docker로 실행합니다.

```bash
make web-dev
```

로컬 pnpm으로 실행하려면 다음 명령을 사용합니다.

```bash
pnpm install
make web-local-dev
```

접속 주소:

- API: `http://localhost:8000`
- Web: `http://localhost:5173`
- Health check: `http://localhost:8000/health`

## 주요 명령

```bash
make dev-db            # Postgres 실행 후 Alembic migration 적용
make api-dev           # Docker 컨테이너에서 FastAPI 실행
make web-dev           # Docker 컨테이너에서 프론트엔드 실행
make web-local-dev     # 로컬 pnpm/Vite로 프론트엔드 실행
make test              # Docker 컨테이너에서 백엔드/프론트엔드 테스트 실행
make test-api          # Docker 컨테이너에서 백엔드 테스트 실행
make test-web          # Docker 컨테이너에서 프론트엔드 테스트 실행
make generate-openapi  # Docker 컨테이너에서 OpenAPI JSON 생성
make api-migrate       # Alembic migration만 실행
```

## Docker Compose 직접 실행

프로젝트 root에서 바로 실행할 수 있습니다.

```bash
docker compose up -d postgres
docker compose run --rm api alembic upgrade head
docker compose up api

docker compose up web
```

테스트:

```bash
docker compose run --rm api python -m pytest
docker compose run --rm web sh -c "corepack enable && pnpm install && pnpm --filter @stock-thesis-tracker/web test -- --run"
```

OpenAPI 생성:

```bash
docker compose run --rm api python -m app.main_export_openapi /contracts/openapi.json
```

컨테이너 중지:

```bash
docker compose down
```

Postgres bind mount 데이터까지 초기화하려면:

```bash
scripts/dev_reset_db.sh
```

## 환경변수 파일

실행 시 읽히는 파일은 `.env`입니다. `.env.sample`과 `.env.example`은 Git에 커밋되는 샘플 파일입니다.

주요 값:

```dotenv
POSTGRES_DB=stock_thesis_tracker
POSTGRES_USER=postgres
POSTGRES_PASSWORD=postgres
POSTGRES_HOST_PORT=5432
DATABASE_URL=postgresql+asyncpg://postgres:postgres@localhost:5432/stock_thesis_tracker
DOCKER_DATABASE_URL=postgresql+asyncpg://postgres:postgres@postgres:5432/stock_thesis_tracker
```

## LLM Provider 설정

기본값은 `LLM_PROVIDER=defaults`입니다. 이 경우 외부 모델 연결 없이 tracking 요소별 기본 문구를 사용합니다.

사용 가능한 값:

```dotenv
LLM_PROVIDER=defaults          # 외부 LLM 없이 기본 문구 사용
LLM_PROVIDER=openai            # OpenAI/GPT
LLM_PROVIDER=gemini            # Gemini OpenAI-compatible endpoint
LLM_PROVIDER=claude            # Anthropic Claude Messages API
LLM_PROVIDER=openai_compatible # 기타 OpenAI-compatible provider
```

LLM 호출 실패 시 기본 문구로 되돌아가려면 다음 값을 유지합니다.

```dotenv
LLM_FALLBACK_TO_DEFAULTS=true
```

기본 문구는 백엔드의 tracking 요소별 템플릿으로 관리되고, 화면의 `Defaults` 버튼과 `Default tracking prompts` 영역에서 확인할 수 있습니다.

## Docker / Postgres 데이터 위치

Postgres는 named volume이 아니라 프로젝트 내부 bind mount를 사용합니다.

```yaml
./infra/postgres/data:/var/lib/postgresql/data
```

따라서 DB 데이터 파일은 아래 경로에 생성됩니다.

```text
infra/postgres/data/
```

이 폴더는 `.gitignore`에 포함되어 Git에 올라가지 않습니다.

향후 Postgres 초기화 SQL이나 설정 파일은 아래 경로에 둘 수 있습니다.

```text
infra/postgres/init/
infra/postgres/config/
```

현재 PoC에서는 별도 Postgres 설정 파일은 mount하지 않습니다.

## 프로젝트 구조

```text
apps/api/              FastAPI backend
apps/web/              React + Vite frontend
packages/shared-types/ TypeScript shared types
packages/ui/           Shared UI primitives
contracts/             OpenAPI and JSON examples
docs/                  Product and architecture docs
infra/postgres/        Local Postgres data/config area
scripts/               Utility scripts
```

## 로컬 Python 도구에 대해

표준 개발/테스트 경로는 Docker입니다.

`uv`, `venv`, 로컬 `pip install`은 필수가 아닙니다. 에디터 타입체크나 빠른 로컬 테스트가 필요할 때만 선택적으로 사용하면 됩니다.

## 주의사항

- 인증은 아직 없습니다.
- brokerage API 연동은 없습니다.
- yfinance 데이터는 지연/기본 데이터이며 누락될 수 있습니다.
- AI 출력은 사용자가 검토할 초안이며 투자 조언이 아닙니다.
- 실시간 시세나 자동매매는 PoC 범위가 아닙니다.

## 다음 작업 후보

- apps/web production Dockerfile 추가 및 CD workflow의 Web image push 활성화
- 배포 환경별 secret/variable naming convention 문서화
- thesis review history UI에 필터와 status transition analytics 추가
- LLM audit 로그 검색, pagination, 상세 diff 보기 추가
- OpenAPI 기반 TypeScript client generation 검토
