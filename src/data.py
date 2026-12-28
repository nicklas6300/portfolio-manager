import pandas as pd
stocks = pd.read_csv('data/universe.csv')

print(stocks["sector"].value_counts())
print(f"Number of stocks: {len(stocks)}")
print(f"Duplicated stocks: {stocks["ticker"].duplicated().sum()}")

