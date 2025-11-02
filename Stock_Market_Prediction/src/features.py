import pandas as pd

def compute_rsi(series, period=14):
    delta = series.diff()
    gain = delta.clip(lower=0)
    loss = -delta.clip(upper=0)
    avg_gain = gain.rolling(period).mean()
    avg_loss = loss.rolling(period).mean()
    rs = avg_gain / avg_loss
    return 100 - (100 / (1 + rs))

def add_features(df):
    df['Return'] = df['Adj_Close'].pct_change()
    df['MA7'] = df['Adj_Close'].rolling(7).mean()
    df['MA21'] = df['Adj_Close'].rolling(21).mean()
    df['RSI14'] = compute_rsi(df['Adj_Close'])
    df['Lag1'] = df['Adj_Close'].shift(1)
    df['Lag2'] = df['Adj_Close'].shift(2)
    df['Target'] = df['Adj_Close'].shift(-1)
    df.dropna(inplace=True)
    return df
