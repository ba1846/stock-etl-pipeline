import pandas as pd


def transform_prices(raw: pd.DataFrame, ticker: str) -> pd.DataFrame:
    """Turn yfinance's raw output into a flat, tidy table."""
    df = raw.copy()

    # 1. Flatten the header: keep only the 'Price' level (Close, High, ...)
    df.columns = df.columns.get_level_values("Price")

    # 2. Move Date out of the index and into a regular column
    df = df.reset_index()

    # 3. Record which ticker each row belongs to
    df["ticker"] = ticker

    # 4. Standardize names: 'Adj Close' -> 'adj_close'
    df.columns = [c.lower().replace(" ", "_") for c in df.columns]

    # 5. Pick and order the columns explicitly
    return df[["ticker", "date", "open", "high", "low", "close", "adj_close", "volume"]]


if __name__ == "__main__":
    from extract import extract_prices

    raw = extract_prices("AAPL")
    df = transform_prices(raw, "AAPL")
    print(df.head())
    print(df.dtypes)