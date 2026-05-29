from pydantic import BaseModel

from app.models.position import PositionLevel


class PortfolioSummaryItem(BaseModel):
    position_level: PositionLevel
    count: int


class PortfolioSummary(BaseModel):
    items: list[PortfolioSummaryItem]
