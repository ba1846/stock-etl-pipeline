# Import necessary libraries
import yfinance as yf
import pandas as pd

def extract_prices(ticker: str, period: str = "1mo") -> pd.DataFrame:
   df = yf.download(
         ticker,
         period=period,
         interval="1d",
         auto_adjust=False,
         progress=False,
   )
   return df


if __name__ == "__main__":
   df = extract_prices("AAPL")
   print (df.head())
   print (df.columns)
   print (df.dtypes)