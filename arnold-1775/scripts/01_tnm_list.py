"""List USGS TNM products over the Great Carrying Place: 1 m DEM tiles and historical topo sheets.
Writes sources/tnm_dem1m.json and sources/tnm_histopo.json and prints a short table.
Run: uv run --with requests scripts/01_tnm_list.py
"""
import json
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
BBOX = "-70.25,45.10,-69.88,45.30"
API = "https://tnmaccess.nationalmap.gov/api/v1/products"

for tag, ds in (("dem1m", "Digital Elevation Model (DEM) 1 meter"), ("histopo", "Historical Topographic Maps")):
    items, off = [], 0
    while True:
        r = requests.get(API, params={"datasets": ds, "bbox": BBOX, "max": 100, "offset": off, "outputFormat": "JSON"}, timeout=120)
        r.raise_for_status()
        j = r.json()
        items += j.get("items", [])
        off += 100
        if off >= j.get("total", 0):
            break
    (ROOT / "sources" / f"tnm_{tag}.json").write_text(json.dumps(items, indent=1))
    print("==", tag, len(items))
    for it in sorted(items, key=lambda i: i["title"]):
        print(it["title"][:95], "|", it.get("publicationDate"), "|", it.get("downloadURL"))
