from sqlalchemy import Text, cast, func, or_, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.llm_output import LLMOutput


class LLMAuditService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    def _filters(self, query: str | None):
        if not query:
            return None
        pattern = f"%{query}%"
        return or_(
            LLMOutput.purpose.ilike(pattern),
            LLMOutput.model_name.ilike(pattern),
            cast(LLMOutput.input_payload, Text).ilike(pattern),
            cast(LLMOutput.output_payload, Text).ilike(pattern),
        )

    async def list_outputs(self, limit: int = 50, offset: int = 0, query: str | None = None) -> list[LLMOutput]:
        bounded_limit = max(1, min(limit, 100))
        bounded_offset = max(0, offset)
        stmt = select(LLMOutput).order_by(LLMOutput.created_at.desc()).limit(bounded_limit).offset(bounded_offset)
        filters = self._filters(query)
        if filters is not None:
            stmt = stmt.where(filters)
        result = await self.session.execute(stmt)
        return list(result.scalars().all())

    async def count_outputs(self, query: str | None = None) -> int:
        stmt = select(func.count()).select_from(LLMOutput)
        filters = self._filters(query)
        if filters is not None:
            stmt = stmt.where(filters)
        result = await self.session.execute(stmt)
        return int(result.scalar_one())
