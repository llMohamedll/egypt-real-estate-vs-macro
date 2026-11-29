#!/usr/bin/env python3
"""Fetch EGX real estate stock prices from Yahoo Finance."""

import yfinance as yf
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
RAW.mkdir(parents=True, exist_ok=True)

# Top 5 EGX-listed real estate developers (from Invest-Gate report)
TICKERS = {
    'TMGH.CA': 'Talaat Mostafa Group (TMG)',
    'EMFD.CA': 'Emaar Misr for Development (EMFD)',
    'ORHD.CA': 'Orascom Development Egypt (ORHD)',
    'OCDI.CA': 'SODIC (OCDI)',
    'PHDC.CA': 'Palm Hills Developments (PHDC)',
}

def main():
    all_data = []
    
    for ticker, name in TICKERS.items():
        print(f"Fetching {name} ({ticker})...")
        try:
            tk = yf.Ticker(ticker)
            hist = tk.history(period='max')
            if len(hist) > 0:
                hist = hist.reset_index()
                hist['ticker'] = ticker
                hist['company'] = name
                hist['Date'] = hist['Date'].dt.date
                all_data.append(hist)
                print(f"  -> {len(hist)} rows, {hist['Date'].min()} to {hist['Date'].max()}")
            else:
                print(f"  -> No data")
        except Exception as e:
            print(f"  -> Error: {e}")
    
    if all_data:
        df = pd.concat(all_data, ignore_index=True)
        # Save daily data
        daily_path = RAW / "egx_re_stocks_daily.csv"
        df.to_csv(daily_path, index=False)
        print(f"\nSaved daily data to {daily_path} ({len(df)} rows)")
        
        # Also create monthly close prices
        df['Date'] = pd.to_datetime(df['Date'])
        df_monthly = df.set_index('Date').groupby('ticker')['Close'].resample('ME').last().reset_index()
        df_monthly['Date'] = df_monthly['Date'].dt.to_period('M').dt.to_timestamp()
        monthly_path = RAW / "egx_re_stocks_monthly.csv"
        df_monthly.to_csv(monthly_path, index=False)
        print(f"Saved monthly data to {monthly_path} ({len(df_monthly)} rows)")
        
        # Also quarterly
        df_quarterly = df.set_index('Date').groupby('ticker')['Close'].resample('QE').last().reset_index()
        df_quarterly['Date'] = df_quarterly['Date'].dt.to_period('Q').dt.to_timestamp()
        quarterly_path = RAW / "egx_re_stocks_quarterly.csv"
        df_quarterly.to_csv(quarterly_path, index=False)
        print(f"Saved quarterly data to {quarterly_path} ({len(df_quarterly)} rows)")
    else:
        print("No data fetched!")

if __name__ == "__main__":
    main()