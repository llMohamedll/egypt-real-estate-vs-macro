# Mendeley — Egyptian Stock Exchange (EGX) index history

**Dataset**: Houssein, E., Dirar, M., Hussain, K., M. Mohamed, W. (2020). *Egyptian Stock Exchange
(EGX)*. Mendeley Data, V2. DOI [10.17632/7chdr568x7.2](https://doi.org/10.17632/7chdr568x7.2) —
licence CC BY 4.0.

**Why it is not here yet**: the dataset page renders its file list with JavaScript and the file
download needs a browser session, so `scripts/fetch_sources.py` cannot retrieve it.

## Manual download (one minute)

1. Open <https://data.mendeley.com/datasets/7chdr568x7/2>
2. Click **Download all** (or each file individually).
3. Unzip if needed and put the files in this folder, keeping the original names.
4. Run `python scripts/fetch_sources.py --check` and update `data/raw/sources.json` with each
   file's SHA-256 (`shasum -a 256 <file>`).

## What the dataset contains

Per the published description: historical data for several Egyptian Exchange indicators, obtained
from **EGID** (Egypt for Information Dissemination), for building a prediction model —

- **EGX-30** — top 30 firms by liquidity and activity, in local currency
- **EGX-30 Capped** — most-traded companies, weighted per mutual-fund rules
- **EGX-70** — wider market monitor
- **EGX-100** — 100 active firms (30 from EGX-30 + 70 from EGX-70)

The dataset has no dedicated real-estate index. Use EGX-30/EGX-70 as the market benchmark and the
Invest-Gate report for the sector-specific composition, or add a sector index from EGX directly
(see the gap list in the project README).

## What to check once downloaded

- [ ] Actual date range (the description does not state it)
- [ ] Frequency (daily / weekly / monthly) and whether values are index levels or returns
- [ ] File formats and the exact column names → record them in `data/raw/sources.json`
