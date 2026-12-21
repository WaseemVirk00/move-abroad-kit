#!/usr/bin/env python3
"""List every https link in the reference files and report which ones do not answer.

Informational only (exit code 0): some government sites block scripts or are slow
from some countries. Run it before updating a 'Last verified' date, then open any
failing link in a browser yourself.
Usage: python scripts/check-links.py
"""
import re
import urllib.request
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
if __import__("os").name == "nt" and not str(ROOT).startswith("\\\\?\\"):
    ROOT = Path("\\\\?\\" + str(ROOT))  # allow paths over 260 characters on Windows
URL = re.compile(r"https://[^\s)|>`]+")
seen = set()
for md in sorted((ROOT / "plugin" / "skills").glob("*/references/**/*.md")):
    for url in URL.findall(md.read_text(encoding="utf-8")):
        url = url.rstrip(".,;")
        if url in seen or "{" in url:
            continue
        seen.add(url)
        req = urllib.request.Request(url, headers={"User-Agent": "move-abroad-kit link check"})
        try:
            with urllib.request.urlopen(req, timeout=20) as r:
                status = r.status
        except Exception as e:  # noqa: BLE001
            status = getattr(e, "code", type(e).__name__)
        print(f"{status}\t{url}")
