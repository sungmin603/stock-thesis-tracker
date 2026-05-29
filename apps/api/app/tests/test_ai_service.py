from app.schemas.ai import ThesisDraftRequest
from app.services.llm.default_templates import get_default_thesis_response
from app.services.llm.openai_provider import (
    MOCK_MODEL_NAME,
    OpenAICompatibleLLMProvider,
    mock_thesis_draft,
)


def test_default_thesis_draft_is_deterministic_and_neutral() -> None:
    request = ThesisDraftRequest(
        ticker="AAPL",
        company_name="Apple Inc.",
        user_context="Long-term compounder watchlist",
        price_level="around current price",
        position_level="WATCHLIST",
    )

    response = mock_thesis_draft(request)

    assert response.ticker == "AAPL"
    assert response.draft.disclaimer == get_default_thesis_response().disclaimer
    combined = " ".join(
        response.draft.buy_reasons
        + response.draft.risk_factors
        + response.draft.exit_conditions
        + response.draft.review_checkpoints
    ).lower()
    assert "buy now" not in combined
    assert "sell now" not in combined
    assert "hold" not in combined


def test_default_templates_are_grouped_by_tracking_element() -> None:
    defaults = get_default_thesis_response()
    keys = {element.key for element in defaults.elements}

    assert {"buy_reasons", "risk_factors", "exit_conditions", "review_checkpoints"} <= keys
    assert all(element.items for element in defaults.elements)


def test_mock_provider_exposes_auditable_model_name() -> None:
    provider = OpenAICompatibleLLMProvider()
    assert provider.model_name == MOCK_MODEL_NAME
