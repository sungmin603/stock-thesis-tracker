from app.schemas.stock import StockRead, StockSearchResult
from app.services.market_data.base import MarketDataProvider


class StockService:
    def __init__(self, provider: MarketDataProvider) -> None:
        self.provider = provider

    async def get_stock(self, ticker_or_name: str) -> StockRead:
        return await self.provider.get_stock(ticker_or_name)

    async def search_stocks(self, query: str) -> list[StockSearchResult]:
        return await self.provider.search_stocks(query)
