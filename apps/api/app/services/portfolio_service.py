from sqlalchemy import func, select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.position import PositionLevel
from app.models.thesis import Thesis
from app.schemas.portfolio import PortfolioSummary, PortfolioSummaryItem


class PortfolioService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def summary(self) -> PortfolioSummary:
        result = await self.session.execute(
            select(Thesis.position_level, func.count(Thesis.id)).group_by(Thesis.position_level)
        )
        counts = {level: count for level, count in result.all()}
        items = [
            PortfolioSummaryItem(position_level=level, count=int(counts.get(level.value, 0)))
            for level in PositionLevel
        ]
        return PortfolioSummary(items=items)
