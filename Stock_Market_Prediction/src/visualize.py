import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio

# Force browser renderer
pio.renderers.default = "browser"

df = pd.read_csv("data\stock_data.csv")

fig = go.Figure()
fig.add_trace(go.Scatter(x=df["Date"], y=df["Close"], mode='lines', name='Close Price'))

fig.update_layout(
    title="Stock Price Trend",
    xaxis_title="Date",
    yaxis_title="Price"
)

fig.show()
