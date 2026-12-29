# -*- coding: utf-8 -*-
"""
Created on Sun Dec 27 11:48:45 2026

@author: mcamp



#--------------- EXAMPLE 1 - Portfolio Construction (Weighted Return & Volatility) --------------------------------

import yfinance as yf
import numpy as np


tickers = ["AAPL", "MSFT", "GLD", "TLT"]
prices = yf.download(tickers, period="3y", auto_adjust=True)["Close"].dropna()

# Calculate daily simple returns
returns = prices.pct_change().dropna()

# Annualized mean returns and covariance matrix (252 trading days/year)
mean_returns = returns.mean() * 252
cov_matrix = returns.cov() * 252

print()
print("=== Annualized Mean Returns ===")
print(mean_returns.map("{:.2%}".format))

# Define portfolio weights (must sum to 1.0 / 100%)
weights = np.array([0.30, 0.30, 0.20, 0.20])  # 30% AAPL, 30% MSFT, 20% GLD, 20% TLT

# 1. Expected Annual Portfolio Return
port_return = np.dot(weights, mean_returns)

# 2. Annual Portfolio Volatility using matrix multiplication (@)
port_volatility = np.sqrt(weights.T @ cov_matrix @ weights)

# 3. Portfolio Sharpe Ratio (assuming 4% risk-free rate)
risk_free_rate = 0.04
port_sharpe = (port_return - risk_free_rate) / port_volatility

print(f"Portfolio Expected Return: {port_return:.2%}")
print(f"Portfolio Volatility:      {port_volatility:.2%}")
print(f"Portfolio Sharpe Ratio:    {port_sharpe:.2f}")


#--------------- Modern Portfolio Theory (MPT) & The Efficient Frontier ----------------

import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

tickers = ["AAPL", "MSFT", "GLD", "TLT"]
prices = yf.download(tickers, period="3y", auto_adjust=True)["Close"].dropna()

# Calculate daily simple returns
returns = prices.pct_change().dropna()

# Annualized mean returns and covariance matrix (252 trading days/year)
mean_returns = returns.mean() * 252
cov_matrix = returns.cov() * 252

risk_free_rate = 0.04

num_portfolios = 5000
num_assets = len(tickers)

# Arrays to store simulation results
results = np.zeros((3, num_portfolios))  # Rows: Return, Volatility, Sharpe
weights_record = []

np.random.seed(42)  # For reproducible results

for i in range(num_portfolios):
    # Generate random weights that sum to 1
    w = np.random.random(num_assets)
    w /= np.sum(w)
    weights_record.append(w)

    # Calculate return, volatility, and Sharpe ratio
    p_ret = np.dot(w, mean_returns)
    p_vol = np.sqrt(w.T @ cov_matrix @ w)
    p_sharpe = (p_ret - risk_free_rate) / p_vol

    results[0, i] = p_ret
    results[1, i] = p_vol
    results[2, i] = p_sharpe

print(f"Simulated {num_portfolios} random portfolios successfully!")

# Locate optimal portfolios
max_sharpe_idx = np.argmax(results[2])
min_vol_idx = np.argmin(results[1])

max_sharpe_ret, max_sharpe_vol, max_sharpe_sr = results[:, max_sharpe_idx]
min_vol_ret, min_vol_vol, min_vol_sr = results[:, min_vol_idx]

# Use prices.columns (alphabetical) to match the covariance matrix order
asset_names = prices.columns

print("\n--- Max Sharpe Portfolio ---")
print(f"Return: {max_sharpe_ret:.2%} | Volatility: {max_sharpe_vol:.2%} | Sharpe: {max_sharpe_sr:.2f}")
for name, weight in zip(asset_names, weights_record[max_sharpe_idx]):
    print(f"  {name}: {weight:.2%}")

print("\n--- Min Volatility Portfolio ---")
print(f"Return: {min_vol_ret:.2%} | Volatility: {min_vol_vol:.2%} | Sharpe: {min_vol_sr:.2f}")
for name, weight in zip(asset_names, weights_record[min_vol_idx]):
    print(f"  {name}: {weight:.2%}")

# Plot the simulated portfolios
plt.figure(figsize=(10, 6))
scatter = plt.scatter(results[1], results[0], c=results[2], cmap="viridis", alpha=0.5, s=10)
plt.colorbar(scatter, label="Sharpe Ratio")

plt.scatter(max_sharpe_vol, max_sharpe_ret, c="red", marker="*", s=250, label="Max Sharpe")
plt.scatter(min_vol_vol, min_vol_ret, c="blue", marker="*", s=250, label="Min Volatility")

plt.title("Monte Carlo Portfolio Optimization (3Y Daily Returns)")
plt.xlabel("Annualized Volatility")
plt.ylabel("Annualized Return")
plt.legend()
plt.grid(True, alpha=0.3)
plt.tight_layout()
plt.show()

"""

#--------------- EXAMPLE 3 - Simulating Future Price Paths (Geometric Brownian Motion) --------------------------------

import yfinance as yf
import numpy as np
import matplotlib.pyplot as plt

stock = "AAPL"

prices = yf.download(stock, period="max", auto_adjust=True)["Close"].dropna()
returns = prices.pct_change().dropna()

last_price = prices[stock].iloc[-1]
daily_mean = returns[stock].mean()
daily_std = returns[stock].std()

num_simulations = 200
days = 252

# Generate random daily returns from a normal distribution
sim_paths = np.zeros((days, num_simulations))
sim_paths[0] = last_price

for t in range(1, days):
    random_shocks = np.random.normal(daily_mean, daily_std, num_simulations)
    sim_paths[t] = sim_paths[t - 1] * (1 + random_shocks)

# Plot simulated price paths
plt.figure(figsize=(12, 6))
plt.plot(sim_paths, alpha=0.2, linewidth=1)
plt.axhline(last_price, color="black", linestyle="--", linewidth=1.5, label=f"Start Price (${last_price:.2f})")
plt.title(f"Monte Carlo Simulation: {num_simulations} Possible 1-Year Price Paths for {stock}", fontsize=14, fontweight="bold")
plt.xlabel("Trading Days")
plt.ylabel("Simulated Price ($)")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()

print(f"Median Projected Price (1 Year): ${np.median(sim_paths[-1]):.2f}")
print(f"5th Percentile (Worst 5%):       ${np.percentile(sim_paths[-1], 5):.2f}")
print(f"95th Percentile (Best 5%):       ${np.percentile(sim_paths[-1], 95):.2f}")
