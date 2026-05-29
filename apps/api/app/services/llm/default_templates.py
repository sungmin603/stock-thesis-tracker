from app.schemas.ai import (
    ThesisDefaultElement,
    ThesisDefaultsResponse,
    ThesisDraft,
    ThesisDraftRequest,
    ThesisDraftResponse,
)

DISCLAIMER = "This is not investment advice. It is a structured draft for user review."
DEFAULT_MODEL_NAME = "default-thesis-templates-v1"
DEFAULT_EXPECTED_PERIOD = "1-3 years"

DEFAULT_TRACKING_ELEMENTS: dict[str, dict[str, list[str] | str]] = {
    "buy_reasons": {
        "label": "Thesis candidates",
        "items": [
            "The company may have business quality worth investigating, such as market position, recurring demand, or durable customer behavior.",
            "Recent operating trends can be reviewed to see whether the original business assumptions are strengthening or weakening.",
        ],
    },
    "risk_factors": {
        "label": "Risk factors",
        "items": [
            "Valuation, competition, margin pressure, execution risk, or macro sensitivity may reduce future outcome quality.",
            "The thesis should be revisited if reported results diverge from the original assumptions for multiple reporting periods.",
        ],
    },
    "exit_conditions": {
        "label": "Invalidation and exit review conditions",
        "items": [
            "Review if the original reason for tracking the company is no longer observable in business results or management commentary.",
            "Review if core business metrics weaken for multiple reporting periods or if risk factors become central to the thesis.",
        ],
    },
    "review_checkpoints": {
        "label": "Review checkpoints",
        "items": [
            "Check quarterly revenue growth, margin trend, cash generation, balance sheet risk, and management commentary.",
            "Compare new information against the original thesis before changing status or position level.",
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


def build_default_thesis_draft(request: ThesisDraftRequest) -> ThesisDraftResponse:
    name = request.company_name or request.ticker.upper()
    elements = {element.key: element.items for element in get_default_thesis_elements()}
    buy_reasons = [
        item.replace("The company", name) for item in elements["buy_reasons"]
    ]
    return ThesisDraftResponse(
        ticker=request.ticker.upper(),
        draft=ThesisDraft(
            buy_reasons=buy_reasons,
            risk_factors=elements["risk_factors"],
            exit_conditions=elements["exit_conditions"],
            expected_period=DEFAULT_EXPECTED_PERIOD,
            review_checkpoints=elements["review_checkpoints"],
            disclaimer=DISCLAIMER,
        ),
    )
