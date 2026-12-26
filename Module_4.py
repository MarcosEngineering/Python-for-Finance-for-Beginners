# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 19:11:09 2026

@author: mcamp

"""

# ---------------- Example 1 ------------------------------

import yfinance as yf
import matplotlib.pyplot as plt


df = yf.Ticker("AAPL").history(period="1y")

fig, (ax1, ax2) = plt.subplots(
    2, 1, figsize=(12, 7), sharex=True, gridspec_kw={"height_ratios": [3, 1]}
)

# Top panel: Closing Price
ax1.plot(df.index, df["Close"], color="#1f77b4", linewidth=2, label="Close Price")
ax1.set_title("AAPL Price History & Trading Volume (1 Year)", fontsize=14, fontweight="bold")
ax1.set_ylabel("Price ($)")
ax1.grid(True, alpha=0.3)
ax1.legend()

# Bottom panel: Volume Bars
ax2.bar(df.index, df["Volume"], color="#7f8c8d", alpha=0.6, label="Volume")
ax2.set_ylabel("Volume")
ax2.set_xlabel("Date")
ax2.grid(True, alpha=0.3)

plt.tight_layout()
plt.show()



# ------------------------------------ Example 2 -----------------------------------
# ------------------Comparing Multiple Assets on a Normalized Scale-----------------

import yfinance as yf
import matplotlib.pyplot as plt



tickers = ["AAPL", "MSFT", "SPY"]
multi_df = yf.download(tickers, period="1y", auto_adjust=True)["Close"].dropna()

# Normalize every column so all assets start at 100 on Day 1
normalized = (multi_df / multi_df.iloc[0]) * 100

plt.figure(figsize=(12, 6))
for ticker in tickers:
    plt.plot(normalized.index, normalized[ticker], linewidth=2, label=ticker)

plt.axhline(100, color="black", linestyle="--", linewidth=1, alpha=0.5)
plt.title("1-Year Normalized Performance Comparison (Base = 100)", fontsize=14, fontweight="bold")
plt.ylabel("Normalized Value (Start = 100)")
plt.xlabel("Date")
plt.legend()
plt.grid(True, alpha=0.3)
plt.show()



# ------------------------------------ Example 3 -----------------------------------
#------------------Technical Indicators (SMA, EMA & Bollinger Bands)----------------

import yfinance as yf
import matplotlib.pyplot as plt

df = yf.Ticker("AAPL").history(period="1y")

# Calculate Indicators
df["SMA_20"] = df["Close"].rolling(window=20).mean()
df["SMA_50"] = df["Close"].rolling(window=50).mean()
df["EMA_20"] = df["Close"].ewm(span=20, adjust=False).mean()

# Bollinger Bands (20-day window, 2 standard deviations)
rolling_std = df["Close"].rolling(window=20).std()
df["BB_Upper"] = df["SMA_20"] + (2 * rolling_std)
df["BB_Lower"] = df["SMA_20"] - (2 * rolling_std)

# Plot Price, Moving Averages, and Bollinger Bands
plt.figure(figsize=(12, 6))
plt.plot(df.index, df["Close"], label="Close Price", color="black", linewidth=1.5)
plt.plot(df.index, df["SMA_20"], label="20-Day SMA", color="blue", linestyle="--")
plt.plot(df.index, df["EMA_20"], label="20-Day EMA", color="orange", linewidth=1.5)
plt.plot(df.index, df["SMA_50"], label="50-Day SMA", color="purple", linewidth=1.5)

# Shade the area between the Upper and Lower Bollinger Bands
plt.fill_between(
    df.index, df["BB_Upper"], df["BB_Lower"], color="skyblue", alpha=0.2, label="Bollinger Bands"
)

plt.title("AAPL Technical Indicators: SMA, EMA & Bollinger Bands", fontsize=14, fontweight="bold")
plt.ylabel("Price ($)")
plt.xlabel("Date")
plt.legend(loc="upper left")
plt.grid(True, alpha=0.3)
plt.show()



# ------------------------------------ Example 4 -----------------------------------
#-----------------------------Interactive Charts with Plotly------------------------

import yfinance as yf
import plotly.graph_objects as go
import plotly.io as pio
from plotly.subplots import make_subplots

# Ouvre le graphique interactif dans votre navigateur depuis Spyder
pio.renderers.default = "browser"

df = yf.Ticker("AAPL").history(period="1y")

# Calcul de la moyenne mobile exponentielle sur 20 jours (EMA 20)
df["EMA_20"] = df["Close"].ewm(span=20, adjust=False).mean()

# Création du tableau de bord sur 2 lignes (Chandeliers en haut, Volume en bas)
fig = make_subplots(
    rows=2, cols=1, shared_xaxes=True, vertical_spacing=0.05,
    row_heights=[0.75, 0.25], subplot_titles=("AAPL Candlestick Chart", "Trading Volume")
)

# 1. Chandeliers (Candlestick)
fig.add_trace(
    go.Candlestick(
        x=df.index,
        open=df["Open"],
        high=df["High"],
        low=df["Low"],
        close=df["Close"],
        name="OHLC"
    ),
    row=1, col=1
)

# 2. Courbe EMA 20 jours
fig.add_trace(
    go.Scatter(
        x=df.index, y=df["EMA_20"],
        mode="lines", name="20-Day EMA",
        line=dict(color="orange", width=1.5)
    ),
    row=1, col=1
)

# 3. Barres de volume colorées (Vert si hausse, Rouge si baisse)
vol_colors = ["green" if c >= o else "red" for c, o in zip(df["Close"], df["Open"])]
fig.add_trace(
    go.Bar(x=df.index, y=df["Volume"], marker_color=vol_colors, name="Volume", opacity=0.6),
    row=2, col=1
)

# Mise en page et boutons de zoom rapide (1M, 3M, 6M, YTD, All)
fig.update_layout(
    template="plotly_dark",
    height=650,
    xaxis_rangeslider_visible=False,
    xaxis=dict(
        rangeselector=dict(
            buttons=[
                dict(count=1, label="1M", step="month", stepmode="backward"),
                dict(count=3, label="3M", step="month", stepmode="backward"),
                dict(count=6, label="6M", step="month", stepmode="backward"),
                dict(count=1, label="YTD", step="year", stepmode="todate"),
                dict(step="all", label="All")
            ]
        )
    )
)

fig.show()
    
    

