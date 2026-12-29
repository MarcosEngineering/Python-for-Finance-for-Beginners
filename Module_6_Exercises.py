# -*- coding: utf-8 -*-
"""
Created on Tue Dec 29 10:09:18 2026

@author: mcamp
"""

# 1. Equal-Weight vs. Optimal: Compare an equal-weighted portfolio (25% each in AAPL, MSFT, GLD, TLT)
#  against the Maximum Sharpe Ratio portfolio
#  How much higher is the optimal Sharpe Ratio?

# 2. Custom Watchlist Frontier: Run the 5,000-portfolio Monte Carlo simulation on a new set of assets:
# ["SPY", "QQQ", "NVDA", "GLD", "BTC-USD"].
#  Print the weights of the Minimum Volatility portfolio—which asset gets the largest allocation?

# 3. Price Path Risk Check: Run the 1-year Monte Carlo price simulation (500 paths) for "TSLA".
# Calculate the percentage of simulated paths that end higher than today's starting price.

# --------------------------- Exercise 1: Equal-Weight vs. Optimal Portfolio -------------------------

import yfinance as yf
import numpy as np

tickers = ["AAPL", "MSFT", "GLD", "TLT"]
prices = yf.download(tickers, period="3y", auto_adjust=True)["Close"].dropna()
returns = prices.pct_change().dropna()

mean_returns = returns.mean() * 252
cov_matrix = returns.cov() * 252
risk_free_rate = 0.04

# 1. Equal-Weighted Portfolio (25% each)
eq_weights = np.array([0.25, 0.25, 0.25, 0.25])
eq_ret = np.dot(eq_weights, mean_returns)
eq_vol = np.sqrt(eq_weights.T @ cov_matrix @ eq_weights)
eq_sharpe = (eq_ret - risk_free_rate) / eq_vol

# 2. Monte Carlo Simulation (5,000 portfolios) to find Max Sharpe
np.random.seed(42)
num_portfolios = 5000
best_sharpe = -np.inf
best_metrics = None

for _ in range(num_portfolios):
    w = np.random.random(len(tickers))
    w /= np.sum(w)
    p_ret = np.dot(w, mean_returns)
    p_vol = np.sqrt(w.T @ cov_matrix @ w)
    p_sharpe = (p_ret - risk_free_rate) / p_vol
    if p_sharpe > best_sharpe:
        best_sharpe = p_sharpe
        best_metrics = (p_ret, p_vol, p_sharpe)

print(f"Equal-Weight Portfolio -> Return: {eq_ret:.2%} | Volatily: {eq_vol:.2%} | Sharpe: {eq_sharpe:.2f}")
print(f"Max Sharpe Portfolio   -> Return: {best_metrics[0]:.2%} | Volatily: {best_metrics[1]:.2%} | Sharpe: {best_metrics[2]:.2f}")
print(f"Sharpe Improvement:    +{best_metrics[2] - eq_sharpe:.2f}")

# --------------------------- Exercise 2: Custom Watchlist Frontier (Minimum Volatility) ---------------

import yfinance as yf
import numpy as np

tickers = ["SPY", "QQQ", "NVDA", "GLD", "BTC-USD"]
prices = yf.download(tickers, period="3y", auto_adjust=True)["Close"].dropna()
returns = prices.pct_change().dropna()

mean_returns = returns.mean() * 252
cov_matrix = returns.cov() * 252

np.random.seed(42)
num_portfolios = 5000
min_vol = np.inf
min_vol_weights = None

for _ in range(num_portfolios):
    w = np.random.random(len(tickers))
    w /= np.sum(w)
    p_vol = np.sqrt(w.T @ cov_matrix @ w)
    if p_vol < min_vol:
        min_vol = p_vol
        min_vol_weights = w

print(f"=== Minimum Volatility Portfolio (Vol: {min_vol:.2%}) ===")
for t, w in zip(tickers, min_vol_weights):
    print(f"  {t}: {w:.1%}")

largest_asset = tickers[np.argmax(min_vol_weights)]
print(f"\nLargest Allocation in Safest Portfolio: {largest_asset}")


# --------------------------- Exercise 3: Price Path Risk Check (TSLA) ------------------------------

import yfinance as yf
import numpy as np

tsla = yf.Ticker("TSLA").history(period="3y")["Close"].dropna()
daily_returns = tsla.pct_change().dropna()

last_price = tsla.iloc[-1]
daily_mean = daily_returns.mean()
daily_std = daily_returns.std()

np.random.seed(42)
num_simulations = 500
days = 252

sim_paths = np.zeros((days, num_simulations))
sim_paths[0] = last_price

for t in range(1, days):
    shocks = np.random.normal(daily_mean, daily_std, num_simulations)
    sim_paths[t] = sim_paths[t - 1] * (1 + shocks)

# Calculate percentage of paths ending higher than today's price
ending_prices = sim_paths[-1]
pct_higher = np.mean(ending_prices > last_price) * 100

print(f"TSLA Starting Price:           ${last_price:.2f}")
print(f"Median 1-Year Projected Price: ${np.median(ending_prices):.2f}")
print(f"Paths Ending Higher:           {pct_higher:.1f}% ({np.sum(ending_prices > last_price)} out of {num_simulations})")