#!/usr/bin/env python3
"""Parse the figshare Appendix A PDF into a clean quarterly CSV."""

import pdfplumber
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
INTERIM = ROOT / "data" / "interim"
INTERIM.mkdir(parents=True, exist_ok=True)

PDF_PATH = RAW / "figshare" / "Appendix A - Data Base (Mustafa 2024).pdf"
OUT_PATH = INTERIM / "re_cycle_quarterly.csv"

def parse_quarter(quarter_str: str) -> str:
    """Parse quarter string like 'Mar-12' to 'YYYY-QN' string."""
    month_map = {
        'Mar': 1, 'Jun': 2, 'Sep': 3, 'Dec': 4
    }
    parts = quarter_str.split('-')
    month_abbr = parts[0]
    year = int(parts[1])
    year = year + 2000 if year < 50 else year + 1900
    return f"{year}-Q{month_map[month_abbr]}"

def main():
    pdf = pdfplumber.open(PDF_PATH)
    page = pdf.pages[0]
    tables = page.extract_tables()
    
    # Table 0 is the quarterly data
    table = tables[0]
    
    # Header is rows 0-2
    # Row 0: "Data Base Inputs (2012-2022)" - title
    # Row 1: "Real Values", None, None, None, None, None, "Normalised Indicators", None, None, None, None
    # Row 2: actual column names
    headers = table[2]
    
    # Column mapping from header to clean name
    col_map = {
        'Quarter': 'quarter',
        'USD to\nEGP': 'usd_egp',
        'Demand\nIndex': 'demand_index',
        'Construction\nMaterials Cost': 'construction_materials_cost',
        'Real Estate\nto Public-\nExpenditure\n%': 're_public_expenditure_pct',
        'Housing Units\nSupply': 'housing_units_supply',
        'Supply\nIndicator': 'supply_indicator',
        'Economic\nIndicator': 'economic_indicator',
        'Demand\nIndicator': 'demand_indicator_norm',
        'Cost\nIndicator': 'cost_indicator',
        'Cash Flow\nindicator': 'cash_flow_indicator'
    }
    
    rows = []
    for row in table[3:]:  # data rows
        if not row[0] or row[0] == '':
            continue
        
        d = {}
        for i, h in enumerate(headers):
            if h and i < len(row) and row[i] is not None and row[i] != '':
                val = row[i].replace(',', '').strip()
                col_name = col_map.get(h, h.replace('\n', ' ').strip())
                try:
                    d[col_name] = float(val)
                except ValueError:
                    d[col_name] = None
            else:
                col_name = col_map.get(h, h.replace('\n', ' ').strip())
                d[col_name] = None
        
        # Parse quarter from the Quarter column
        if 'quarter' in d and d['quarter'] is not None:
            d['quarter'] = parse_quarter(str(d['quarter']))
        elif row[0]:
            d['quarter'] = parse_quarter(row[0])
        
        rows.append(d)
    
    df = pd.DataFrame(rows)
    df = df.sort_values('quarter').reset_index(drop=True)
    df.to_csv(OUT_PATH, index=False)
    print(f"Saved {len(df)} quarters to {OUT_PATH}")
    print(df[['quarter', 'usd_egp', 'demand_index', 'construction_materials_cost', 
              're_public_expenditure_pct', 'housing_units_supply']].head(10))
    print(df[['quarter', 'usd_egp', 'demand_index', 'construction_materials_cost', 
              're_public_expenditure_pct', 'housing_units_supply']].tail(10))

if __name__ == "__main__":
    main()