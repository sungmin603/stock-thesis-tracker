from pydantic import BaseModel, Field


class ThesisDraftRequest(BaseModel):
    ticker: str = Field(min_length=1, max_length=32)
    company_name: str | None = None
    user_context: str | None = None
    price_level: str | None = None
    position_level: str | None = None


class ThesisDraft(BaseModel):
    buy_reasons: list[str]
    risk_factors: list[str]
    exit_conditions: list[str]
    expected_period: str | None = None
    review_checkpoints: list[str]
    disclaimer: str


class ThesisDraftResponse(BaseModel):
    ticker: str
    draft: ThesisDraft


class ThesisDefaultElement(BaseModel):
    key: str
    label: str
    items: list[str]


class ThesisDefaultsResponse(BaseModel):
    elements: list[ThesisDefaultElement]
    expected_period: str
    disclaimer: str


class LLMOutputRead(BaseModel):
    id: str
    purpose: str
    input_payload: dict
    output_payload: dict
    model_name: str | None = None
    created_at: str


class LLMOutputListResponse(BaseModel):
    items: list[LLMOutputRead]
    total: int
    limit: int
    offset: int
    query: str | None = None
