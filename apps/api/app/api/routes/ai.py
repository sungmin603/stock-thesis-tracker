from fastapi import APIRouter, Depends, Query
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_llm_provider, get_session
from app.models.llm_output import LLMOutput
from app.schemas.ai import LLMOutputRead, ThesisDefaultsResponse, ThesisDraftRequest, ThesisDraftResponse
from app.services.llm.base import LLMProvider
from app.services.llm.default_templates import get_default_thesis_response
from app.services.llm_audit_service import LLMAuditService

router = APIRouter(prefix="/ai", tags=["ai"])


@router.get("/thesis-defaults", response_model=ThesisDefaultsResponse)
async def get_thesis_defaults() -> ThesisDefaultsResponse:
    return get_default_thesis_response()


@router.post("/thesis-draft", response_model=ThesisDraftResponse)
async def generate_thesis_draft(
    payload: ThesisDraftRequest,
    provider: LLMProvider = Depends(get_llm_provider),
    session: AsyncSession = Depends(get_session),
) -> ThesisDraftResponse:
    response = await provider.generate_thesis_draft(payload)
    session.add(
        LLMOutput(
            purpose="thesis_draft",
            input_payload=payload.model_dump(mode="json"),
            output_payload=response.model_dump(mode="json"),
            model_name=provider.model_name,
        )
    )
    await session.commit()
    return response


@router.get("/llm-outputs", response_model=list[LLMOutputRead])
async def list_llm_outputs(
    limit: int = Query(default=50, ge=1, le=100),
    session: AsyncSession = Depends(get_session),
) -> list[LLMOutputRead]:
    outputs = await LLMAuditService(session).list_outputs(limit=limit)
    return [
        LLMOutputRead(
            id=str(output.id),
            purpose=output.purpose,
            input_payload=output.input_payload,
            output_payload=output.output_payload,
            model_name=output.model_name,
            created_at=output.created_at.isoformat(),
        )
        for output in outputs
    ]
