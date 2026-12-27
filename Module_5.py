# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 09:04:18 2026

@author: mcamp



#--------------- EXAMPLE 1 - Calculating Returns --------------------------------

import yfinance as yf
import numpy as np

tickers = ["AAPL", "NVDA", "SPY", "TLT"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()

print(prices.tail())

# Simple daily returns
simple_returns = prices.pct_change().dropna()

# Logarithmic daily returns
log_returns = np.log(prices / prices.shift(1)).dropna()

print("=== Simple Daily Returns (First 3 Rows) ===")
print(simple_returns.head(3))

print("=== Logarithmic Daily Returns (First 3 Rows) ===")
print(log_returns.head(3))

# Growth of $1 invested at the start of the period
cumulative_growth = (1 + simple_returns).cumprod()
total_return = cumulative_growth.iloc[-1] - 1

print("=== 2-Year Total Cumulative Returns ===")
for ticker, ret in total_return.items():
    print(f"{ticker}: {ret:.2%}")
    

#--------------- EXAMPLE 2 - Measuring Risk --------------------------------

import yfinance as yf
import numpy as np

tickers = ["AAPL", "NVDA", "SPY", "TLT"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()

print(prices.tail())

# Simple daily returns
simple_returns = prices.pct_change().dropna()

annual_volatility = simple_returns.std() * np.sqrt(252)

print("\n=== Annualized Volatility ===")
for ticker, vol in annual_volatility.items():
    print(f"{ticker}: {vol:.2%}")

# Cumulative growth starting at 1.0 on day 1
cumulative_growth = prices / prices.iloc[0]

# Track the running all-time high (peak) for each asset
rolling_peak = cumulative_growth.cummax()

# Calculate daily drawdown from the peak
drawdown = (cumulative_growth - rolling_peak) / rolling_peak

# Maximum Drawdown is the lowest (most negative) value
max_drawdown = drawdown.min()

print("\n=== Maximum Drawdown (2 Years) ===")
for ticker, mdd in max_drawdown.items():
    print(f"{ticker}: {mdd:.2%}")
      
#--------------- EXAMPLE 3 - Risk-Adjusted Performance --------------------------------

import yfinance as yf
import numpy as np
import pandas as pd

tickers = ["AAPL", "NVDA", "SPY", "TLT"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()

risk_free_rate = 0.04  # Assume 4% annual risk-free rate (e.g., US Treasury bills)

# Simple daily returns
simple_returns = prices.pct_change().dropna()

annual_volatility = simple_returns.std() * np.sqrt(252)

# Annualized mean return
annual_return = simple_returns.mean() * 252

# 1. Sharpe Ratio
sharpe_ratio = (annual_return - risk_free_rate) / annual_volatility

# 2. Sortino Ratio (downside deviation relative to a 0% daily target)
downside_returns = simple_returns.where(simple_returns < 0, 0)
downside_volatility = np.sqrt((downside_returns ** 2).mean()) * np.sqrt(252)
sortino_ratio = (annual_return - risk_free_rate) / downside_volatility

metrics_df = pd.DataFrame({
    "Annual Return": annual_return.map("{:.2%}".format),
    "Annual Volatility": annual_volatility.map("{:.2%}".format),
    "Sharpe Ratio": sharpe_ratio.round(2),
    "Sortino Ratio": sortino_ratio.round(2),
})
print()
print(metrics_df)

"""

#--------------- EXAMPLE 4 - Beta Against a Benchmark (S&P 500) --------------------------------

import yfinance as yf

tickers = ["AAPL", "NVDA", "SPY", "TLT"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()


# Simple daily returns
simple_returns = prices.pct_change().dropna()


market_var = simple_returns["SPY"].var()
print()
print("=== Beta vs. S&P 500 (SPY) ===")
for ticker in tickers:
    cov_with_market = simple_returns[ticker].cov(simple_returns["SPY"])
    beta = cov_with_market / market_var
    print(f"{ticker}: {beta:.2f}")
    
    
#--------------- EXAMPLE 5 - Asset Relationships: Correlation & Covariance --------------------------------

import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["AAPL", "NVDA", "SPY", "TLT"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()

# Simple daily returns
simple_returns = prices.pct_change().dropna()
    
# Annualized Covariance Matrix
cov_matrix = simple_returns.cov() * 252

# Correlation Matrix
corr_matrix = simple_returns.corr()

print()
print("=== Correlation Matrix ===")
print(corr_matrix.round(2))

fig, ax = plt.subplots(figsize=(6, 5))
cax = ax.matshow(corr_matrix, cmap="coolwarm", vmin=-1, vmax=1)
fig.colorbar(cax)

ax.set_xticks(range(len(tickers)))
ax.set_yticks(range(len(tickers)))
ax.set_xticklabels(corr_matrix.columns)
ax.set_yticklabels(corr_matrix.columns)

# Annotate each cell with the correlation value
for i in range(len(tickers)):
    for j in range(len(tickers)):
        ax.text(j, i, f"{corr_matrix.iloc[i, j]:.2f}", ha="center", va="center", color="black")

plt.title("Asset Correlation Matrix", pad=20, fontweight="bold")
plt.show()

    

    
