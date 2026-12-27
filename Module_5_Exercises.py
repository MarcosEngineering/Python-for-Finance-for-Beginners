# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 09:30:42 2026

@author: mcamp
"""

# PRACTICE EXERCISES

# 1 Crypto vs. Gold Risk Profile: Download 2 years of "BTC-USD", "GLD", and "SPY".
# Calculate the Annualized Return, Annualized Volatility, Maximum Drawdown, and Sharpe Ratio
# (assume a 4% risk-free rate) for all three. Which asset had the best risk-adjusted return?

# 2. Defensive vs. Aggressive Beta: Pull 2 years of "TSLA", "KO" (Coca-Cola), and "SPY". 
# Calculate the Beta of TSLA and KO against SPY. Which one is more sensitive to market swings?

# 3; Diversification Check: Build a correlation matrix for ["SPY", "QQQ", "GLD", "TLT", "BTC-USD"].
#  Which pair of assets has the lowest correlation (best diversification)?# 


# --------------------------- Exercise 1: Crypto vs. Gold Risk Profile ---------------------------

import yfinance as yf
import numpy as np
import pandas as pd

tickers = ["BTC-USD", "GLD", "SPY"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()
returns = prices.pct_change().dropna()

risk_free_rate = 0.04

# 1. Annualized Return & Volatility
annual_return = returns.mean() * 252
annual_vol = returns.std() * np.sqrt(252)

# 2. Maximum Drawdown
cum_growth = (1 + returns).cumprod()
drawdown = (cum_growth - cum_growth.cummax()) / cum_growth.cummax()
max_drawdown = drawdown.min()

# 3. Sharpe Ratio
sharpe = (annual_return - risk_free_rate) / annual_vol

summary = pd.DataFrame({
    "Annual Return": annual_return.map("{:.2%}".format),
    "Annual Volatility": annual_vol.map("{:.2%}".format),
    "Max Drawdown": max_drawdown.map("{:.2%}".format),
    "Sharpe Ratio": sharpe.round(2)
})

print()
print(summary)
print(f"\nBest Risk-Adjusted Return (Highest Sharpe): {sharpe.idxmax()}")


# --------------------------- Exercise 2: Defensive vs. Aggressive Beta ---------------------------

import yfinance as yf

tickers = ["TSLA", "KO", "SPY"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()
returns = prices.pct_change().dropna()

market_var = returns["SPY"].var()

for stock in ["TSLA", "KO"]:
    beta = returns[stock].cov(returns["SPY"]) / market_var
    print(f"{stock} Beta vs. SPY: {beta:.2f}")
    
# --------------------------- Exercise 3: Diversification Check ---------------------------

import yfinance as yf
import matplotlib.pyplot as plt

tickers = ["SPY", "QQQ", "GLD", "TLT", "BTC-USD"]
prices = yf.download(tickers, period="2y", auto_adjust=True)["Close"].dropna()
returns = prices.pct_change().dropna()

corr_matrix = returns.corr()
print()
print("=== Correlation Matrix ===")
print(corr_matrix.round(2))

# Find the pair with the lowest correlation (excluding self-correlations of 1.0)
corr_pairs = corr_matrix.unstack()
corr_pairs = corr_pairs[corr_pairs < 1.0]
lowest_pair = corr_pairs.idxmin()
lowest_val = corr_pairs.min()

print(f"\nLowest Correlation Pair (Best Diversification): {lowest_pair[0]} & {lowest_pair[1]} ({lowest_val:.2f})")
    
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