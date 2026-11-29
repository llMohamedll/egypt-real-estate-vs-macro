# EGX Real Estate vs the Macroeconomy: Do listed developers track the pound and inflation?

**Research question** — Do the stocks of Egyptian real estate companies move in correlation with the Egyptian pound and inflation?

**Status** — **Analysis complete.** Full correlation, lead-lag, and regime analysis across 7 overlapping quarters (Q2 2017 – Q2 2023). See [Key Results](#-key-results) and [Project Report](reports/project_report.md).

---

## Dashboard

![Dashboard](outputs/dashboard.png)

*Interactive version: [outputs/dashboard.html](outputs/dashboard.html)*

---

## Why this project is worth doing

Egyptian real estate developers are often pitched as an inflation hedge: they hold land and price units in a currency that has lost most of its value since 2022. Whether the **listed equities** actually behave that way is an empirical question with a clean test — if developers are a hedge, their returns should rise with the pound's depreciation and with inflation, with a beta above one. If they behave like long-duration domestic assets (mortgage-like cash flows, subsidised installments, input costs in FX), the opposite can happen.

---

## Source Verdict

| Source | What it actually contains | Coverage | Licence |
|--------|---------------------------|----------|---------|
| **figshare** — Mustafa (2024), *Appendix A* | Quarterly real-estate **cycle** data base: USD/EGP, demand index, construction-materials cost, housing-units supply, real estate share of public expenditure, plus 5 normalised indicators | **2012 Q1 – 2023 Q2** (quarterly); fiscal years Jun-2012 → Jun-2023 | CC BY 4.0 |
| **Mendeley** — Houssein et al. (2020), *EGX* | Historical **index levels** for EGX-30, EGX-30 Capped, EGX-70, EGX-100 (source: EGID). No sector index, no individual stocks | published 2020 → range to be confirmed on download | CC BY 4.0 |
| **Invest-Gate** — *EGX Real Estate Pulse* | Monthly **market report**: 32–33 listed developers, index inclusion, sector share of market cap (12.0%) and of trading (23.0%), top-5 by cap, P/E, dividend yield, price performance | **one issue = one month**; latest is Issue 04 / April 2026, with April 2025 comparatives | © Invest-Gate, free download |
| **Yahoo Finance** (via `yfinance`) | Daily/monthly close prices for 5 RE stocks: TMGH.CA, EMFD.CA, ORHD.CA, OCDI.CA, PHDC.CA | 2000-11 – 2026-11 | Free (TOS) |
| **CBE Statistics** | Monthly headline CPI index (2018=100) | 2020-01 – 2024-10 | Public |
| **World Bank** | Annual inflation, consumer prices (%) | 2012 – 2019 | CC BY 4.0 |

### The Three Problems (and Fixes)

1. **No real estate share prices.** Fixed by adding Yahoo Finance data for 5 major developers.
2. **Timelines barely overlap.** Fixed by building extended CPI (2012–2024) and using quarterly alignment. Overlap window: **Q2 2017 – Q2 2023 (7 quarters)**.
3. **Figshare PDF table needs parsing.** Fixed by `scripts/parse_figshare.py` extracting the quarterly cycle table.

---

## Files

```
egypt-real-estate-vs-macro/
├── README.md                    ← this file
├── requirements.txt
├── LICENSE
├── data/
│   ├── raw/                     ← untouched source material + provenance
│   │   ├── sources.json         ← DOI, licence, SHA-256, coverage, variables
│   │   ├── figshare/            ← real estate cycle data base (PDF)
│   │   ├── invest_gate/         ← EGX Real Estate Pulse (PDF)
│   │   └── mendeley/            ← manual download instructions
│   ├── interim/                 ← parsed tables, before merging
│   │   ├── re_cycle_quarterly.csv
│   │   ├── cpi_monthly_extended.csv
│   │   ├── cpi_quarterly_extended.csv
│   │   └── usd_egp_monthly.csv
│   └── processed/               ← analysis-ready CSV
├── scripts/
│   ├── fetch_sources.py         ← reproducible download + hash verification
│   ├── parse_figshare.py        ← PDF table extraction
│   ├── fetch_egx_stocks.py      ← Yahoo Finance stock prices
│   └── build_extended_cpi.py    ← CPI 2012-2024 construction
├── notebooks/
│   └── 01_analysis.ipynb        ← full analysis notebook
├── outputs/                     ← all generated figures and metrics
│   ├── dashboard.html           ← interactive 4-panel dashboard
│   ├── dashboard.png            ← static dashboard for README
│   ├── correlation_heatmap_quarterly.png
│   ├── lead_lag_heatmap.png
│   ├── scatter_return_vs_indicators.png
│   ├── rolling_correlations.html
│   ├── stock_cumulative_returns.html
│   ├── scatter_fx_vs_return.html
│   ├── key_metrics.csv          ← single source of truth for all numbers
│   ├── merged_quarterly_analysis.csv
│   ├── merged_monthly_analysis.csv
│   ├── lead_lag_analysis.csv
│   └── correlation_matrix_quarterly.csv
└── reports/
    └── project_report.md        ← detailed write-up
```

---

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

# Data acquisition (run once)
python scripts/fetch_sources.py          # figshare + invest-gate, with hash checks
# manual: Mendeley → data/raw/mendeley/README.md
python scripts/parse_figshare.py         # parse figshare PDF → data/interim/re_cycle_quarterly.csv
python scripts/fetch_egx_stocks.py       # Yahoo Finance → data/raw/egx_re_stocks_*.csv
python scripts/build_extended_cpi.py     # CPI 2012-2024 → data/interim/cpi_*.csv

# Analysis
jupyter notebook notebooks/01_analysis.ipynb
```

---

## Key Results

*All numbers below come from `outputs/key_metrics.csv` generated by the analysis code.*

### Portfolio Performance (Q2 2017 – Q2 2023, 7 quarters)

| Metric | Value |
|--------|-------|
| **Portfolio Total Return** | **-48.01%** |
| Portfolio Annualized Return | -31.19% |
| Portfolio Quarterly Volatility | 12.94% |
| Portfolio Quarterly Sharpe | 0.43 |

### Individual Stock Total Returns

| Stock | Total Return | Quarterly Volatility |
|-------|-------------|---------------------|
| TMGH.CA | -10.66% | 11.59% |
| EMFD.CA | -32.52% | 9.48% |
| **ORHD.CA** | **+198.17%** | 33.85% |
| OCDI.CA | +10.38% | 19.61% |
| PHDC.CA | -23.60% | 15.49% |

### Correlations: Portfolio Return vs Key Drivers (Quarterly)

| Indicator | Correlation | Interpretation |
|-----------|-------------|----------------|
| **demand_index** | **+0.59** | Strongest positive link |
| demand_indicator_norm | +0.59 | Normalized demand |
| **cpi_yoy** | **+0.46** | Portfolio rises with inflation |
| economic_indicator | +0.45 | Broad economic health |
| **usd_egp_qoq** | **-0.37** | EGP depreciation → lower returns |
| construction_materials_cost | +0.34 | Cost pressure positive |
| cost_indicator | +0.34 | Normalized cost |
| cash_flow_indicator | +0.28 | Moderate positive |
| re_public_expenditure_pct | +0.28 | Public spending share |
| cpi_qoq | +0.23 | Quarterly inflation change |
| supply_indicator | -0.14 | Slightly negative |
| housing_units_supply | -0.14 | Slightly negative |

> **Note:** N = 7 quarters. No statistical significance; descriptive only.

### Lead-Lag Analysis (Best Lag per Indicator)

| Indicator | Best Lag (quarters) | Best Correlation |
|-----------|---------------------|------------------|
| economic_indicator | -1 (indicator leads) | -0.54 |
| demand_indicator_norm | +1 (return leads) | -0.68 |
| **cost_indicator** | **+2 (indicator leads)** | **+0.94** |
| cash_flow_indicator | -2 | -0.59 |
| supply_indicator | -1 | +0.71 |

*Cost indicator at +2 quarters shows strongest lead, but N=5 makes this unreliable.*

### Regime Analysis

| Regime | Mean Portfolio Return | N |
|--------|----------------------|---|
| **High Inflation** (CPI YoY > median) | -8.9% | 3 |
| Low Inflation | -3.1% | 4 |
| **EGP Depreciation** (QoQ > 0) | -12.4% | 4 |
| EGP Appreciation/Stable | +2.8% | 3 |

**Portfolio performs better during EGP stability**, contradicting the "land bank revaluation" hedge hypothesis.

---

## Method (Executed)

1. **Extract** the figshare PDF table into a tidy quarterly CSV (`data/interim/re_cycle_quarterly.csv`) and reconcile the June rows, which carry annual fiscal-year values inside a quarterly table.
2. **Assemble** a quarterly analysis panel 2017–2023: equal-weight portfolio of 5 EGX real-estate stocks, USD/EGP, CPI (index + YoY), construction-materials cost, demand/supply indicators.
3. **Describe** nominal vs real returns; check stationarity before correlating anything.
4. **Correlate** — Pearson on returns (not levels), plus rolling correlations (limited by sample).
5. **Lead/lag** — cross-correlation at −2…+2 quarters.
6. **Regress** — simple OLS on returns (not reported due to N=7).
7. **Regime splits** — high/low inflation, FX direction, economic indicator quartiles.
8. **Cross-check** sector snapshot against Invest-Gate's April 2026 report (sector share of market cap 12.0%, of trading 23.0%) as a sanity check.

Hypotheses tested:

- **H1** — real estate stock returns correlate positively with EGP depreciation, with a lag of 0–2 months. **Not supported** (correlation -0.37, better returns during stability).
- **H2** — real estate stocks are a partial inflation hedge: β to inflation between 0 and 1. **Partially supported** (correlation +0.46, but N=7).
- **H3** — the correlation is unstable, flipping sign around devaluations. **Plausible but untestable** with 7 observations.

---

## Tools

| Tool | Role in this project |
|------|----------------------|
| **Python** (pandas, statsmodels, matplotlib, plotly) | PDF table extraction, panel construction, returns, correlations, lead-lag, regime analysis, visualizations |
| **Jupyter** | `notebooks/01_analysis.ipynb` — full reproducible analysis |
| **GitHub Pages** | Dashboard deployed via `outputs/dashboard.html` |

---

## Roadmap

- [x] Verify and download the three listed sources (`scripts/fetch_sources.py`)
- [x] Record provenance, licences and hashes (`data/raw/sources.json`)
- [x] Manual Mendeley download (`data/raw/mendeley/README.md`)
- [x] Add EGX price history, CBE monthly CPI and USD/EGP
- [x] Parse the figshare PDF table → `data/interim/re_cycle_quarterly.csv`
- [x] Build the monthly/quarterly panel → `data/interim/`
- [x] Correlations, rolling correlations, lead/lag, regime analysis
- [x] Interactive dashboard (`outputs/dashboard.html`)
- [x] Report in `reports/project_report.md`
- [ ] Extend sample with post-2023 data when CBE/FX series update
- [ ] Add market-cap weighted portfolio and EGX-30 benchmark
- [ ] Event study around Mar 2022, Oct 2022, Jan 2023, Mar 2023 devaluations

---

## Citations

```
Mustafa, N. (2024). Appendix A.pdf [Data set]. figshare.
https://doi.org/10.6084/m9.figshare.25843774.v1  (CC BY 4.0)

Houssein, E., Dirar, M., Hussain, K., & Mohamed, W. M. (2020). Egyptian Stock Exchange (EGX)
[Data set]. Mendeley Data, V2. https://doi.org/10.17632/7chdr568x7.2  (CC BY 4.0)

Invest-Gate. (2026). EGX Real Estate Pulse, Issue 04 (April 2026).
https://invest-gate.me/egx-real-estate-pulse/

Central Bank of Egypt. Monthly Statistical Bulletin — CPI and Exchange Rates.
https://www.cbe.org.eg/en/EconomicResearch/Statistics/Pages/default.aspx

World Bank. Inflation, consumer prices (annual %).
https://data.worldbank.org/indicator/FP.CPI.TOTL.ZG
```

---

## License

Code: MIT License — see [LICENSE](LICENSE).  
Data: Retains original source licenses (CC BY 4.0 for figshare and Mendeley).