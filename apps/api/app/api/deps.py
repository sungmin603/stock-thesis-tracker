from collections.abc import AsyncGenerator

from sqlalchemy.ext.asyncio import AsyncSession

from app.db.session import get_db_session
from app.services.llm.base import LLMProvider
from app.services.llm.openai_provider import build_llm_provider
from app.services.market_data.base import MarketDataProvider
from app.services.market_data.yfinance_provider import YFinanceMarketDataProvider


async def get_session() -> AsyncGenerator[AsyncSession, None]:
    async for session in get_db_session():
        yield session


def get_market_data_provider() -> MarketDataProvider:
    return YFinanceMarketDataProvider()


def get_llm_provider() -> LLMProvider:
    return build_llm_provider()
