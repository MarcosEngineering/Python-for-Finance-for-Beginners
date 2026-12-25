# -*- coding: utf-8 -*-
"""
Created on Thu Dec 24 13:50:27 2026

@author: mcamp



# ---------------- Example 1 ------------------------------

import yfinance as yf

# Fetch 1 year of daily market data
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")

print(df.head())  # Preview the first 5 rows



# ---------------- Example 2 ------------------------------

import yfinance as yf
import numpy as np

# Fetch 1 year of daily market data
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")

# Convert the 'Close' prices from yfinance into a NumPy array
prices = df["Close"].to_numpy()

# Vectorized math: Suppose you own 15 shares. Calculate daily position value instantly.
shares = 15
position_values = prices * shares

# Calculate daily percentage returns using array slicing (today vs. yesterday)
daily_returns = (prices[1:] - prices[:-1]) / prices[:-1]

print(f"Latest Position Value: ${position_values[-1]:,.2f}")
print(f"First 10 Daily Returns: {np.round(daily_returns[:10] * 100, 2)}%")



# ---------------- Example 3 ------------------------------

import yfinance as yf
import numpy as np

# Fetch 1 year of daily market data
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")


# Convert the 'Close' prices from yfinance into a NumPy array
prices = df["Close"].to_numpy()

mean_price = np.mean(prices)
max_price = np.max(prices)
min_price = np.min(prices)

# Calculate daily percentage returns using array slicing (today vs. yesterday)
daily_returns = (prices[1:] - prices[:-1]) / prices[:-1]

# Standard deviation of daily returns (a core measure of volatility)
daily_volatility = np.std(daily_returns)

print(f"1-Year Average Price: ${mean_price:.2f}")
print(f"52-Week Range: ${min_price:.2f} - ${max_price:.2f}")
print(f"Daily Volatility: {daily_volatility:.2%}")



# ---------------- Example 4 ------------------------------

import yfinance as yf

# Fetch 1 year of daily market data
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")

# Inspect the structure and summary statistics of the DataFrame
print(df.info())
print(df.describe())

# Extract a single column (returns a Pandas Series)
close_series = df["Close"]

# Extract multiple columns (returns a smaller DataFrame)
ohlc = df[["Open", "High", "Low", "Close"]]

# Add a new calculated column: Daily Price Range
df["Intraday_Range"] = df["High"] - df["Low"]
print(df[["Close", "Intraday_Range"]].tail())



# ---------------- Example 4 ------------------------------

import yfinance as yf
import pandas as pd


# Fetch 1 year of daily market data
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")


# Save your yfinance data to a CSV file
df.to_csv("aapl_1y.csv")

# Read it back into Pandas
df_csv = pd.read_csv("aapl_1y.csv")

# Check how many missing values exist in each column
print(df_csv.isna().sum())

# Option 1: Drop any row that contains a missing value
df_dropped = df_csv.dropna()

# Option 2: Forward-fill (carry the previous trading day's price forward — common in finance)
df_filled = df_csv.ffill()

# Find all trading days where the stock closed higher than it opened ("Green Days")
green_days = df[df["Close"] > df["Open"]]

# Find high-volume days (Volume above the 1-year average)
avg_volume = df["Volume"].mean()
high_vol_days = df[df["Volume"] > avg_volume]

print(f"Total Green Days: {len(green_days)} out of {len(df)}")
print(f"High-Volume Days: {len(high_vol_days)}")




# ---------------- Example 5 ------------------------------

import yfinance as yf
import pandas as pd

# 1. Fetch 1 year of real AAPL data and save it to a CSV file
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")
df.to_csv("aapl_1y.csv")

# 2. Read the CSV back into Pandas (at this point, 'Date' is plain text)
df_csv = pd.read_csv("aapl_1y.csv")

print("=== BEFORE ===")
print(df_csv[["Date", "Close"]].head(3))
print("Index type:", type(df_csv.index))

# 3. Convert the 'Date' column to datetime and set it as the index
df_csv["Date"] = pd.to_datetime(df_csv["Date"], utc=True)
df_csv = df_csv.set_index("Date")

print("\n=== AFTER ===")
print(df_csv[["Close"]].head(3))
print("Index type:", type(df_csv.index))

"""

# ---------------- Example 6 ------------------------------

import yfinance as yf


# Fetch 1 year of daily market data
aapl = yf.Ticker("AAPL")
df = aapl.history(period="1y")

# Get the closing price at the end of each month
monthly_close = df["Close"].resample("ME").last()

# Get total trading volume per month
monthly_volume = df["Volume"].resample("ME").sum()

print("Monthly Closing Prices:")
print(monthly_close)

# Create a column for the previous day's close
df["Prev_Close"] = df["Close"].shift(1)

# Calculate daily dollar change and percentage return
df["Daily_Change_$"] = df["Close"] - df["Prev_Close"]
df["Daily_Return_%"] = df["Close"].pct_change()  # Built-in shortcut for (Close - Prev_Close) / Prev_Close

print(df[["Close", "Prev_Close", "Daily_Change_$", "Daily_Return_%"]].dropna().head())
