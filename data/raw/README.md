# Raw data — provenance

Everything in this folder is unmodified source material. Do not edit these files; cleaning and
reshaping belong in `data/interim/` and `data/processed/`.

Machine-readable provenance (DOI, licence, SHA-256, coverage) is in [`sources.json`](sources.json).
The retrieval script is `scripts/fetch_sources.py`.

| Folder | Source | Retrieval |
|--------|--------|-----------|
| `figshare/` | Mustafa, Nada (2024). *Appendix A.pdf*. figshare. DOI [10.6084/m9.figshare.25843774.v1](https://doi.org/10.6084/m9.figshare.25843774.v1) — CC BY 4.0 | automatic (`scripts/fetch_sources.py`) |
| `invest_gate/` | Invest-Gate, *EGX Real Estate Pulse*, Issue 04 (April 2026) — [invest-gate.me/egx-real-estate-pulse](https://invest-gate.me/egx-real-estate-pulse/) | automatic (latest issue only) |
| `mendeley/` | Houssein, Dirar, Hussain & Mohamed (2020). *Egyptian Stock Exchange (EGX)*. Mendeley Data, DOI [10.17632/7chdr568x7.2](https://doi.org/10.17632/7chdr568x7.2) — CC BY 4.0 | **manual** — see `mendeley/README.md` |

## Integrity check

```bash
shasum -a 256 data/raw/figshare/*.pdf data/raw/invest_gate/*.pdf
```

Expected hashes are recorded in `sources.json`.

## Why the Mendeley dataset is manual

The Mendeley Data page builds its file list in JavaScript, and the file-download endpoint requires a
browser session cookie. There is no public unauthenticated API for the files (the documented
`api.mendeley.com` route returns `401 No auth header`). One click on **Download all** fixes it.
