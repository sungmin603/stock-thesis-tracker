from datetime import datetime, timezone
from uuid import UUID as PyUUID
from uuid import uuid4

from sqlalchemy import DateTime, ForeignKey, String, Text
from sqlalchemy.dialects.postgresql import JSONB, UUID
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.session import Base, UUIDTimestampMixin


class Thesis(Base, UUIDTimestampMixin):
    __tablename__ = "theses"

    ticker: Mapped[str] = mapped_column(String(32), index=True)
    company_name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    buy_reasons: Mapped[list[str]] = mapped_column(JSONB, default=list)
    risk_factors: Mapped[list[str]] = mapped_column(JSONB, default=list)
    exit_conditions: Mapped[list[str]] = mapped_column(JSONB, default=list)
    expected_period: Mapped[str | None] = mapped_column(String(128), nullable=True)
    target_price_note: Mapped[str | None] = mapped_column(String(255), nullable=True)
    position_level: Mapped[str] = mapped_column(String(32))
    status: Mapped[str] = mapped_column(String(32))

    reviews: Mapped[list["ThesisReview"]] = relationship(
        back_populates="thesis", cascade="all, delete-orphan"
    )


class ThesisReview(Base):
    __tablename__ = "thesis_reviews"

    id: Mapped[PyUUID] = mapped_column(UUID(as_uuid=True), primary_key=True, default=uuid4)
    thesis_id: Mapped[PyUUID] = mapped_column(
        UUID(as_uuid=True), ForeignKey("theses.id", ondelete="CASCADE"), nullable=False
    )
    status: Mapped[str] = mapped_column(String(32))
    review_note: Mapped[str] = mapped_column(Text)
    created_at: Mapped[datetime] = mapped_column(
        DateTime(timezone=True), default=lambda: datetime.now(timezone.utc), nullable=False
    )

    thesis: Mapped[Thesis] = relationship(back_populates="reviews")
