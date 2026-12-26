# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 19:02:52 2026

@author: mcamp

# PRACTICE EXERCISES

# Try these in Google Colab or your local notebook:

# 1. Multi-Asset Comparison: Use yf.download() to pull 1 year of closing prices 
# for "GLD" (Gold ETF), "SPY" (S&P 500 ETF), and "ETH-USD" (Ethereum).
# Align the dates with .dropna() and calculate the total 1-year percentage return for each.

# 2. Fundamental Screening: Write a for loop over ["AAPL", "MSFT", "GOOGL", "AMZN"] 
# that uses yf.Ticker(t).info to print each company's trailingPE and profitMargins.

# 3. Macro Check: Pull the US Unemployment Rate from FRED using series ID UNRATE
#  ([https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE]
#  (https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE)) 
#  and print the average unemployment rate over the last 12 months.


"""

# --------------Exercise 1: Multi-Asset Comparison---------------------------------

import yfinance as yf

tickers = ["GLD", "SPY", "ETH-USD"]

# 1. Pull 1 year of adjusted closing prices
prices = yf.download(tickers, period="1y", auto_adjust=True)["Close"]

# 2. Align dates (drops weekends/holidays where GLD and SPY don't trade)
aligned_prices = prices.dropna()

# 3. Calculate total 1-year return: (Last Price - First Price) / First Price
total_returns = (aligned_prices.iloc[-1] - aligned_prices.iloc[0]) / aligned_prices.iloc[0]

print("=== 1-Year Total Returns ===")
for ticker, ret in total_returns.items():
    print(f"{ticker}: {ret:.2%}")
    

    
# -------------- Exercise 2: Fundamental Screening-------------------------------
    
import yfinance as yf

tickers = ["AAPL", "MSFT", "GOOGL", "AMZN"]

print(f"{'Ticker':<8} | {'Trailing P/E':<14} | {'Profit Margin':<14}")
print("-" * 42)

for t in tickers:
    info = yf.Ticker(t).info
    
    # Use .get() so the script won't crash if a metric is missing
    pe = info.get("trailingPE")
    margin = info.get("profitMargins")
    
    pe_str = f"{pe:.2f}" if pe is not None else "N/A"
    margin_str = f"{margin:.2%}" if margin is not None else "N/A"
    
    print(f"{t:<8} | {pe_str:<14} | {margin_str:<14}")
    

    
# --------------------Exercise 3: Macro Check (FRED Unemployment Rate)--------
    
import pandas as pd

url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=UNRATE"

# Load the CSV, parse dates, and set the date column as the index
unrate = pd.read_csv(url, parse_dates=["observation_date"], index_col="observation_date")

# Grab the last 12 monthly observations and calculate the mean
last_12_months = unrate["UNRATE"].tail(12)
avg_unrate = last_12_months.mean()

print("Last 12 Months of US Unemployment Rate (%):")
print(last_12_months)
print("-" * 40)
print(f"12-Month Average Unemployment Rate: {avg_unrate:.2f}%")

