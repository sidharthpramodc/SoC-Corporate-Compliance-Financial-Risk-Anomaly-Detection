#read_csv.py
import pandas as pd
df = pd.read_csv("AAPL_stock_data.csv")
print(df.head())
print(df.shape)
