#download_stock_data.py
import yfinance as yf

df = yf.download("AAPL",start = "2020-01-01", end = "2025-01-01")
print(df.head())
df.to_csv("AAPL_stock_data.csv")

print("Stock data downloaded and saved to AAPL_stock_data.csv successfully.")
