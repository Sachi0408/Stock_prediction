import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(symbol):
    try:
        ticker = f"{symbol}.NS"
        df = yf.download(ticker, period="2y", interval="1d", progress=False, timeout=10)

        if df.empty:
            raise Exception("Empty dataframe received")

        df.reset_index(inplace=True)
        df["Date"] = pd.to_datetime(df["Date"])
        os.makedirs("../data", exist_ok=True)
        df.to_csv("../data/stock_data.csv", index=False)
        return df

    except Exception as e:
        print("Error:", e)
        return pd.DataFrame()
