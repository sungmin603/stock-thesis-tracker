import asyncio
from typing import Any

import yfinance as yf

from app.schemas.stock import StockRead, StockSearchResult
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


def _has_basic_stock_data(stock: StockRead) -> bool:
    return any([stock.name, stock.current_price is not None, stock.previous_close is not None, stock.market_cap is not None])


class YFinanceMarketDataProvider(MarketDataProvider):
    async def get_stock(self, ticker: str) -> StockRead:
        normalized = ticker.strip().upper()
        stock = await asyncio.to_thread(self._get_stock_sync, normalized)
        if _has_basic_stock_data(stock):
            return stock

        matches = await self.search_stocks(ticker)
        if matches:
            resolved = matches[0].ticker.upper()
            if resolved != normalized:
                return await asyncio.to_thread(self._get_stock_sync, resolved)
        return stock

    async def search_stocks(self, query: str) -> list[StockSearchResult]:
        normalized = query.strip()
        if not normalized:
            return []
        return await asyncio.to_thread(self._search_stocks_sync, normalized)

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

    def _search_stocks_sync(self, query: str) -> list[StockSearchResult]:
        try:
            search = yf.Search(query, max_results=10)
            quotes = getattr(search, "quotes", None) or []
        except Exception:
            return []

        results: list[StockSearchResult] = []
        seen: set[str] = set()
        for quote in quotes:
            symbol = str(quote.get("symbol") or "").strip().upper()
            if not symbol or symbol in seen:
                continue
            seen.add(symbol)
            results.append(
                StockSearchResult(
                    ticker=symbol,
                    name=quote.get("longname") or quote.get("shortname"),
                    market=quote.get("exchange") or quote.get("exchDisp"),
                    quote_type=quote.get("quoteType") or quote.get("typeDisp"),
                )
            )
        return results

    @staticmethod
    def _get_fast_value(fast_info: Any, key: str) -> Any:
        try:
            return fast_info.get(key)
        except Exception:
            try:
                return getattr(fast_info, key)
            except Exception:
                return None
