# Deployment Notes

## 이미지 배포 후보

GitHub Actions의 `CD Candidate` workflow는 수동 실행(`workflow_dispatch`) 기준으로 API/Web 이미지를 GHCR에 push한다.

- API image: `ghcr.io/<owner>/<repo>/api:<image_tag>`
- Web image: `ghcr.io/<owner>/<repo>/web:<image_tag>`

PoC 단계에서는 실제 서버 배포까지 자동화하지 않고, 이미지 빌드와 registry push를 CD 후보 범위로 둔다.

## GitHub Environments 권장

배포 환경은 GitHub Environments로 나누는 것을 권장한다.

- `staging`
- `production`

환경별 secret/variable은 같은 이름을 쓰고 Environment에서 값을 분리한다. Environment를 쓰기 어렵다면 `STAGING_`, `PRODUCTION_` prefix를 붙인다.

## Variables

- `APP_ENV`: `staging` 또는 `production`
- `API_IMAGE`: 배포할 API image full name
- `WEB_IMAGE`: 배포할 Web image full name
- `PUBLIC_API_BASE_URL`: Web이 호출할 API base URL
- `LLM_PROVIDER`: `defaults`, `openai`, `gemini`, `claude`, `openai_compatible`
- `LOG_LEVEL`: API log level

## Secrets

- `DATABASE_URL`: runtime PostgreSQL 연결 문자열
- `POSTGRES_USER`: DB admin/user 계정명
- `POSTGRES_PASSWORD`: DB password
- `POSTGRES_DB`: DB name
- `OPENAI_API_KEY`: OpenAI/GPT 사용 시
- `GEMINI_API_KEY`: Gemini OpenAI-compatible endpoint 사용 시
- `ANTHROPIC_API_KEY`: Claude 사용 시
- `OPENAI_COMPATIBLE_API_KEY`: 기타 compatible provider 사용 시
- `REGISTRY_TOKEN`: GHCR 외부 registry를 쓸 때만 필요. GHCR은 기본적으로 `GITHUB_TOKEN` 사용 가능

## Naming Convention

GitHub Environment를 사용할 때는 secret 이름을 환경 prefix 없이 유지한다.

```text
DATABASE_URL
OPENAI_API_KEY
PUBLIC_API_BASE_URL
```

GitHub Environment를 사용하지 않을 때는 prefix를 붙인다.

```text
STAGING_DATABASE_URL
STAGING_PUBLIC_API_BASE_URL
PRODUCTION_DATABASE_URL
PRODUCTION_PUBLIC_API_BASE_URL
```

## 주의사항

- `.env`, DB dump, bind mount 데이터는 repository에 commit하지 않는다.
- Web image build 시 `VITE_API_BASE_URL`이 필요한 운영 구성이 생기면 Docker build arg 또는 runtime config 주입 방식을 별도로 결정한다.
- 실제 배포 자동화 전에는 migration 실행 순서와 rollback 전략을 먼저 정한다.
