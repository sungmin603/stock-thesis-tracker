from abc import ABC, abstractmethod

from app.schemas.stock import StockRead


class MarketDataProvider(ABC):
    @abstractmethod
    async def get_stock(self, ticker: str) -> StockRead:
        raise NotImplementedError
