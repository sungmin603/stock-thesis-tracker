from sqlalchemy import String
from sqlalchemy.dialects.postgresql import JSONB
from sqlalchemy.orm import Mapped, mapped_column

from app.db.session import Base, UUIDTimestampMixin


class LLMOutput(Base, UUIDTimestampMixin):
    __tablename__ = "llm_outputs"

    purpose: Mapped[str] = mapped_column(String(128))
    input_payload: Mapped[dict] = mapped_column(JSONB)
    output_payload: Mapped[dict] = mapped_column(JSONB)
    model_name: Mapped[str | None] = mapped_column(String(128), nullable=True)
