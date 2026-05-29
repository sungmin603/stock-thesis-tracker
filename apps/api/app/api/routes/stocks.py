from fastapi import APIRouter, Depends, Query

from app.api.deps import get_market_data_provider
from app.schemas.stock import StockRead, StockSearchResponse
from app.services.market_data.base import MarketDataProvider
from app.services.stock_service import StockService

router = APIRouter(prefix="/stocks", tags=["stocks"])


@router.get("/search", response_model=StockSearchResponse)
async def search_stocks(
    query: str = Query(min_length=1, max_length=80),
    provider: MarketDataProvider = Depends(get_market_data_provider),
) -> StockSearchResponse:
    results = await StockService(provider).search_stocks(query)
    return StockSearchResponse(query=query, results=results)


@router.get("/{ticker_or_name}", response_model=StockRead)
async def get_stock(
    ticker_or_name: str,
    provider: MarketDataProvider = Depends(get_market_data_provider),
) -> StockRead:
    return await StockService(provider).get_stock(ticker_or_name)
