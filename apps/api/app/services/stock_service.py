from app.schemas.stock import StockRead
from app.services.market_data.base import MarketDataProvider


class StockService:
    def __init__(self, provider: MarketDataProvider) -> None:
        self.provider = provider

    async def get_stock(self, ticker: str) -> StockRead:
        return await self.provider.get_stock(ticker)
