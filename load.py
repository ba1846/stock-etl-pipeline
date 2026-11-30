import sqlite3
import pandas as pd

DB_PATH = "stocks.db"

CREATE_TABLE_SQL = """
CREATE TABLE IF NOT EXISTS daily_prices (
    ticker     TEXT    NOT NULL,
    date       TEXT    NOT NULL,
    open       REAL,
    high       REAL,
    low        REAL,
    close      REAL,
    adj_close  REAL,
    volume     INTEGER,
    PRIMARY KEY (ticker, date)
);
"""

UPSERT_SQL = """
INSERT INTO daily_prices (ticker, date, open, high, low, close, adj_close, volume)
VALUES (?, ?, ?, ?, ?, ?, ?, ?)
ON CONFLICT (ticker, date) DO UPDATE SET
    open      = excluded.open,
    high      = excluded.high,
    low       = excluded.low,
    close     = excluded.close,
    adj_close = excluded.adj_close,
    volume    = excluded.volume;
"""


def load_prices(df: pd.DataFrame, db_path: str = DB_PATH) -> int:
    """Upsert tidy price rows into SQLite. Returns number of rows processed."""
    rows = df.copy()
    rows["date"] = rows["date"].dt.strftime("%Y-%m-%d")
    records = list(rows.itertuples(index=False, name=None))

    with sqlite3.connect(db_path) as conn:
        conn.execute(CREATE_TABLE_SQL)
        conn.executemany(UPSERT_SQL, records)

    return len(records)


if __name__ == "__main__":
    from extract import extract_prices
    from transform import transform_prices

    df = transform_prices(extract_prices("AAPL"), "AAPL")
    n = load_prices(df)
    print(f"Processed {n} rows")

    with sqlite3.connect(DB_PATH) as conn:
        total = conn.execute("SELECT COUNT(*) FROM daily_prices").fetchone()[0]
        print(f"Rows in table: {total}")