#!/usr/bin/env python3
"""Put the v2 site live: build v2/out and replace docs/ with it, keeping what must not change.

Run ONLY after moran approves going live:   python3 v2/switch.py [target_dir]
Kept from the current docs/ (untouched):
  CNAME, .nojekyll, robots.txt, llms.txt   domain + crawler files
  leads/ + style.css + favicon.svg         Google Ads landing page (?g= variants, conversion tracking) and the files it uses
  מי-אני/, צרו-קשר/                        redirects from the old SITE123 URLs
Every other old URL keeps the same path in v2 (/, /about/, /contact/, /services/<x>/, /guides/<x>/, /en/...),
and /services/market-research/ + /en/services/market-research/ become redirects to /market-research/.
"""
import shutil
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
DOCS = Path(sys.argv[1]) if len(sys.argv) > 1 else HERE.parent / "docs"
KEEP = {"CNAME", ".nojekyll", "robots.txt", "llms.txt", "leads", "style.css", "favicon.svg", "מי-אני", "צרו-קשר"}

subprocess.run([sys.executable, str(HERE / "build.py")], check=True, stdout=subprocess.DEVNULL)
out = HERE / "out"
for item in DOCS.iterdir():
    if item.name not in KEEP:
        shutil.rmtree(item) if item.is_dir() else item.unlink()
for item in out.iterdir():
    dest = DOCS / item.name
    if item.name in KEEP:
        continue
    shutil.copytree(item, dest) if item.is_dir() else shutil.copy2(item, dest)
print("docs/ now serves v2. Kept:", ", ".join(sorted(k for k in KEEP if (DOCS / k).exists())))
