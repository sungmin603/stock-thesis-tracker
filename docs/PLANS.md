# Development Plans

Stock Thesis Tracker의 제품/개발 로드맵과 완료 상태를 관리하는 문서입니다.

상태 표기는 아래 네 가지로 고정합니다.

- `DONE`: 완료됨
- `PLANNED`: 계획됨
- `IN_PROGRESS`: 진행 중
- `BLOCKED`: 외부 결정이나 선행 작업이 필요함

## PoC 평가

- PoC 서비스 점수: `7.0 / 10`
- 완성된 PoC 서비스 대비 진척도: `약 70%`

평가 기준:

- 핵심 흐름인 `종목 검색 -> market data 조회 -> draft 생성 -> thesis 저장 -> review 작성 -> audit 확인`은 동작 가능한 수준입니다.
- Docker Compose, PostgreSQL, Alembic, CI, OpenAPI check, CD candidate 등 개발 기반은 PoC 기준으로 충분히 갖춰져 있습니다.
- 저장 후 편집/삭제 UX, 데이터 신뢰도 표시, 테스트 깊이, seed/demo 데이터, 운영 배포 흐름은 아직 보강이 필요합니다.

## 완료된 계획

| Status | Plan | Notes |
| --- | --- | --- |
| `DONE` | Monorepo scaffold | `apps`, `packages`, `contracts`, `docs`, `scripts`, `infra` 구조 구성 |
| `DONE` | FastAPI backend | Health, stock lookup/search, thesis CRUD, portfolio summary, review history, AI draft, LLM audit API 구현 |
| `DONE` | React/Vite frontend | Dashboard, thesis creation, review history, LLM audit 화면 구현 |
| `DONE` | PostgreSQL Docker Compose bind mount | `./infra/postgres/data:/var/lib/postgresql/data` 사용 |
| `DONE` | LLM provider abstraction/default fallback | defaults, OpenAI/GPT, Gemini, Claude, OpenAI-compatible 지원 |
| `DONE` | Thesis CRUD/review history | thesis 저장/조회/수정/삭제 API와 review 생성/조회 API 구현 |
| `DONE` | LLM audit API/UI | LLM input/output 저장, 검색, pagination, payload diff UI 구현 |
| `DONE` | CI/OpenAPI check/CD candidate | backend pytest, frontend test/build, compose config, OpenAPI diff check, GHCR image push 후보 구성 |
| `DONE` | Web production Dockerfile | Nginx 기반 `apps/web/Dockerfile` 추가 |

## 진행 예정 계획

### Phase 1: PoC 사용성 완성

- Status: `PLANNED`
- Goal: 사용자가 로컬에서 thesis를 만들고, 수정하고, 주기적으로 점검하는 흐름을 끊김 없이 평가할 수 있게 합니다.
- Tasks:
  - Thesis 상세 화면 추가
  - 저장된 thesis 수정/삭제/복제 UI 추가
  - `next_review_at` 또는 다음 점검일 필드 추가
  - Dashboard에 점검 예정/점검 지남/최근 변경 상태 표시
  - `scripts/seed_sample_data.py`를 현재 schema와 한글 UI에 맞게 정리
  - `make seed-demo` 명령 추가
- Acceptance Criteria:
  - Web에서 ticker/company search, draft 생성, thesis 저장, 상세 수정, review 작성, dashboard 확인이 한 흐름으로 가능해야 합니다.
  - seed demo 실행 후 바로 평가 가능한 샘플 thesis와 review가 생성되어야 합니다.

### Phase 2: 데이터/AI 신뢰도 강화

- Status: `PLANNED`
- Goal: market data와 LLM output이 어디서 왔고 얼마나 신뢰할 수 있는지 사용자가 판단할 수 있게 합니다.
- Tasks:
  - Stock lookup 응답에 `data_source`, `fetched_at`, `is_delayed`, `provider_ticker` 추가
  - Web stock facts 영역에 source와 조회 시각 표시
  - Lookup 성공 시 `stocks` 테이블 upsert/cache 적용
  - LLM output safety guard 추가: 직접적인 buy/sell/hold 추천과 과도한 확정 표현 차단
  - Fallback 발생 시 `fallback_used`, `fallback_reason`, `provider` audit metadata 저장
  - Prompt를 한국어 UI 톤에 맞게 정리
- Acceptance Criteria:
  - 사용자는 market data가 지연/기본 데이터임을 화면에서 확인할 수 있어야 합니다.
  - LLM이 투자 행동 추천 표현을 반환해도 서버가 기본 템플릿으로 fallback하고 audit에 이유를 남겨야 합니다.

### Phase 3: 타입/테스트/CI 안정화

- Status: `PLANNED`
- Goal: API 계약 변경과 UI 회귀를 자동으로 더 잘 잡는 개발 환경을 만듭니다.
- Tasks:
  - `packages/api-client` 추가
  - `openapi-typescript` 기반 generated type 도입
  - Web API client가 generated type을 사용하도록 변경
  - Backend route/service 테스트 확대: thesis CRUD, review, LLM audit, stock search fallback
  - Frontend interaction 테스트 확대: thesis creation, review filter/analytics, audit pagination
  - CI에 Web production Docker build check 추가
- Acceptance Criteria:
  - CI에서 backend pytest, frontend vitest/build, Docker compose config, Web Docker build, OpenAPI diff check가 모두 통과해야 합니다.
  - OpenAPI 변경 시 frontend type mismatch가 더 빨리 드러나야 합니다.

### Phase 4: 운영 후보 정리

- Status: `PLANNED`
- Goal: 실제 staging/production 배포를 결정할 수 있는 운영 후보안을 준비합니다.
- Tasks:
  - GitHub Environment `staging`, `production` 기준 secret/variable 사용 방식 확정
  - CD workflow에 staging/production approval 적용
  - migration 실행 순서와 rollback 기준 문서화
  - image tag naming rule 정리
  - 인증 도입 방향 결정: local single-user auth 또는 hosted multi-user auth
  - LLM audit retention 정책과 관리자 권한 모델 설계
- Acceptance Criteria:
  - CD candidate에서 실제 staging 배포 workflow로 확장할 때 필요한 secret, migration, rollback 결정 사항이 문서화되어 있어야 합니다.
  - 인증 도입 전까지 audit 화면이 local PoC 전용이라는 제한이 명확해야 합니다.

## 현재 우선순위

1. Phase 1: Thesis 상세/편집 UX와 demo seed
2. Phase 2: Market data metadata와 LLM safety guard
3. Phase 3: OpenAPI 기반 API client와 테스트 확대
4. Phase 4: 운영 배포 후보 정리
