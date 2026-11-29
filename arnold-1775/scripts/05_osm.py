"""Fetch OpenStreetMap paths, tracks, roads, streams and water bodies over the Great Carrying Place (Overpass API).
Writes sources/osm_gcp.json. Run: uv run --with requests scripts/05_osm.py
"""
import json
from pathlib import Path

import requests

ROOT = Path(__file__).resolve().parents[1]
Q = """
[out:json][timeout:120];
(
  way["highway"](45.125,-70.235,45.275,-69.905);
  way["waterway"](45.125,-70.235,45.275,-69.905);
  relation["route"="hiking"](45.125,-70.235,45.275,-69.905);
  node["historic"](45.125,-70.235,45.275,-69.905);
  node["tourism"](45.125,-70.235,45.275,-69.905);
  node["information"](45.125,-70.235,45.275,-69.905);
);
out body geom;
"""
r = requests.post("https://overpass-api.de/api/interpreter", data={"data": Q}, timeout=180,
                  headers={"User-Agent": "desk-research-script/1.0"})
r.raise_for_status()
j = r.json()
(ROOT / "sources" / "osm_gcp.json").write_text(json.dumps(j))
names = {}
for e in j["elements"]:
    t = e.get("tags", {})
    k = (e["type"], t.get("highway") or t.get("waterway") or t.get("route") or t.get("historic") or t.get("tourism") or "", t.get("name", ""))
    names[k] = names.get(k, 0) + 1
for k, v in sorted(names.items()):
    if k[2]:
        print(v, k)
print(len(j["elements"]), "elements")
