"""Print UTM ends and lengths of the OSM ways that matter (trails, camp roads, streams).
Run: uv run --with pyproj scripts/06_osm_summary.py
"""
import json
import math
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, utm  # noqa: E402

j = json.loads((ROOT / "sources" / "osm_gcp.json").read_text())
pat = re.compile(sys.argv[1] if len(sys.argv) > 1 else "Arnold|Portage|Spring Road|Storey|Carrying Place Stream|West Carry|Bog Brook|Sandy Stream|Carry Pond Road", re.I)
for e in j["elements"]:
    if e["type"] != "way":
        continue
    nm = e.get("tags", {}).get("name", "")
    if not pat.search(nm):
        continue
    pts = [utm(g["lon"], g["lat"]) for g in e["geometry"]]
    L = sum(math.dist(pts[i], pts[i + 1]) for i in range(len(pts) - 1))
    step = max(1, len(pts) // 8)
    print(e["id"], nm, e["tags"].get("highway") or e["tags"].get("waterway"), f"len {L:.0f} m", "pts:", " ".join(f"({x:.0f},{y:.0f})" for x, y in pts[::step] + [pts[-1]]))
