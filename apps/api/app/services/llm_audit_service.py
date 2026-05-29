from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.llm_output import LLMOutput


class LLMAuditService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def list_outputs(self, limit: int = 50) -> list[LLMOutput]:
        bounded_limit = max(1, min(limit, 100))
        result = await self.session.execute(
            select(LLMOutput).order_by(LLMOutput.created_at.desc()).limit(bounded_limit)
        )
        return list(result.scalars().all())
