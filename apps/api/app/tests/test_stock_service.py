from app.schemas.stock import StockRead, StockSearchResult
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

    async def search_stocks(self, query: str) -> list[StockSearchResult]:
        return [StockSearchResult(ticker="AAPL", name="Apple Inc.", market="NMS", quote_type="EQUITY")]


async def test_stock_lookup_uses_provider() -> None:
    result = await StockService(MockMarketDataProvider()).get_stock("aapl")
    assert result.ticker == "AAPL"
    assert result.name == "Apple Inc."
    assert result.current_price == 190.12


async def test_stock_search_uses_provider() -> None:
    results = await StockService(MockMarketDataProvider()).search_stocks("Apple")
    assert results[0].ticker == "AAPL"
    assert results[0].name == "Apple Inc."
