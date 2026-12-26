# -*- coding: utf-8 -*-
"""
Created on Fri Dec 25 18:43:22 2026

@author: mcamp



# ---------------- Example 1 ------------------------------

import yfinance as yf

tickers = ["AAPL", "SPY", "BTC-USD"]

# Download 1 year of daily closing prices for all three assets
data = yf.download(tickers, period="1y", auto_adjust=True)["Close"]

print(data.tail())

# Option 1: Drop weekends/holidays to align everything to stock market trading days
aligned_data = data.dropna()

print(aligned_data.tail())

# Option 2: Forward-fill stock prices across weekends
filled_data = data.ffill()

print(filled_data.tail())


# ---------------- Example 2 ------------------------------

import yfinance as yf

msft = yf.Ticker("MSFT")

# 1. Key Valuation Metrics
info = msft.info or {}
print(f"Market Cap: ${info.get('marketCap') or 0:,}")
print(f"Trailing P/E Ratio: {info.get('trailingPE', 'N/A')}")

# 2. Annual Income Statement (Revenue, Net Income, etc.)
income_stmt = msft.income_stmt
print("\n=== Income Statement (Top Rows) ===")
rev_label = next(
    (lbl for lbl in ["Total Revenue", "Operating Revenue"] if lbl in income_stmt.index),
    None,
)
rows = [lbl for lbl in [rev_label, "Net Income"] if lbl in income_stmt.index]
print(income_stmt.loc[rows])

# 3. Annual Balance Sheet (Assets, Debt, Cash)
balance_sheet = msft.balance_sheet
print("\n=== Balance Sheet (Key Items) ===")
bs_rows = [lbl for lbl in ["Total Assets", "Total Debt"] if lbl in balance_sheet.index]
print(balance_sheet.loc[bs_rows])


# ---------------- Example 3 ------------------------------


import pandas as pd

# Pull US Interest Rates (Federal Funds Rate) from FRED
fed_url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=FEDFUNDS"
fed_rates = pd.read_csv(fed_url, parse_dates=["observation_date"], index_col="observation_date")

# Pull US Inflation (CPI) from FRED and calculate Year-over-Year % change
cpi_url = "https://fred.stlouisfed.org/graph/fredgraph.csv?id=CPIAUCSL"
cpi = pd.read_csv(cpi_url, parse_dates=["observation_date"], index_col="observation_date")
cpi["YoY_Inflation_%"] = cpi["CPIAUCSL"].pct_change(12) * 100

print("=== Latest US Interest Rates ===")
print(fed_rates.tail(3))

print("\n=== Latest US YoY Inflation (%) ===")
print(cpi[["CPIAUCSL", "YoY_Inflation_%"]].tail(3))


"""

# ---------------- Example 4 ------------------------------

import os
import yfinance as yf
import pandas as pd

def update_stock_csv(ticker, folder="market_data"):
    # Creates or incrementally updates a local CSV file for a given ticker.
    os.makedirs(folder, exist_ok=True)
    filepath = os.path.join(folder, f"{ticker}.csv")

    if os.path.exists(filepath):
        # Load existing local dataset
        existing_df = pd.read_csv(filepath, parse_dates=["Date"], index_col="Date")
        last_date = existing_df.index.max()
        
        # Fetch only data starting from the day after our last saved date
        start_date = (last_date + pd.Timedelta(days=1)).strftime("%Y-%m-%d")
        print(f"Updating {ticker} from {start_date}...")
        new_df = yf.Ticker(ticker).history(start=start_date)

        if not new_df.empty:
            # Remove timezone info to match CSV cleanly, then combine
            new_df.index = new_df.index.tz_localize(None)
            updated_df = pd.concat([existing_df, new_df])
            updated_df = updated_df[~updated_df.index.duplicated(keep="last")]
            updated_df.to_csv(filepath)
            print(f"Added {len(new_df)} new rows to {filepath}.")
        else:
            print(f"{ticker} is already up to date.")
    else:
        # First-time download: pull 2 years of history
        print(f"Downloading initial dataset for {ticker}...")
        df = yf.Ticker(ticker).history(period="10y")
        df.index = df.index.tz_localize(None)
        df.to_csv(filepath)
        print(f"Saved {len(df)} rows to {filepath}.")

# Run the pipeline for a watchlist
watchlist = ["AAPL", "SPY", "BTC-USD"]
for symbol in watchlist:
    update_stock_csv(symbol)
