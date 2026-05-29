from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base, UUIDTimestampMixin


class Stock(Base, UUIDTimestampMixin):
    __tablename__ = "stocks"

    ticker: Mapped[str] = mapped_column(String(32), unique=True, index=True)
    name: Mapped[str | None] = mapped_column(String(255), nullable=True)
    market: Mapped[str | None] = mapped_column(String(64), nullable=True)
    currency: Mapped[str | None] = mapped_column(String(16), nullable=True)
    sector: Mapped[str | None] = mapped_column(String(128), nullable=True)
    industry: Mapped[str | None] = mapped_column(String(128), nullable=True)
