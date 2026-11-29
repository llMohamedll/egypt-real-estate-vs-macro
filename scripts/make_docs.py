#!/usr/bin/env python3
"""
Build documentation artifacts for GitHub Pages deployment.
Run from repo root: python scripts/make_docs.py
"""
import shutil
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
OUTPUTS = ROOT / 'outputs'
DOCS = ROOT / 'docs'
DOCS.mkdir(exist_ok=True)

# Copy interactive dashboard to docs/ for GitHub Pages
for html in OUTPUTS.glob('*.html'):
    shutil.copy2(html, DOCS / html.name)
    print(f'Copied {html.name} -> docs/')

# Copy static dashboard PNG
png = OUTPUTS / 'dashboard.png'
if png.exists():
    shutil.copy2(png, DOCS / 'dashboard.png')
    print(f'Copied dashboard.png -> docs/')

# Copy key metrics as JSON for easy embedding
import csv, json
metrics_csv = OUTPUTS / 'key_metrics.csv'
if metrics_csv.exists():
    with open(metrics_csv) as f:
        reader = csv.DictReader(f)
        metrics = next(reader)
    with open(DOCS / 'key_metrics.json', 'w') as f:
        json.dump(metrics, f, indent=2)
    print('Created docs/key_metrics.json')

print('\nDocumentation build complete. Enable GitHub Pages on /docs folder.')