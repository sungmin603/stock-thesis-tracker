from __future__ import annotations

from uuid import UUID

from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.models.thesis import Thesis, ThesisReview
from app.schemas.thesis import ThesisCreate, ThesisReviewCreate, ThesisUpdate


class ThesisService:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, payload: ThesisCreate) -> Thesis:
        thesis = Thesis(**payload.model_dump(mode="json"))
        thesis.ticker = thesis.ticker.upper()
        self.session.add(thesis)
        await self.session.commit()
        await self.session.refresh(thesis)
        return thesis

    async def list_theses(self) -> list[Thesis]:
        result = await self.session.execute(select(Thesis).order_by(Thesis.created_at.desc()))
        return list(result.scalars().all())

    async def get(self, thesis_id: UUID) -> Thesis | None:
        return await self.session.get(Thesis, thesis_id)

    async def update(self, thesis_id: UUID, payload: ThesisUpdate) -> Thesis | None:
        thesis = await self.get(thesis_id)
        if thesis is None:
            return None
        for key, value in payload.model_dump(exclude_unset=True, mode="json").items():
            setattr(thesis, key, value)
        await self.session.commit()
        await self.session.refresh(thesis)
        return thesis

    async def delete(self, thesis_id: UUID) -> bool:
        thesis = await self.get(thesis_id)
        if thesis is None:
            return False
        await self.session.delete(thesis)
        await self.session.commit()
        return True

    async def create_review(
        self, thesis_id: UUID, payload: ThesisReviewCreate
    ) -> ThesisReview | None:
        thesis = await self.get(thesis_id)
        if thesis is None:
            return None
        review = ThesisReview(
            thesis_id=thesis_id,
            status=payload.status.value,
            review_note=payload.review_note,
        )
        thesis.status = payload.status.value
        self.session.add(review)
        await self.session.commit()
        await self.session.refresh(review)
        return review

    async def list_reviews(self, thesis_id: UUID) -> list[ThesisReview] | None:
        thesis = await self.get(thesis_id)
        if thesis is None:
            return None
        result = await self.session.execute(
            select(ThesisReview)
            .where(ThesisReview.thesis_id == thesis_id)
            .order_by(ThesisReview.created_at.desc())
        )
        return list(result.scalars().all())
