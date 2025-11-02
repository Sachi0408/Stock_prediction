import streamlit as st
import pandas as pd
import os
from src.fetch_save import fetch_stock_data
import plotly.graph_objects as go

st.set_page_config(page_title="Stock Market Dashboard", layout="wide")

st.title("Indian Stock Market Dashboard")

stock_symbol = st.sidebar.text_input("Enter NSE Stock Symbol (e.g., RELIANCE, TCS, INFY)", "TCS")

def load_data(symbol):
    if os.path.exists("data/stock_data.csv"):
        df = pd.read_csv("data/stock_data.csv")
        df["Date"] = pd.to_datetime(df["Date"])
        return df
    else:
        st.warning("Downloading stock data...")
        df = fetch_stock_data(symbol)
        if df.empty:
            st.error("Failed to fetch data. Check stock symbol or internet.")
            st.stop()
        return df

df = load_data(stock_symbol)

start_date = st.sidebar.date_input("Start Date", df["Date"].min().date())
end_date = st.sidebar.date_input("End Date", df["Date"].max().date())

df = df[(df["Date"] >= pd.to_datetime(start_date)) & (df["Date"] <= pd.to_datetime(end_date))]

st.subheader(f"Stock Closing Price: {stock_symbol} (NSE)")
fig = go.Figure()
fig.add_trace(go.Scatter(x=df["Date"], y=df["Close"], mode="lines", name="Close Price"))
fig.update_layout(xaxis_title="Date", yaxis_title="Price (₹)")
st.plotly_chart(fig, use_container_width=True)

st.subheader("Data Preview")
st.dataframe(df)
