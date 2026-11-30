import logging

from extract import extract_prices
from transform import transform_prices
from load import load_prices

WATCHLIST = ["AAPL", "MSFT", "NVDA", "AMZN", "GOOGL", "META", "TSLA", "SPY"]

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s %(levelname)s %(message)s",
)
log = logging.getLogger("pipeline")


def run(tickers: list[str], period: str = "1mo") -> list[str]:
    """Run E -> T -> L for each ticker. Returns list of tickers that failed."""
    failed = []

    for ticker in tickers:
        try:
            raw = extract_prices(ticker, period=period)
            if raw.empty:
                raise ValueError("no data returned")

            df = transform_prices(raw, ticker)
            n = load_prices(df)
            log.info("%s: loaded %d rows", ticker, n)

        except Exception as e:
            log.error("%s: FAILED - %s", ticker, e)
            failed.append(ticker)

    log.info("Done. %d ok, %d failed: %s",
             len(tickers) - len(failed), len(failed), failed)
    return failed


if __name__ == "__main__":
    run(WATCHLIST)