from datetime import datetime
from uuid import UUID

from pydantic import BaseModel, ConfigDict, Field

from app.models.position import PositionLevel, ThesisStatus


class ThesisBase(BaseModel):
    ticker: str = Field(min_length=1, max_length=32)
    company_name: str | None = None
    buy_reasons: list[str] = Field(default_factory=list)
    risk_factors: list[str] = Field(default_factory=list)
    exit_conditions: list[str] = Field(default_factory=list)
    expected_period: str | None = None
    target_price_note: str | None = None
    position_level: PositionLevel = PositionLevel.WATCHLIST
    status: ThesisStatus = ThesisStatus.ACTIVE


class ThesisCreate(ThesisBase):
    pass


class ThesisUpdate(BaseModel):
    company_name: str | None = None
    buy_reasons: list[str] | None = None
    risk_factors: list[str] | None = None
    exit_conditions: list[str] | None = None
    expected_period: str | None = None
    target_price_note: str | None = None
    position_level: PositionLevel | None = None
    status: ThesisStatus | None = None


class ThesisRead(ThesisBase):
    id: UUID
    created_at: datetime
    updated_at: datetime

    model_config = ConfigDict(from_attributes=True)


class ThesisReviewCreate(BaseModel):
    status: ThesisStatus
    review_note: str = Field(min_length=1)


class ThesisReviewRead(BaseModel):
    id: UUID
    thesis_id: UUID
    status: ThesisStatus
    review_note: str
    created_at: datetime

    model_config = ConfigDict(from_attributes=True)
