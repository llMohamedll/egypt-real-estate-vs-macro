#!/usr/bin/env python3
"""Download the open-access sources into data/raw/ and verify their hashes.

    python scripts/fetch_sources.py            # download what can be automated
    python scripts/fetch_sources.py --check    # verify existing files only

Figshare and Invest-Gate are fetched automatically. The Mendeley dataset cannot be:
its file list is rendered client-side and the download endpoint needs a browser
session, so the script prints the manual steps instead.

Standard library only — no requests/network dependencies to install.
"""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import sys
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "raw"
SOURCES = json.loads((RAW / "sources.json").read_text())["sources"]
UA = {"User-Agent": "Mozilla/5.0 (compatible; egypt-real-estate-vs-macro/1.0)"}


def sha256(path: Path) -> str:
    h = hashlib.sha256()
    with path.open("rb") as fh:
        for chunk in iter(lambda: fh.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fetch(url: str, dest: Path) -> None:
    dest.parent.mkdir(parents=True, exist_ok=True)
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=120) as resp, dest.open("wb") as out:
        out.write(resp.read())


def figshare_url(article_id: int) -> str:
    with urllib.request.urlopen(
        urllib.request.Request(f"https://api.figshare.com/v2/articles/{article_id}", headers=UA),
        timeout=60,
    ) as resp:
        meta = json.load(resp)
    return meta["files"][0]["download_url"]


def invest_gate_label(pdf: Path) -> str:
    """Read 'ISSUE 04 | APRIL 2026' off the cover so the file name tracks the issue."""
    from pypdf import PdfReader  # optional, only for naming

    text = (PdfReader(str(pdf)).pages[0].extract_text() or "")
    m = re.search(r"ISSUE\s*(\d+)\s*\|\s*([A-Za-z]+\.?\s*\d{4})", text, re.I)
    if not m:
        return pdf.stem
    month_year = re.sub(r"\s+", "-", m.group(2).strip().rstrip(".").replace(". ", "-"))
    return f"EGX Real Estate Pulse {month_year}"


def main(argv: list[str] | None = None) -> int:
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--check", action="store_true", help="verify hashes of existing files; no downloads")
    args = ap.parse_args(argv)

    failures = 0
    for src in SOURCES:
        sid, rel, want = src["id"], src.get("file"), src.get("sha256")
        if not rel:
            print(f"[manual] {sid}: {src['landing_page']}")
            continue
        dest = ROOT / rel
        if not args.check and not dest.exists():
            print(f"[fetch ] {sid}")
            if sid == "figshare_re_cycle":
                fetch(figshare_url(25843774), dest)
            elif sid == "invest_gate_pulse":
                tmp = dest.with_suffix(".tmp.pdf")
                fetch(src["landing_page"], tmp)
                renamed = tmp.with_name(invest_gate_label(tmp) + ".pdf")
                tmp.rename(renamed)
                dest = renamed
                src["file"] = str(renamed.relative_to(ROOT))
        if not dest.exists():
            print(f"  MISSING {dest.relative_to(ROOT)}")
            failures += 1
            continue
        got = sha256(dest)
        status = "ok" if want is None or got == want else "HASH MISMATCH"
        if status != "ok":
            failures += 1
        print(f"  {dest.relative_to(ROOT)}  {got[:16]}…  {status}")

    print("\nMendeley: manual download required — see data/raw/mendeley/README.md")
    return 1 if failures else 0


if __name__ == "__main__":
    raise SystemExit(main())
