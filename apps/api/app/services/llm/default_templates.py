from app.schemas.ai import (
    ThesisDefaultElement,
    ThesisDefaultsResponse,
    ThesisDraft,
    ThesisDraftRequest,
    ThesisDraftResponse,
)

DISCLAIMER = "이 문서는 투자 조언이 아니라 사용자가 직접 검토하기 위한 구조화 초안입니다."
DEFAULT_MODEL_NAME = "default-thesis-templates-v2-ko"
DEFAULT_EXPECTED_PERIOD = "1~3년"

DEFAULT_TRACKING_ELEMENTS: dict[str, dict[str, list[str] | str]] = {
    "buy_reasons": {
        "label": "Thesis 후보 근거",
        "items": [
            "{company}의 시장 지위, 반복 수요, 고객 유지력, 가격 결정력 같은 사업 품질을 확인할 필요가 있습니다.",
            "최근 매출 성장, 이익률, 현금흐름이 초기 관심 가정과 같은 방향으로 움직이는지 점검합니다.",
            "경영진 코멘트와 주요 지표가 장기 경쟁력에 대한 가정을 뒷받침하는지 기록합니다.",
        ],
    },
    "risk_factors": {
        "label": "Risk 요인",
        "items": [
            "밸류에이션 부담, 경쟁 심화, 마진 압박, 실행 리스크, 금리와 환율 같은 거시 변수에 민감할 수 있습니다.",
            "복수 분기 동안 실적이나 핵심 KPI가 초기 thesis와 다른 방향으로 움직이면 status를 재검토합니다.",
            "단일 제품, 고객, 지역, 규제 이슈에 대한 의존도가 높아지는지 확인합니다.",
        ],
    },
    "exit_conditions": {
        "label": "Exit/무효화 검토 조건",
        "items": [
            "처음 추적한 핵심 이유가 실적, 제품 지표, 경영진 설명에서 더 이상 확인되지 않으면 thesis를 재검토합니다.",
            "핵심 사업 지표가 여러 보고 기간 동안 약화되거나 risk 요인이 thesis의 중심이 되면 무효화 가능성을 검토합니다.",
            "새로운 정보가 기존 가정을 구조적으로 바꾸는 경우 position level과 status를 함께 점검합니다.",
        ],
    },
    "review_checkpoints": {
        "label": "Review 체크포인트",
        "items": [
            "분기별 매출 성장, 이익률 추세, 현금 창출력, 재무 안정성, 경영진 코멘트를 확인합니다.",
            "새로운 뉴스나 실적 발표를 기존 thesis 문장과 비교한 뒤 변경 여부를 기록합니다.",
            "status 변경 시 변경 이유와 확인해야 할 다음 지표를 review history에 남깁니다.",
        ],
    },
}


def get_default_thesis_elements() -> list[ThesisDefaultElement]:
    return [
        ThesisDefaultElement(
            key=key,
            label=str(value["label"]),
            items=list(value["items"]),
        )
        for key, value in DEFAULT_TRACKING_ELEMENTS.items()
    ]


def get_default_thesis_response() -> ThesisDefaultsResponse:
    return ThesisDefaultsResponse(
        elements=get_default_thesis_elements(),
        expected_period=DEFAULT_EXPECTED_PERIOD,
        disclaimer=DISCLAIMER,
    )


def _with_company(items: list[str], company_name: str) -> list[str]:
    return [item.format(company=company_name) for item in items]


def build_default_thesis_draft(request: ThesisDraftRequest) -> ThesisDraftResponse:
    name = request.company_name or request.ticker.upper()
    elements = {element.key: element.items for element in get_default_thesis_elements()}
    return ThesisDraftResponse(
        ticker=request.ticker.upper(),
        draft=ThesisDraft(
            buy_reasons=_with_company(elements["buy_reasons"], name),
            risk_factors=elements["risk_factors"],
            exit_conditions=elements["exit_conditions"],
            expected_period=DEFAULT_EXPECTED_PERIOD,
            review_checkpoints=elements["review_checkpoints"],
            disclaimer=DISCLAIMER,
        ),
    )
