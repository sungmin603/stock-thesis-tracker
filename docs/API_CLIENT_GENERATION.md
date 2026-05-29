# OpenAPI 기반 TypeScript Client Generation 검토

## 현재 상태

현재 Web은 `apps/web/src/api/client.ts`에 작은 fetch wrapper와 수동 타입을 사용한다. PoC에서는 수정 속도가 빠르고 의존성이 적다는 장점이 있다.

## 후보

### 1. openapi-typescript + 경량 fetch client

권장 후보. `contracts/openapi.json`에서 TypeScript 타입을 생성하고, 현재 fetch wrapper는 유지한다.

장점:
- 생성물이 가볍다.
- 현재 구조와 가장 잘 맞는다.
- API contract 변경 감지가 쉽다.

단점:
- request 함수는 직접 유지해야 한다.

### 2. orval

API client와 React Query hook까지 생성할 수 있다.

장점:
- query/cache 패턴을 도입할 때 생산성이 높다.

단점:
- PoC 현재 규모에는 설정이 다소 크다.
- React Query 도입 여부를 먼저 결정해야 한다.

### 3. openapi-generator

다양한 언어와 client generator를 제공한다.

장점:
- 표준 도구이고 확장 범위가 넓다.

단점:
- 생성 코드가 무거울 수 있다.
- 현재 monorepo frontend에는 과한 편이다.

## 권장 방향

다음 단계에서는 `packages/api-client`를 만들고 `openapi-typescript` 기반 타입 생성을 먼저 도입한다.

초기 명령 후보:

```bash
pnpm add -D openapi-typescript --filter @stock-thesis-tracker/api-client
pnpm --filter @stock-thesis-tracker/api-client generate
```

권장 package 구조:

```text
packages/api-client/
├── package.json
├── src/
│   ├── generated.ts
│   └── client.ts
└── tsconfig.json
```

CI에서는 `make generate-openapi` 실행 후 생성 타입이 변경되는지 확인하는 check를 추가한다.
