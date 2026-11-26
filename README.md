# EGX Real Estate vs the Macroeconomy: Do listed developers track the pound and inflation?

**Research question** — Do the stocks of Egyptian real estate companies move in correlation with
the Egyptian pound and inflation?

**Status** — scaffolding + source acquisition complete. Analysis not started. Read
[Source verdict](#-source-verdict-read-this-first) before planning the analysis: two of the three
listed sources do not overlap in time, and none of them contains a usable long series of real
estate *share prices*.

---

## Why this project is worth doing

Egyptian real estate developers are often pitched as an inflation hedge: they hold land and price
units in a currency that has lost most of its value since 2022. Whether the **listed equities**
actually behave that way is an empirical question with a clean test — if developers are a hedge,
their returns should rise with the pound's depreciation and with inflation, with a beta above one.
If they behave like long-duration domestic assets (mortgage-like cash flows, subsidised
installments, input costs in FX), the opposite can happen.

---

## Source verdict (read this first)

| Source | What it actually contains | Coverage | Licence |
|--------|---------------------------|----------|---------|
| **figshare** — Mustafa (2024), *Appendix A* | Quarterly real-estate **cycle** data base: USD/EGP, demand index, construction-materials cost, housing-units supply, real estate share of public expenditure, plus 5 normalised indicators | **2012 Q1 – 2023 Q2** (quarterly); fiscal years Jun-2012 → Jun-2023 | CC BY 4.0 |
| **Mendeley** — Houssein et al. (2020), *EGX* | Historical **index levels** for EGX-30, EGX-30 Capped, EGX-70, EGX-100 (source: EGID). No sector index, no individual stocks | published 2020 → range to be confirmed on download | CC BY 4.0 |
| **Invest-Gate** — *EGX Real Estate Pulse* | Monthly **market report**: 32–33 listed developers, index inclusion, sector share of market cap (12.0%) and of trading (23.0%), top-5 by cap, P/E, dividend yield, price performance | **one issue = one month**; latest is Issue 04 / April 2026, with April 2025 comparatives | © Invest-Gate, free download |

### The three problems

1. **No real estate share prices.** The question is about *stocks*, but Mendeley holds only broad
   indices and Invest-Gate gives a one-month snapshot of sector performance. Figshare has no
   prices at all. As listed, the sources cannot answer the research question.
2. **The timelines barely overlap.** Figshare ends 2023 Q2; the Invest-Gate series starts around
   Issue 01 (early 2026); Mendeley ends around its 2020 publication. There is no common monthly
   window across all three.
3. **The real-estate cycle data is a PDF table**, not a CSV. Its header is a two-level merged
   table and the June rows mix quarterly and annual values, so it needs careful parsing (that is
   a genuine, presentable data-cleaning step — see the roadmap).

### What fixes it

Two cheap additions make the project work end to end:

| Need | Add | Where | Why |
|------|-----|-------|-----|
| Real-estate **share prices / sector index**, monthly 2012–2026 | EGX index history, and/or a basket of the top-5 developers (TMG, Emaar Misr, Orascom Development, SODIC, Palm Hills) | [egx.com.eg](https://www.egx.com.eg/en/HistoricalData.aspx) · Investing.com · Yahoo Finance | Gives the dependent variable |
| **Inflation**, monthly 2012–2026 | CAPMAS/CBE headline CPI (index levels, not just YoY) | [cbe.org.eg statistics](https://www.cbe.org.eg/en/EconomicResearch/Statistics/Pages/default.aspx) · [capmas.gov.eg](https://www.capmas.gov.eg/) | Needed to compute *real* returns and inflation surprises |
| **USD/EGP**, monthly 2012–2026 | CBE or IMF IFS | CBE statistics | Figshare only has quarterly FX to 2023 Q2 |

Everything else (construction costs, demand/supply indices) already comes from the figshare table.

---

## Files

```
egypt-real-estate-vs-macro/
├── README.md                    ← this file
├── requirements.txt
├── data/
│   ├── raw/                     ← untouched source material + provenance
│   │   ├── sources.json         ← DOI, licence, SHA-256, coverage, variables
│   │   ├── figshare/            ← real estate cycle data base (PDF)
│   │   ├── invest_gate/         ← EGX Real Estate Pulse (PDF)
│   │   └── mendeley/            ← manual download instructions
│   ├── interim/                 ← parsed tables, before merging
│   └── processed/               ← analysis-ready CSV
├── scripts/
│   └── fetch_sources.py         ← reproducible download + hash verification
├── notebooks/                   ← analysis
└── reports/                     ← write-up
```

---

## Reproduce

```bash
python -m venv .venv && source .venv/bin/activate
pip install -r requirements.txt

python scripts/fetch_sources.py          # figshare + invest-gate, with hash checks
# manual: Mendeley → data/raw/mendeley/README.md
python scripts/fetch_sources.py --check   # verify integrity
```

---

## Method (planned)

1. **Extract** the figshare PDF table into a tidy quarterly CSV (`data/interim/re_cycle_quarterly.csv`)
   and reconcile the June rows, which carry annual fiscal-year values inside a quarterly table.
2. **Assemble** a monthly analysis panel 2012–2026: EGX real-estate index/returns, EGX-30,
   USD/EGP, CPI (index + YoY), construction-materials cost, demand/supply indicators.
3. **Describe** nominal vs real returns; check stationarity before correlating anything.
4. **Correlate** — Pearson/Spearman on returns (not levels), plus **rolling 12-month correlations**
   so the relationship is allowed to change across the 2016 devaluation, COVID, and 2022–24.
5. **Lead/lag** — cross-correlation at −6…+6 months: do developers react to the pound, or does the
   pound react to them?
6. **Regress** real estate returns on FX depreciation, inflation and controls (EGX-30 return,
   construction cost); test the inflation-hedge hypothesis (β_inflation ≥ 1).
7. **Event study** around the devaluations (Mar 2022, Oct 2022, Jan 2023, Mar 2023) and around
   CPI-release surprises.
8. **Cross-check** the sector snapshot against Invest-Gate's April 2026 report (sector share of
   market cap 12.0%, of trading 23.0%) as a sanity check on the constructed sector index.

Hypotheses worth stating up front:

- **H1** — real estate stock returns correlate positively with EGP depreciation, with a lag of 0–2
  months (land banks reprice, then equities follow).
- **H2** — real estate stocks are a partial inflation hedge: β to inflation between 0 and 1, i.e.
  better than cash but not a full hedge.
- **H3** — the correlation is unstable, flipping sign around devaluations (domestic demand shock
  vs revaluation of land inventory).

---

## Tools

| Tool | Role in this project |
|------|----------------------|
| **Python** (pandas, statsmodels, matplotlib) | PDF table extraction, panel construction, returns, correlations, regressions, event study |
| **Excel** | `data/processed/` workbook for manual QA, pivot-table cross-checks, and the figures a reader can audit by hand |
| **Cognos** | dashboard on the processed CSV (rolling correlation, sector vs FX, CPI overlay) — Cognos needs the CSV uploaded to the instance; the export is produced by the notebook |

---

## Roadmap

- [x] Verify and download the three listed sources (`scripts/fetch_sources.py`)
- [x] Record provenance, licences and hashes (`data/raw/sources.json`)
- [ ] Manual Mendeley download (`data/raw/mendeley/README.md`)
- [ ] Add EGX price history, CBE monthly CPI and USD/EGP (see [What fixes it](#what-fixes-it))
- [ ] Parse the figshare PDF table → `data/interim/re_cycle_quarterly.csv`
- [ ] Build the monthly panel → `data/processed/panel_monthly.csv`
- [ ] Correlations, rolling correlations, lead/lag, regression, event study
- [ ] Excel QA workbook + Cognos dashboard
- [ ] Report in `reports/`

---

## Citations

```
Mustafa, N. (2024). Appendix A.pdf [Data set]. figshare.
https://doi.org/10.6084/m9.figshare.25843774.v1  (CC BY 4.0)

Houssein, E., Dirar, M., Hussain, K., & Mohamed, W. M. (2020). Egyptian Stock Exchange (EGX)
[Data set]. Mendeley Data, V2. https://doi.org/10.17632/7chdr568x7.2  (CC BY 4.0)

Invest-Gate. (2026). EGX Real Estate Pulse, Issue 04 (April 2026).
https://invest-gate.me/egx-real-estate-pulse/
```
