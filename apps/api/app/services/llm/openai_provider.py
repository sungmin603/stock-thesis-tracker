import json
import logging
from typing import Any

import httpx
from openai import AsyncOpenAI

from app.core.config import settings
from app.schemas.ai import ThesisDraft, ThesisDraftRequest, ThesisDraftResponse
from app.services.llm.base import LLMProvider
from app.services.llm.default_templates import (
    DEFAULT_MODEL_NAME,
    DISCLAIMER,
    build_default_thesis_draft,
)
from app.services.llm.prompts import THESIS_SYSTEM_PROMPT, build_thesis_user_prompt

logger = logging.getLogger(__name__)
MOCK_MODEL_NAME = DEFAULT_MODEL_NAME


def mock_thesis_draft(request: ThesisDraftRequest) -> ThesisDraftResponse:
    return build_default_thesis_draft(request)


def _extract_json_object(content: str) -> dict[str, Any]:
    try:
        return json.loads(content)
    except json.JSONDecodeError:
        start = content.find("{")
        end = content.rfind("}")
        if start == -1 or end == -1 or end <= start:
            raise
        return json.loads(content[start : end + 1])


def _coerce_response(ticker: str, data: dict[str, Any]) -> ThesisDraftResponse:
    draft = data.get("draft", data)
    draft["disclaimer"] = DISCLAIMER
    return ThesisDraftResponse(ticker=ticker.upper(), draft=ThesisDraft(**draft))


class DefaultTemplateLLMProvider(LLMProvider):
    @property
    def model_name(self) -> str | None:
        return DEFAULT_MODEL_NAME

    async def generate_thesis_draft(self, request: ThesisDraftRequest) -> ThesisDraftResponse:
        return build_default_thesis_draft(request)


class OpenAICompatibleLLMProvider(LLMProvider):
    def __init__(
        self,
        *,
        api_key: str | None = None,
        base_url: str | None = None,
        model: str | None = None,
        provider_name: str = "openai",
    ) -> None:
        self.api_key = api_key if api_key is not None else settings.openai_api_key
        self.base_url = base_url if base_url is not None else settings.openai_base_url
        self.model = model if model is not None else settings.openai_model
        self.provider_name = provider_name
        self._last_model_name = self.model if self.api_key else DEFAULT_MODEL_NAME

    @property
    def model_name(self) -> str | None:
        return self._last_model_name

    async def generate_thesis_draft(self, request: ThesisDraftRequest) -> ThesisDraftResponse:
        if not self.api_key:
            self._last_model_name = DEFAULT_MODEL_NAME
            return build_default_thesis_draft(request)

        try:
            client = AsyncOpenAI(api_key=self.api_key, base_url=self.base_url)
            payload = request.model_dump()
            response = await client.chat.completions.create(
                model=self.model,
                messages=[
                    {"role": "system", "content": THESIS_SYSTEM_PROMPT},
                    {"role": "user", "content": build_thesis_user_prompt(payload)},
                ],
                response_format={"type": "json_object"},
                temperature=0.3,
            )
            content = response.choices[0].message.content or "{}"
            self._last_model_name = self.model
            return _coerce_response(request.ticker, _extract_json_object(content))
        except Exception:
            if settings.llm_fallback_to_defaults:
                logger.exception("%s LLM call failed; falling back to default templates", self.provider_name)
                self._last_model_name = DEFAULT_MODEL_NAME
                return build_default_thesis_draft(request)
            raise


class ClaudeLLMProvider(LLMProvider):
    def __init__(self) -> None:
        self._last_model_name = settings.anthropic_model if settings.anthropic_api_key else DEFAULT_MODEL_NAME

    @property
    def model_name(self) -> str | None:
        return self._last_model_name

    async def generate_thesis_draft(self, request: ThesisDraftRequest) -> ThesisDraftResponse:
        if not settings.anthropic_api_key:
            self._last_model_name = DEFAULT_MODEL_NAME
            return build_default_thesis_draft(request)

        try:
            async with httpx.AsyncClient(timeout=30) as client:
                response = await client.post(
                    f"{settings.anthropic_base_url.rstrip('/')}/messages",
                    headers={
                        "x-api-key": settings.anthropic_api_key,
                        "anthropic-version": "2023-06-01",
                        "content-type": "application/json",
                    },
                    json={
                        "model": settings.anthropic_model,
                        "max_tokens": 1200,
                        "temperature": 0.3,
                        "system": THESIS_SYSTEM_PROMPT,
                        "messages": [
                            {"role": "user", "content": build_thesis_user_prompt(request.model_dump())}
                        ],
                    },
                )
                response.raise_for_status()
            data = response.json()
            content = "".join(
                block.get("text", "")
                for block in data.get("content", [])
                if block.get("type") == "text"
            )
            self._last_model_name = settings.anthropic_model
            return _coerce_response(request.ticker, _extract_json_object(content))
        except Exception:
            if settings.llm_fallback_to_defaults:
                logger.exception("Claude LLM call failed; falling back to default templates")
                self._last_model_name = DEFAULT_MODEL_NAME
                return build_default_thesis_draft(request)
            raise


def build_llm_provider() -> LLMProvider:
    provider = settings.llm_provider.lower().strip()
    if provider in {"", "mock", "default", "defaults"}:
        return DefaultTemplateLLMProvider()
    if provider == "openai":
        return OpenAICompatibleLLMProvider(provider_name="openai")
    if provider == "gemini":
        return OpenAICompatibleLLMProvider(
            api_key=settings.gemini_api_key,
            base_url=settings.gemini_base_url,
            model=settings.gemini_model,
            provider_name="gemini",
        )
    if provider in {"claude", "anthropic"}:
        return ClaudeLLMProvider()
    if provider in {"openai_compatible", "compatible"}:
        return OpenAICompatibleLLMProvider(
            api_key=settings.openai_compatible_api_key,
            base_url=settings.openai_compatible_base_url,
            model=settings.openai_compatible_model,
            provider_name="openai_compatible",
        )
    return DefaultTemplateLLMProvider()
