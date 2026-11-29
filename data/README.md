# Data Documentation — Egypt Real Estate vs Macro

## Source Summary

| Dataset | Source | Frequency | Coverage | License | Raw File |
|---------|--------|-----------|----------|---------|----------|
| Real Estate Cycle Indicators | Invest-Gate / figshare (Mustafa 2024) | Quarterly | 2012 Q1 – 2023 Q2 (46 quarters) | CC BY 4.0 | `raw/figshare_re_cycle_2024.pdf` |
| EGX RE Stock Prices | Yahoo Finance (yfinance) | Daily/Monthly | 2000-11 to 2026-11 (varies by stock) | Free (Yahoo TOS) | `raw/egx_re_stocks_daily.csv`, `raw/egx_re_stocks_monthly.csv` |
| USD/EGP Exchange Rate | CBE / IMF IFS (via figshare) | Quarterly | 2012 Q1 – 2023 Q2 | CC BY 4.0 | (parsed from figshare PDF) |
| CPI Index (2020-2024) | CBE Monthly Statistical Bulletin | Monthly | 2020-01 to 2024-10 | Public | `raw/cbe_cpi_monthly_2020_2024.csv` |
| CPI Inflation (2012-2019) | World Bank API | Annual | 2012-2019 | CC BY 4.0 | `raw/world_bank_cpi_annual_2012_2019.csv` |

## Table Details

### 1. Real Estate Cycle (figshare) — `re_cycle_quarterly.csv`
**Derived from**: Appendix A of Mustafa (2024) "Egypt Real Estate Cycle" PDF on figshare.

| Column | Description | Units / Scale |
|--------|-------------|---------------|
| `quarter` | Quarter label | YYYY-QN |
| `usd_egp` | USD/EGP exchange rate | EGP per USD |
| `demand_index` | Real estate demand index | 0–100 (normalized) |
| `construction_materials_cost` | Construction materials cost index | 0–100 (normalized) |
| `housing_units_supply` | Housing units supply | 0–100 (normalized) |
| `re_public_expenditure_pct` | RE public expenditure share | % of GDP |
| `supply_indicator` | Supply cycle indicator | 0–100 |
| `economic_indicator` | Economic cycle indicator | 0–100 |
| `demand_indicator` | Demand cycle indicator | 0–100 |
| `cost_indicator` | Cost cycle indicator | 0–100 |
| `cash_flow_indicator` | Cash flow cycle indicator | 0–100 |
| `demand_indicator_norm` | Demand indicator (renamed for merge) | 0–100 |

**Notes**:
- Dec 2022 row has 10 values (includes `housing_units_supply`), other rows have 8.
- `housing_units_supply` extracted only for Dec rows; forward-filled for analysis.
- `demand_indicator_norm` = `demand_indicator` (alias created for merge key).
- Original PDF: `raw/figshare_re_cycle_2024.pdf`, downloaded 2024.

### 2. EGX Real Estate Stocks — `egx_re_stocks_monthly.csv`
**Source**: Yahoo Finance via `yfinance` (tickers: TMGH.CA, EMFD.CA, ORHD.CA, OCDI.CA, PHDC.CA).

| Column | Description |
|--------|-------------|
| `Date` | Month-end date |
| `{TICKER}_close` | Adjusted close price |
| `{TICKER}_return` | Monthly log return |

**Coverage by ticker**:
- TMGH.CA: 2000-11 to present
- EMFD.CA: 2015-07 (IPO) to present
- ORHD.CA: 2007-01 to present
- OCDI.CA: 2018-01 to present
- PHDC.CA: 2016-01 to present

**Overlap window**: 2015-07 onward (limited by EMFD.CA IPO).

### 3. USD/EGP Exchange Rate
**Primary source**: Quarterly series parsed from figshare PDF (same as RE cycle).
**Extended**: Monthly CBE/IFS series available but not used in final panel (quarterly alignment).

### 4. CPI Index — `cpi_extended_monthly.csv`
**Construction**:
- **2020-01 to 2024-10**: Exact CBE monthly CPI index (base 2018 = 100). File: `raw/cbe_cpi_monthly_2020_2024.csv`.
- **2012-01 to 2019-12**: Interpolated from World Bank annual inflation (consumer prices, annual %).
  - Formula: `index_t = index_(t-12) × (1 + yoy_t/100)` using the 12 anchor months from CBE 2020.
  - Recursive monthly fill within each year using annual YoY.
  - Marked as `WB_annual_interpolated_approx` in outputs.

**Validation**: CBE Jan 2020 index = 100 (base). World Bank 2019 annual inflation used to back-calculate 2019 monthly indices.

**Warning**: Pre-2020 CPI is an **approximation**. Do not use for precise deflation; use only for trend correlation.

## Lineage

```
figshare_re_cycle_2024.pdf
    → parse_figshare.py
    → re_cycle_quarterly.csv (interim)
    → merged_quarterly_analysis.csv (processed)

egx_re_stocks_daily.csv
    → fetch_egx_stocks.py (resample to monthly)
    → egx_re_stocks_monthly.csv (interim)
    → merged_quarterly_analysis.csv (processed)

cbe_cpi_monthly_2020_2024.csv + world_bank_cpi_annual_2012_2019.csv
    → build_extended_cpi.py
    → cpi_extended_monthly.csv (interim)
    → cpi_extended_quarterly.csv (interim)
    → merged_quarterly_analysis.csv (processed)
```

## Missing Values

| Series | Missing | Rule |
|--------|---------|------|
| RE cycle (quarterly) | None in 2012 Q1 – 2023 Q2 | N/A |
| Stock prices | Varies by ticker start date | Use overlapping window (2015-07 onward) |
| USD/EGP (figshare) | Ends 2023 Q2 | No extrapolation |
| CPI (CBE) | Ends 2024-10 | No extrapolation |
| CPI (WB interpolated) | 2012-2019 monthly | Recursive formula with 12 anchor months |

## Column Dictionary (Merged Panel)

Final analysis table: `outputs/merged_quarterly_analysis.csv`

| Column | Description |
|--------|-------------|
| `quarter` | Quarter start date |
| `portfolio_return` | Equal-weight portfolio quarterly log return |
| `TMGH.CA_return`, `EMFD.CA_return`, `ORHD.CA_return`, `OCDI.CA_return`, `PHDC.CA_return` | Individual stock quarterly returns |
| `usd_egp_qoq` | USD/EGP quarter-over-quarter change (%) |
| `cpi_yoy` | CPI year-over-year change (%) |
| `cpi_qoq` | CPI quarter-over-quarter change (%) |
| `supply_indicator`, `economic_indicator`, `demand_indicator_norm`, `cost_indicator`, `cash_flow_indicator` | RE cycle indicators (0–100) |
| `construction_materials_cost`, `housing_units_supply`, `re_public_expenditure_pct` | Raw cycle components |

## License & Attribution

- **figshare / Mustafa (2024)**: CC BY 4.0 — "Egypt Real Estate Market Cycles: A Macro-Financial Analysis"
- **Yahoo Finance**: Free for non-commercial use (Yahoo TOS)
- **CBE data**: Public domain
- **World Bank**: CC BY 4.0

This repository is non-commercial (portfolio). Raw data files are in `data/raw/` (excluded from git where large). Processed data is reproducible via scripts in `scripts/`.