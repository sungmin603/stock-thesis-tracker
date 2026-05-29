from fastapi import APIRouter, Depends

from app.api.deps import get_market_data_provider
from app.schemas.stock import StockRead
from app.services.market_data.base import MarketDataProvider
from app.services.stock_service import StockService

router = APIRouter(prefix="/stocks", tags=["stocks"])


@router.get("/{ticker}", response_model=StockRead)
async def get_stock(
    ticker: str,
    provider: MarketDataProvider = Depends(get_market_data_provider),
) -> StockRead:
    return await StockService(provider).get_stock(ticker)
