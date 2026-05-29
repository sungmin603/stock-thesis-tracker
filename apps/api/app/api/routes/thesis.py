from uuid import UUID

from fastapi import APIRouter, Depends, HTTPException, Response, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.deps import get_session
from app.schemas.thesis import (
    ThesisCreate,
    ThesisRead,
    ThesisReviewCreate,
    ThesisReviewRead,
    ThesisUpdate,
)
from app.services.thesis_service import ThesisService

router = APIRouter(prefix="/theses", tags=["theses"])


@router.post("", response_model=ThesisRead, status_code=status.HTTP_201_CREATED)
async def create_thesis(
    payload: ThesisCreate, session: AsyncSession = Depends(get_session)
) -> ThesisRead:
    return await ThesisService(session).create(payload)


@router.get("", response_model=list[ThesisRead])
async def list_theses(session: AsyncSession = Depends(get_session)) -> list[ThesisRead]:
    return await ThesisService(session).list_theses()


@router.get("/{thesis_id}", response_model=ThesisRead)
async def get_thesis(thesis_id: UUID, session: AsyncSession = Depends(get_session)) -> ThesisRead:
    thesis = await ThesisService(session).get(thesis_id)
    if thesis is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thesis not found")
    return thesis


@router.patch("/{thesis_id}", response_model=ThesisRead)
async def update_thesis(
    thesis_id: UUID, payload: ThesisUpdate, session: AsyncSession = Depends(get_session)
) -> ThesisRead:
    thesis = await ThesisService(session).update(thesis_id, payload)
    if thesis is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thesis not found")
    return thesis


@router.delete("/{thesis_id}", status_code=status.HTTP_204_NO_CONTENT)
async def delete_thesis(thesis_id: UUID, session: AsyncSession = Depends(get_session)) -> Response:
    deleted = await ThesisService(session).delete(thesis_id)
    if not deleted:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thesis not found")
    return Response(status_code=status.HTTP_204_NO_CONTENT)


@router.post(
    "/{thesis_id}/reviews",
    response_model=ThesisReviewRead,
    status_code=status.HTTP_201_CREATED,
)
async def create_thesis_review(
    thesis_id: UUID,
    payload: ThesisReviewCreate,
    session: AsyncSession = Depends(get_session),
) -> ThesisReviewRead:
    review = await ThesisService(session).create_review(thesis_id, payload)
    if review is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thesis not found")
    return review


@router.get("/{thesis_id}/reviews", response_model=list[ThesisReviewRead])
async def list_thesis_reviews(
    thesis_id: UUID,
    session: AsyncSession = Depends(get_session),
) -> list[ThesisReviewRead]:
    reviews = await ThesisService(session).list_reviews(thesis_id)
    if reviews is None:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Thesis not found")
    return reviews
