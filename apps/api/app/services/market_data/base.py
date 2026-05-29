from abc import ABC, abstractmethod

from app.schemas.stock import StockRead, StockSearchResult


class MarketDataProvider(ABC):
    @abstractmethod
    async def get_stock(self, ticker: str) -> StockRead:
        raise NotImplementedError

    async def search_stocks(self, query: str) -> list[StockSearchResult]:
        return []
