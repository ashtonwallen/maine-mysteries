"""OpenStreetMap context around the ranked sites (Overpass API): buildings within 250 m, roads/tracks/rail within 400 m.
  uv run --with requests scripts/08_osm_context.py
Writes out/osm_context.txt. One polite request per site.
"""
import time
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
SITES_ALL = {
    "deer_head_farm": (45.73484, -69.72145), "deer_head_south": (45.72979, -69.72229), "shirley_farm": (45.39187, -69.63531),
    "tenmile_swing": (45.74762, -69.87551), "tarratine": (45.61661, -69.84679), "somerset_jct": (45.60866, -69.79999),
    "milliken": (45.54809, -69.88457), "folsom": (45.75776, -69.69796), "penobscot_farm": (45.89217, -69.6129),
    "ronco": (45.67914, -69.6428), "misery1192": (45.56765, -69.92653), "masterman": (45.62883, -69.70329),
}
import sys
SITES = {k: v for k, v in SITES_ALL.items() if not sys.argv[1:] or k in sys.argv[1:]}
out = []
for name, (lat, lon) in SITES.items():
    q = f"""[out:json][timeout:40];
(way(around:250,{lat},{lon})[building];node(around:250,{lat},{lon})[building];
 way(around:400,{lat},{lon})[highway];way(around:400,{lat},{lon})[railway];
 node(around:1500,{lat},{lon})[place];node(around:600,{lat},{lon})[tourism];);
out tags center;"""
    try:
        r = requests.post("https://overpass.kumi.systems/api/interpreter", data={"data": q}, timeout=60, headers={"User-Agent": "desk-research-script"})
        els = r.json().get("elements", []) if r.status_code == 200 else []
        if r.status_code != 200:
            out.append(f"{name}: HTTP {r.status_code}")
    except Exception as e:  # noqa: BLE001
        els = []
        out.append(f"{name}: failed {str(e)[:60]}")
    nb = sum(1 for e in els if "building" in e.get("tags", {}))
    ways = sorted({f"{e['tags'].get('highway') or 'rail:' + e['tags'].get('railway', '')}:{e['tags'].get('name', '-')}:{e['tags'].get('access', '')}"
                   for e in els if "highway" in e.get("tags", {}) or "railway" in e.get("tags", {})})
    other = sorted({f"{e['tags'].get('place') or e['tags'].get('tourism')}:{e['tags'].get('name', '-')}" for e in els if "place" in e.get("tags", {}) or "tourism" in e.get("tags", {})})
    line = f"{name} ({lat},{lon}): buildings<250m={nb}; ways<400m={ways}; other={other}"
    print(line, flush=True)
    out.append(line)
    time.sleep(3)
# append, so a retry of a few sites (names as arguments) does not wipe earlier results
with open(ROOT / "out" / "osm_context.txt", "a", encoding="utf-8") as fh:
    fh.write("\n".join(out) + "\n")
