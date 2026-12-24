# -*- coding: utf-8 -*-
"""
Created on Wed Dec 23 17:59:47 2026

@author: mcamp



# --------------- 1 Example   ----------------------------

import yfinance as yf

ticker_symbol = "AAPL"
shares = 25

# Create a Ticker object and grab the latest price
stock = yf.Ticker(ticker_symbol)
live_price = stock.fast_info["lastPrice"]

position_value = shares * live_price

print(f"{ticker_symbol} Live Price: ${live_price:,.2f}")
print(f"Position Value ({shares} shares): ${position_value:,.2f}")



# --------------- 2 Example   ----------------------------

import yfinance as yf

ticker_symbol = "AAPL"
stock = yf.Ticker(ticker_symbol)

# Download the last 5 trading days of Apple data
hist = stock.history(period="5d")

# Extract just the closing prices as a Python list
closing_prices = hist["Close"].tolist()

first_day = closing_prices[0]
last_day = closing_prices[-1]
weekly_return = (last_day - first_day) / first_day

print(f"5-Day Closing Prices: {[round(p, 2) for p in closing_prices]}")
print(f"5-Day Return: {weekly_return:.2%}")

"""
# --------------- 3 Example   ----------------------------

import yfinance as yf
my_shares = {
    "AAPL": 10,
    "MSFT": 5,
    "NVDA": 15
}

total_portfolio_value = 0.0

for ticker, qty in my_shares.items():
    price = yf.Ticker(ticker).fast_info["lastPrice"]
    value = qty * price
    total_portfolio_value += value
    print(f"{ticker}: {qty} shares @ ${price:,.2f} = ${value:,.2f}")

print("-" * 40)
print(f"Total Portfolio Value: ${total_portfolio_value:,.2f}")


