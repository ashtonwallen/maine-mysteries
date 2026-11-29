"""List USGS historical topo sheets (TNM API) over the Moosehead country. Writes sources/htmc_list.json and prints pre-1960 sheets.
Run: uv run --with requests scripts/01_list_htmc.py
"""
import json
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
BBOX = "-70.10,45.20,-69.20,46.00"
items = []
off = 0
while True:
    r = requests.get("https://tnmaccess.nationalmap.gov/api/v1/products",
                     params={"datasets": "Historical Topographic Maps", "bbox": BBOX, "max": 100, "offset": off,
                             "prodFormats": "GeoTIFF"}, timeout=120, headers={"User-Agent": "desk-research-script"})
    r.raise_for_status()
    j = r.json()
    items += j.get("items", [])
    print("got", len(items), "of", j.get("total"), flush=True)
    if not j.get("items") or len(items) >= j.get("total", 0):
        break
    off += 100
    time.sleep(1)
(ROOT / "sources" / "htmc_list.json").write_text(json.dumps(items))
rows = []
for it in items:
    u = (it.get("urls") or {}).get("GeoTIFF") or ""
    name = u.rsplit("/", 1)[-1]
    parts = name.replace("%20", "_").split("_")
    try:
        year, scale = int(parts[-3]), int(parts[-2])
    except Exception:  # noqa: BLE001
        continue
    bb = it["boundingBox"]
    rows.append((scale, name.replace("%20", "_"), year, bb["minX"], bb["minY"], bb["maxX"], bb["maxY"]))
for r in sorted(rows):
    if r[2] < 1960 and r[0] <= 62500:
        print(r)
