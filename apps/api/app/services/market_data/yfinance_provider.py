import asyncio
from typing import Any

import yfinance as yf

from app.schemas.stock import StockRead
from app.services.market_data.base import MarketDataProvider


def _safe_number(value: Any) -> float | int | None:
    if value is None:
        return None
    try:
        if isinstance(value, bool):
            return None
        return float(value)
    except (TypeError, ValueError):
        return None


def _market_from_ticker(ticker: str, exchange: str | None) -> str | None:
    upper = ticker.upper()
    if upper.endswith((".KS", ".KQ")):
        return "KR"
    if exchange:
        return exchange
    return "US" if "." not in upper else None


class YFinanceMarketDataProvider(MarketDataProvider):
    async def get_stock(self, ticker: str) -> StockRead:
        normalized = ticker.strip().upper()
        return await asyncio.to_thread(self._get_stock_sync, normalized)

    def _get_stock_sync(self, ticker: str) -> StockRead:
        try:
            stock = yf.Ticker(ticker)
            fast_info = getattr(stock, "fast_info", {}) or {}
            info = stock.info or {}
        except Exception:
            return StockRead(ticker=ticker)

        current_price = _safe_number(
            self._get_fast_value(fast_info, "last_price")
            or info.get("currentPrice")
            or info.get("regularMarketPrice")
        )
        previous_close = _safe_number(
            self._get_fast_value(fast_info, "previous_close")
            or info.get("previousClose")
            or info.get("regularMarketPreviousClose")
        )
        market_cap = _safe_number(
            self._get_fast_value(fast_info, "market_cap") or info.get("marketCap")
        )

        return StockRead(
            ticker=ticker,
            name=info.get("longName") or info.get("shortName"),
            market=_market_from_ticker(ticker, info.get("exchange")),
            currency=self._get_fast_value(fast_info, "currency") or info.get("currency"),
            current_price=float(current_price) if current_price is not None else None,
            previous_close=float(previous_close) if previous_close is not None else None,
            market_cap=int(market_cap) if market_cap is not None else None,
            sector=info.get("sector"),
            industry=info.get("industry"),
            summary=info.get("longBusinessSummary"),
        )

    @staticmethod
    def _get_fast_value(fast_info: Any, key: str) -> Any:
        try:
            return fast_info.get(key)
        except Exception:
            try:
                return getattr(fast_info, key)
            except Exception:
                return None
