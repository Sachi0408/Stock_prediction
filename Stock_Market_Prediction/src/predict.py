import joblib
from data_loader import fetch_stock_data
from features import add_features
import os

TICKER = "RELIANCE.NS"

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
MODEL_PATH = os.path.join(BASE_DIR, "models", "rf_model.joblib")
SCALER_PATH = os.path.join(BASE_DIR, "models", "scaler.joblib")

model = joblib.load(MODEL_PATH)
scaler = joblib.load(SCALER_PATH)

df = fetch_stock_data(TICKER)
df = add_features(df)

features = ['Adj_Close','Volume','MA7','MA21','RSI14','Lag1','Lag2']
X = scaler.transform(df[features])

df['Prediction'] = model.predict(X)
print(df[['Adj_Close','Prediction']].tail())
