# Data Sources

## yfinance First

The PoC uses `yfinance` as the first market data provider because it is easy to integrate locally and supports common US tickers plus Yahoo-style international symbols such as `005930.KS`.

## Data Assumptions

- Data is delayed/basic.
- Some fields may be unavailable for a ticker.
- `fast_info` is preferred when available.
- `info` is used as a fallback.
- Company-name search uses yfinance search to resolve likely Yahoo tickers before detail lookup.
- Missing values should be returned as `null`, not treated as fatal errors.

## Future Providers

- Finnhub
- Financial Modeling Prep
- Alpha Vantage
- Korea Investment & Securities

## Real-Time Data

Real-time market data is not required for this PoC. The product is focused on thesis structure and review discipline, not trading execution.
