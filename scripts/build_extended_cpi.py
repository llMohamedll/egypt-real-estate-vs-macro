#!/usr/bin/env python3
"""Build extended CPI index for Egypt 2012-2026.

Combines:
1. CBE monthly CPI index (2020-2024) - exact from build_cpi_index.py
2. World Bank annual YoY inflation (2012-2019) - used to back-extend quarterly index
3. IMF/FRED data for 2025-2026 if available

Methodology:
- CBE monthly data (2020-2024) is the gold standard, built from exact 12-month recurrence
- For 2012-2019: use World Bank annual YoY to build annual index anchored at 2020 CBE value,
  then interpolate to quarterly using constant quarterly growth within each year
- For 2025-2026: use IMF World Economic Outlook projections if available, else mark as NaN

Output: quarterly CPI index (2012-Q1 = 100 base for consistency with figshare data)
"""

import pandas as pd
import numpy as np
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
INTERIM = ROOT / "data" / "interim"
INTERIM.mkdir(parents=True, exist_ok=True)

# World Bank annual CPI YoY % for Egypt (from API)
WB_CPI_YOY = {
    2012: 7.11172943343082,
    2013: 9.4697198106492,
    2014: 10.0702154687481,
    2015: 10.370490343517,
    2016: 13.8136062148289,
    2017: 29.5066083940038,
    2018: 14.4014657807421,
    2019: 9.15279959324803,
    2020: 5.04493288977538,
    2021: 5.21404940513042,
    2022: 13.8956609775177,
    2023: 33.8847763115546,
    2024: 28.2705899322082,
}

def build_annual_index():
    """Build annual CPI index anchored at 2020 = 100 (CBE base)."""
    years = sorted(WB_CPI_YOY.keys())
    idx = {}
    idx[2020] = 100.0
    
    # Forward from 2020
    for y in range(2021, max(years) + 1):
        idx[y] = idx[y - 1] * (1 + WB_CPI_YOY[y] / 100)
    
    # Backward from 2020
    for y in range(2019, min(years) - 1, -1):
        idx[y] = idx[y + 1] / (1 + WB_CPI_YOY[y + 1] / 100)
    
    return pd.Series(idx, name='cpi_index_annual')

def interpolate_to_quarterly(annual_idx):
    """Interpolate annual index to quarterly assuming constant quarterly growth."""
    quarters = []
    for year in sorted(annual_idx.index):
        y_idx = annual_idx[year]
        # Find next year's index for growth rate
        next_year = year + 1
        if next_year in annual_idx.index:
            next_idx = annual_idx[next_year]
            quarterly_growth = (next_idx / y_idx) ** 0.25
        else:
            # For last year, use previous year's growth
            prev_year = year - 1
            if prev_year in annual_idx.index:
                prev_idx = annual_idx[prev_year]
                quarterly_growth = (y_idx / prev_idx) ** 0.25
            else:
                quarterly_growth = 1.0
        
        for q in range(1, 5):
            q_idx = y_idx * (quarterly_growth ** (q - 1))
            quarters.append({
                'year': year,
                'quarter': q,
                'period': f'{year}-Q{q}',
                'cpi_index': q_idx
            })
    return pd.DataFrame(quarters)

def main():
    # Load CBE monthly data (2020-2024)
    cbe_monthly = pd.read_excel(INTERIM / "cbe_cpi_monthly.xlsx")
    cbe_quarterly = cbe_monthly.groupby(['year', 'quarter'])['cpi_index'].mean().reset_index()
    cbe_quarterly['period'] = cbe_quarterly['year'].astype(str) + '-Q' + cbe_quarterly['quarter'].astype(str)
    
    print("CBE quarterly (2020-2024):")
    print(cbe_quarterly[['period', 'cpi_index']].to_string(index=False))
    
    # Build annual index from World Bank
    annual_idx = build_annual_index()
    print("\nWorld Bank annual index (anchored 2020=100):")
    for y, v in annual_idx.items():
        print(f"  {y}: {v:.2f}")
    
    # Interpolate to quarterly
    wb_quarterly = interpolate_to_quarterly(annual_idx)
    
    # Merge: use CBE for 2020-2024, WB for 2012-2019
    merged = wb_quarterly.copy()
    for _, row in cbe_quarterly.iterrows():
        mask = (merged['year'] == row['year']) & (merged['quarter'] == row['quarter'])
        merged.loc[mask, 'cpi_index'] = row['cpi_index']
        merged.loc[mask, 'source'] = 'CBE_monthly'
    
    merged['source'] = merged['source'].fillna('WB_annual_interpolated')
    
    # Rebase to 2012-Q1 = 100 for consistency with figshare data
    base = merged.loc[(merged['year'] == 2012) & (merged['quarter'] == 1), 'cpi_index'].values[0]
    merged['cpi_index_rebased'] = merged['cpi_index'] / base * 100
    merged['cpi_yoy'] = merged.groupby('quarter')['cpi_index_rebased'].pct_change(4) * 100
    
    # Save
    out_path = INTERIM / "cpi_quarterly_extended.csv"
    merged.to_csv(out_path, index=False)
    print(f"\nSaved extended quarterly CPI to {out_path}")
    print(f"Rows: {len(merged)}, Period: {merged['period'].min()} to {merged['period'].max()}")
    print("\nSample:")
    print(merged[['period', 'cpi_index_rebased', 'cpi_yoy', 'source']].to_string(index=False))
    
    return merged

if __name__ == "__main__":
    main()