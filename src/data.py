import pandas as pd
import yfinance as yf

# Load the stock universe
stocks = pd.read_csv('data/universe.csv')

# Checking the universe data
print(stocks["sector"].value_counts())
print(f"Number of stocks: {len(stocks)}")
print(f"Duplicated stocks: {stocks["ticker"].duplicated().sum()}")

# Making our "ticker" column to a list, so we can download all tickers automatic and not type in all the ticker names by hand
tickers = stocks["ticker"].to_list()
stock_data = yf.download(tickers, period="5y", auto_adjust=True)
stock_data_close = stock_data["Close"]
monthly_price = stock_data_close.resample('ME').last()

print(monthly_price.shape, monthly_price.tail())




