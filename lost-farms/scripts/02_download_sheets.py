"""Download chosen historical 15-minute sheets (GeoTIFF) to sources/topo/. Reuses files already in private-project/data/topo_historic.
Run: uv run --with requests scripts/02_download_sheets.py
"""
import json
import shutil
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "sources" / "topo"
OUT.mkdir(parents=True, exist_ok=True)
OLD = Path(r"../private-project\data\topo_historic")
WANT = [
    "ME_Brassua_Lake_807404_1923_62500", "ME_Moosehead_Lake_807571_1922_62500", "ME_Greenville_460463_1951_62500",
    "ME_The_Forks_807702_1907_62500", "ME_The_Forks_460958_1956_62500", "ME_First_Roach_Pond_460392_1952_62500",
    "ME_North_East_Carry_808130_1954_62500", "ME_Seboomook_Lake_460863_1954_62500", "ME_Long_Pond_807557_1924_62500",
    "ME_Ragged_Lake_460788_1954_62500", "ME_Sebec_Lake_460857_1950_62500", "ME_Moosehead_Lake_460625_1957_62500",
    "ME_Brassua_Lake_460241_1957_62500", "ME_Pierce_Pond_807621_1927_62500", "ME_Kingsbury_460537_1948_62500",
]
items = json.loads((ROOT / "sources" / "htmc_list.json").read_text())
urls = {}
for it in items:
    u = (it.get("urls") or {}).get("GeoTIFF") or ""
    urls[u.rsplit("/", 1)[-1].replace("%20", "_").replace("_geo.tif", "")] = u
for w in WANT:
    dst = OUT / f"{w}_geo.tif"
    if dst.exists():
        continue
    old = OLD / dst.name
    if old.exists():
        shutil.copy2(old, dst)
        print("copied", dst.name, flush=True)
        continue
    u = urls.get(w)
    if not u:
        print("NOT IN LIST", w, flush=True)
        continue
    r = requests.get(u, timeout=300, headers={"User-Agent": "desk-research-script"})
    if r.status_code != 200:
        print("FAIL", r.status_code, w, flush=True)
        continue
    dst.write_bytes(r.content)
    print("downloaded", dst.name, len(r.content) // 1024, "kB", flush=True)
    time.sleep(1)
