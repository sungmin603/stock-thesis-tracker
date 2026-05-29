import asyncio
import sys
from pathlib import Path

ROOT_DIR = Path(__file__).resolve().parents[1]
sys.path.append(str(ROOT_DIR / "apps" / "api"))

from app.db.session import AsyncSessionLocal
from app.schemas.thesis import ThesisCreate
from app.services.thesis_service import ThesisService


async def main() -> None:
    async with AsyncSessionLocal() as session:
        service = ThesisService(session)
        await service.create(
            ThesisCreate(
                ticker="AAPL",
                company_name="Apple Inc.",
                buy_reasons=["Ecosystem durability and services mix are worth tracking."],
                risk_factors=["Valuation and hardware cycle risk need regular review."],
                exit_conditions=["Review if services growth or margin quality deteriorates."],
                expected_period="1-3 years",
                target_price_note="No fixed target in PoC.",
                position_level="WATCHLIST",
                status="ACTIVE",
            )
        )


if __name__ == "__main__":
    asyncio.run(main())
