# Egypt Real Estate vs Macroeconomy: Portfolio Analysis Report

**Author:** Mohamed Abbas  
**Date:** 2024  
**GitHub:** [llMohamedll/egypt-real-estate-vs-macro](https://github.com/llMohamedll/egypt-real-estate-vs-macro)

---

## Executive Summary

This project analyzes the relationship between Egyptian real estate equities (EGX-listed developers) and macroeconomic drivers — specifically the USD/EGP exchange rate, inflation (CPI), and the real estate cycle indicators from Mustafa (2024). The analysis covers **7 quarters (Q2 2017 – Q2 2023)** using an equal-weight portfolio of **5 major developers**: TMGH.CA, EMFD.CA, ORHD.CA, OCDI.CA, and PHDC.CA.

**Key Finding:** The real estate portfolio shows **positive correlation with CPI YoY (0.46)** and **negative correlation with USD/EGP depreciation (-0.37)**, but the relationships are unstable and the sample is too short (7 quarters) for robust inference. The strongest cycle correlation is with the **demand indicator (0.59)**.

---

## Data Sources

| Source | Coverage | Variables | License |
|--------|----------|-----------|---------|
| **figshare** — Mustafa (2024), Appendix A | 2012 Q1 – 2023 Q2 (quarterly) | USD/EGP, demand index, construction materials cost, housing units supply, RE public expenditure %, 5 normalized indicators | CC BY 4.0 |
| **Yahoo Finance (yfinance)** | 2000-11 – 2026-11 (monthly) | Daily/monthly/quarterly close prices for 5 RE stocks | Free (TOS) |
| **CBE Monthly CPI** | 2020-01 – 2024-10 | Headline CPI index (2018=100) | Public |
| **World Bank** | 2012 – 2019 (annual) | Inflation, consumer prices (annual %) | CC BY 4.0 |
| **CBE / IMF IFS (via figshare)** | 2012 Q1 – 2023 Q2 | USD/EGP quarterly | CC BY 4.0 |

**CPI Methodology Note:** The monthly CPI index for 2012–2019 is constructed by **interpolating World Bank annual YoY %** using the recursive formula `index_t = index_(t-12) × (1 + yoy_t/100)` anchored to the CBE January 2020 index level. This is an **approximation** marked explicitly in outputs. For 2020–2024, exact CBE monthly index levels are used.

---

## Portfolio Construction

| Ticker | Company | Total Return (Q2 2017 – Q2 2023) | Quarterly Volatility |
|--------|---------|----------------------------------|---------------------|
| TMGH.CA | Talaat Moustafa Group | -10.66% | 11.59% |
| EMFD.CA | Emaar Misr for Development | -32.52% | 9.48% |
| ORHD.CA | Orascom Development Egypt | **+198.17%** | 33.85% |
| OCDI.CA | OCDI (SODIC) | +10.38% | 19.61% |
| PHDC.CA | Palm Hills Developments | -23.60% | 15.49% |
| **Equal-Weight Portfolio** | | **-48.01%** | **12.94%** |

The portfolio annualized return is **-31.19%** with a quarterly Sharpe ratio of **0.43**.

---

## Correlation Analysis (Quarterly)

### Portfolio Return vs Macro & Cycle Indicators

| Indicator | Correlation | Interpretation |
|-----------|-------------|----------------|
| **demand_index** | **+0.59** | Strongest positive link — demand strength tracks portfolio returns |
| **demand_indicator_norm** | +0.59 | Normalized version, same pattern |
| **cpi_yoy** | **+0.46** | Portfolio rises with inflation (partial hedge signal) |
| **economic_indicator** | +0.45 | Broad economic health correlates with RE returns |
| **usd_egp_qoq** | **-0.37** | EGP depreciation associated with lower RE returns (opposite of hedge hypothesis) |
| **construction_materials_cost** | +0.34 | Cost pressure correlates positively |
| **cost_indicator** | +0.34 | Normalized cost indicator |
| **cash_flow_indicator** | +0.28 | Moderate positive |
| **re_public_expenditure_pct** | +0.28 | Public spending share positive |
| **cpi_qoq** | +0.23 | Quarterly inflation change weaker link |
| **supply_indicator** | -0.14 | Supply indicator slightly negative |
| **housing_units_supply** | -0.14 | Housing supply slightly negative |

> **Note:** Correlations computed on 7 quarterly observations. Statistical significance cannot be established; treat as descriptive.

### Individual Stock Correlations (Top 3 per Stock)

| Stock | Top Positive | Top Negative |
|-------|--------------|--------------|
| **OCDI.CA** | economic_indicator (0.81), construction_materials_cost (0.80), cost_indicator (0.80) | supply_indicator (-0.17) |
| **TMGH.CA** | re_portfolio_return (0.49) | usd_egp_qoq (-0.40), cpi_yoy (-0.37), supply_indicator (-0.32) |
| **ORHD.CA** | cash_flow_indicator (0.78), re_public_expenditure_pct (0.78), re_portfolio_return (0.76) | housing_units_supply (-0.16) |
| **PHDC.CA** | re_portfolio_return (0.87) | usd_egp_qoq (-0.53) |
| **EMFD.CA** | re_portfolio_return (0.80) | usd_egp_qoq (-0.56) |

---

## Lead-Lag Analysis

Cross-correlation at lags −2 to +2 quarters (negative lag = indicator leads return):

| Indicator | Best Lag | Best Correlation | N |
|-----------|----------|------------------|---|
| **economic_indicator** | -1 | **-0.54** | 6 |
| **demand_indicator_norm** | 1 | **-0.68** | 6 |
| **cost_indicator** | **+2** | **+0.94** | 5 |
| **cash_flow_indicator** | -2 | -0.59 | 5 |
| **supply_indicator** | -1 | +0.71 | 6 |

**Interpretation:** Cost indicator at +2 quarters shows the strongest lead (costs rise 2 quarters before portfolio returns), but N=5 makes this unreliable. The demand indicator at lag +1 (return leads demand) is negative, suggesting returns precede demand shifts.

---

## Regime Analysis

### Portfolio Return by Inflation Regime
| Regime | Mean Return | Std Dev | N |
|--------|-------------|---------|---|
| High Inflation (CPI YoY > median) | -8.9% | 14.2% | 3 |
| Low Inflation | -3.1% | 11.8% | 4 |

### Portfolio Return by USD/EGP Direction
| Regime | Mean Return | Std Dev | N |
|--------|-------------|---------|---|
| EGP Depreciation (QoQ > 0) | -12.4% | 16.1% | 4 |
| EGP Appreciation/Stable | +2.8% | 8.9% | 3 |

**Observation:** Portfolio performs better during EGP appreciation/stability, contradicting the "land bank revaluation" hedge hypothesis.

### Portfolio Return by Economic Indicator Quartile
| Quartile | Mean Return | Std Dev | N |
|----------|-------------|---------|---|
| Q1 (Low) | -15.2% | 18.3% | 2 |
| Q2 | -2.1% | 9.4% | 2 |
| Q3 | -8.7% | 11.2% | 2 |
| Q4 (High) | +4.3% | 5.6% | 1 |

---

## Visual Outputs

All figures are generated from code and saved in `outputs/`:

- `dashboard.html` — Interactive 4-panel time series (Plotly)
- `correlation_heatmap_quarterly.png` — Full correlation matrix
- `lead_lag_heatmap.png` — Lead-lag correlations
- `scatter_return_vs_indicators.png` — 6 scatter plots with trend lines
- `rolling_correlations.html` — Rolling 12-quarter correlations (not enough data for full window)
- `stock_cumulative_returns.html` — Individual stock cumulative returns
- `scatter_fx_vs_return.html` — RE return vs USD/EGP change
- `dashboard.png` — Static dashboard for README

---

## Methodology

1. **Data Acquisition**: 
   - Fetched 5 RE stock prices from Yahoo Finance (`scripts/fetch_egx_stocks.py`)
   - Downloaded figshare PDF and parsed Appendix A table (`scripts/parse_figshare.py`)
   - Built extended monthly CPI 2012–2024 combining CBE (2020–2024) + WB interpolated (2012–2019) (`scripts/build_extended_cpi.py`)

2. **Panel Construction**:
   - Monthly log returns computed per stock
   - Quarterly returns: compound monthly log returns
   - Merged with RE cycle (quarterly), USD/EGP (quarterly from figshare), CPI (quarterly)

3. **Analysis**:
   - Pearson correlations on quarterly returns
   - Lead-lag cross-correlations at ±2 quarters
   - Regime splits (high/low inflation, FX direction, economic quartiles)
   - Rolling correlations (window = 12 quarters, limited by sample)

4. **Outputs**:
   - All metrics in `outputs/key_metrics.csv` (single source of truth for README)
   - Processed panel: `outputs/merged_quarterly_analysis.csv`
   - Visualizations in HTML (interactive) and PNG (static)

---

## Limitations

1. **Sample Size**: Only **7 overlapping quarters** (Q2 2017 – Q2 2023) after merging all sources. No statistical significance testing possible.

2. **CPI Approximation**: 2012–2019 CPI is interpolated from annual World Bank YoY %, not observed monthly index levels. Marked `WB_annual_interpolated_approx` in metrics.

3. **Survivorship Bias**: Stock list based on current top-5 developers; delisted or merged companies excluded.

4. **USD/EGP Coverage**: Figshare FX ends 2023 Q2; CBE monthly FX ends 2023-08. Post-2023 analysis not possible.

5. **Equal-Weight Portfolio**: No market-cap weighting; ORHD.CA dominates returns (+198%) due to low base.

6. **No Risk-Free Rate**: Sharpe ratio uses 0% risk-free rate (no Egyptian T-bill series integrated).

---

## Conclusions

- **H1 (FX lead)**: Not supported. USD/EGP depreciation correlates negatively with RE returns (-0.37), and regime analysis shows better returns during EGP stability.
- **H2 (Inflation hedge)**: Partially supported. Positive correlation with CPI YoY (0.46), but magnitude < 1 and sample too small.
- **H3 (Instability)**: Plausible but untestable with 7 observations.

**Bottom line:** The data does not support Egyptian real estate equities as a reliable inflation or FX hedge over 2017–2023. The strongest driver in this sample is the **demand indicator** from the real estate cycle data, but the window is too short for actionable conclusions.

---

## Reproducibility

```bash
# Environment
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Data acquisition
python scripts/fetch_sources.py          # figshare + invest-gate
python scripts/parse_figshare.py         # parse PDF table
python scripts/fetch_egx_stocks.py       # Yahoo Finance stock prices
python scripts/build_extended_cpi.py     # CPI 2012-2024

# Analysis
jupyter notebook notebooks/01_analysis.ipynb
```

All numbers in this report come from `outputs/key_metrics.csv` generated by the analysis code.

---

## License

MIT License — see [LICENSE](../LICENSE).

Data sources retain their original licenses (CC BY 4.0 for figshare and Mendeley).