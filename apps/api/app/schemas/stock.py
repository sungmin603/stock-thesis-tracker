from pydantic import BaseModel, ConfigDict


class StockRead(BaseModel):
    ticker: str
    name: str | None = None
    market: str | None = None
    currency: str | None = None
    current_price: float | None = None
    previous_close: float | None = None
    market_cap: int | None = None
    sector: str | None = None
    industry: str | None = None
    summary: str | None = None

    model_config = ConfigDict(from_attributes=True)


class StockSearchResult(BaseModel):
    ticker: str
    name: str | None = None
    market: str | None = None
    quote_type: str | None = None


class StockSearchResponse(BaseModel):
    query: str
    results: list[StockSearchResult]
