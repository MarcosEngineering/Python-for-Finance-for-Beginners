# -*- coding: utf-8 -*-
"""
Created on Sat Dec 26 17:14:12 2026

@author: mcamp
"""

# PRACTICE EXERCISES

# Try these in Google Colab or your local notebook:

# 1. Normalized Tech Showdown: Download 1 year of closing prices for "NVDA", "AMZN", "GOOGL", and "SPY".
#   Normalize them to Base 100 and plot them on a single Matplotlib chart.
# Which stock outperformed the S&P 500 (SPY) the most?

# 2. Golden Cross Spotter: Pull 2 years of "SPY" data, calculate the 50-day SMA and 200-day SMA,
# and plot both lines alongside the closing price.
# Visually identify if a "Golden Cross" (50-day crossing above 200-day) occurred.

# 3.Interactive Crypto Chart: Build a Plotly candlestick chart for "BTC-USD" over the last 6 months
#  (period="6mo") with Bollinger Bands overlaid as dashed lines.


# --------------------------- Exercise 1: Normalized Tech Showdown ---------------------------

import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["NVDA", "AMZN", "GOOGL", "SPY"]

# 1. Download 1 year of adjusted closing prices
prices = yf.download(tickers, period="1y", auto_adjust=True)["Close"].dropna()

# 2. Normalize all assets to Base 100
normalized = (prices / prices.iloc[0]) * 100

# 3. Plot on a single Matplotlib chart
plt.figure(figsize=(12, 6))
for ticker in tickers:
    linewidth = 2.5 if ticker == "SPY" else 1.8
    linestyle = "--" if ticker == "SPY" else "-"
    plt.plot(normalized.index, normalized[ticker], label=ticker, linewidth=linewidth, linestyle=linestyle)

plt.axhline(100, color="gray", linestyle=":", linewidth=1)
plt.title("1-Year Normalized Tech Showdown vs. S&P 500 (Base = 100)", fontsize=14, fontweight="bold")
plt.ylabel("Normalized Value (Start = 100)")
plt.xlabel("Date")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

# 4. Programmatically check which stock outperformed SPY the most
final_values = normalized.iloc[-1]
spy_final = final_values["SPY"]
outperformance = (final_values.drop("SPY") - spy_final).sort_values(ascending=False)

print("=== Performance vs. SPY (Base 100 Points) ===")
for stock, diff in outperformance.items():
    print(f"{stock}: {diff:+.2f} points vs. SPY (Final: {final_values[stock]:.2f})")

print(f"\nTop Outperformer: {outperformance.index[0]}")


#---------------------------  Exercise 2: Golden Cross Spotter ---------------------------

import yfinance as yf
import matplotlib.pyplot as plt

# 1. Pull 2 years of SPY data
spy = yf.Ticker("SPY").history(period="5y")

# 2. Calculate 50-day and 200-day Simple Moving Averages
spy["SMA_50"] = spy["Close"].rolling(window=50).mean()
spy["SMA_200"] = spy["Close"].rolling(window=200).mean()

# 3. Detect Golden Crosses (50-day crosses ABOVE 200-day)
golden_crosses = spy[
    (spy["SMA_50"] > spy["SMA_200"]) & (spy["SMA_50"].shift(1) <= spy["SMA_200"].shift(1))
]

# 4. Plot Close, SMA_50, SMA_200, and mark any Golden Crosses
plt.figure(figsize=(12, 6))
plt.plot(spy.index, spy["Close"], label="SPY Close", color="black", alpha=0.6, linewidth=1.2)
plt.plot(spy.index, spy["SMA_50"], label="50-Day SMA", color="blue", linewidth=1.8)
plt.plot(spy.index, spy["SMA_200"], label="200-Day SMA", color="red", linewidth=1.8)

if not golden_crosses.empty:
    plt.scatter(
        golden_crosses.index, golden_crosses["SMA_50"],
        color="gold", edgecolor="black", s=120, zorder=5, label="Golden Cross"
    )
    print("Golden Cross detected on:", [d.strftime("%Y-%m-%d") for d in golden_crosses.index])
else:
    print("No Golden Cross occurred in the last 2 years.")

plt.title("SPY 5-Year Price with 50-Day & 200-Day SMA (Golden Cross Spotter)", fontsize=14, fontweight="bold")
plt.ylabel("Price ($)")
plt.xlabel("Date")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

#--------------------------- Exercise 3: Interactive Crypto Chart (Plotly + Bollinger Bands) ----------

import yfinance as yf
import plotly.graph_objects as go

# 1. Pull 6 months of Bitcoin (BTC-USD) data
btc = yf.Ticker("BTC-USD").history(period="6mo")

# 2. Calculate 20-day Bollinger Bands
btc["SMA_20"] = btc["Close"].rolling(window=20).mean()
rolling_std = btc["Close"].rolling(window=20).std()
btc["BB_Upper"] = btc["SMA_20"] + (2 * rolling_std)
btc["BB_Lower"] = btc["SMA_20"] - (2 * rolling_std)

# 3. Build the interactive Plotly candlestick chart
fig = go.Figure()

# Candlestick trace
fig.add_trace(
    go.Candlestick(
        x=btc.index,
        open=btc["Open"],
        high=btc["High"],
        low=btc["Low"],
        close=btc["Close"],
        name="BTC-USD"
    )
)

# Upper Bollinger Band (dashed)
fig.add_trace(
    go.Scatter(
        x=btc.index, y=btc["BB_Upper"],
        mode="lines", name="Upper Band",
        line=dict(color="cyan", width=1.2, dash="dash")
    )
)

# 20-Day SMA (middle band)
fig.add_trace(
    go.Scatter(
        x=btc.index, y=btc["SMA_20"],
        mode="lines", name="20-Day SMA",
        line=dict(color="orange", width=1.2)
    )
)

# Lower Bollinger Band (dashed)
fig.add_trace(
    go.Scatter(
        x=btc.index, y=btc["BB_Lower"],
        mode="lines", name="Lower Band",
        line=dict(color="cyan", width=1.2, dash="dash")
    )
)

fig.update_layout(
    title="BTC-USD 6-Month Candlestick Chart with Bollinger Bands",
    yaxis_title="Price (USD)",
    xaxis_title="Date",
    template="plotly_dark",
    xaxis_rangeslider_visible=False,
    height=600
)

fig.show()