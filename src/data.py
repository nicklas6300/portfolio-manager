import pandas as pd
import yfinance as yf
from pathlib import Path

# Load the stock universe
stocks = pd.read_csv('data/universe.csv')

# Checking the universe data
print(stocks["sector"].value_counts())
print(f"Number of stocks: {len(stocks)}")
print(f"Duplicated stocks: {stocks["ticker"].duplicated().sum()}")


# Making our "ticker" column to a list, so we can download all tickers automatic and not type in all the ticker names by hand
tickers = stocks["ticker"].to_list()

# Checking if we are already have our stock price series, or we need to download them
prices_cache = Path('data/prices_cache.csv')

if prices_cache.exists():
    print("Found the prices")
    stock_data_close = pd.read_csv(prices_cache, parse_dates=['Date'], index_col='Date')
    
else:
    print("No prices yet")
    stock_data = yf.download(tickers, period="5y", auto_adjust=True)
    stock_data_close = stock_data["Close"]
    stock_data_close.to_csv(prices_cache)

monthly_price = stock_data_close.resample('ME').last()

print(monthly_price.shape, monthly_price.tail())

# We are seeing if there are any tickers that doesnt have stock price data in our periode
print(stock_data_close.isna().sum())

