from app.schemas.stock import StockRead
from app.services.market_data.base import MarketDataProvider
from app.services.stock_service import StockService


class MockMarketDataProvider(MarketDataProvider):
    async def get_stock(self, ticker: str) -> StockRead:
        return StockRead(
            ticker=ticker.upper(),
            name="Apple Inc.",
            market="US",
            currency="USD",
            current_price=190.12,
        )


async def test_stock_lookup_uses_provider() -> None:
    result = await StockService(MockMarketDataProvider()).get_stock("aapl")
    assert result.ticker == "AAPL"
    assert result.name == "Apple Inc."
    assert result.current_price == 190.12
