import yfinance as yf
import pandas as pd
import os

def fetch_stock_data(ticker="AAPL", start="2018-01-01", end="2024-12-31"):
    df = yf.download(ticker, start=start, end=end)
    df.reset_index(inplace=True)

    save_path = "data/stock_data.csv"
    os.makedirs("data", exist_ok=True)
    df.to_csv(save_path, index=False)

    print(f"Data saved to {save_path}")
    return df

if __name__ == "__main__":
    fetch_stock_data("AAPL")  # change ticker if you want
