"""Look up each candidate point in the public 'Maine Conserved Lands' layer (ArcGIS Online, Maine GeoLibrary).

  uv run --with requests --with pyproj scripts/06_land_status.py [extra "name,lon,lat" ...]
Writes out/land_status.csv. A blank result means the point is not in any mapped conserved parcel (ordinary private land).
This is a point test against a statewide layer; it is not a title search.
"""
import csv
import sys
import time
from pathlib import Path

import requests

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, ll  # noqa: E402

URL = "https://services1.arcgis.com/RbMX0mRVOFNTdLzd/arcgis/rest/services/Maine_Conserved_Lands_All/FeatureServer/0/query"
pts = []
for r in csv.DictReader(open(ROOT / "sources" / "candidates.csv", encoding="utf-8")):
    lon, lat = ll(float(r["x"]), float(r["y"]))
    pts.append((r["id"], r["name"], lon, lat))
for a in sys.argv[1:]:
    n, lon, lat = a.split(",")
    pts.append(("x", n, float(lon), float(lat)))
out = []
for i, n, lon, lat in pts:
    p = dict(geometry=f"{lon},{lat}", geometryType="esriGeometryPoint", inSR=4326, spatialRel="esriSpatialRelIntersects",
             outFields="*", returnGeometry="false", f="json")
    try:
        j = requests.get(URL, params=p, timeout=60, headers={"User-Agent": "desk-research-script"}).json()
        feats = [f["attributes"] for f in j.get("features", [])]
    except Exception as e:  # noqa: BLE001
        feats = [{"PARCEL_NAME": "QUERY FAILED " + str(e)[:40]}]
    keys = ["PROJECT", "PARCEL_NAME", "DESIGNATION", "CONS1_TYPE", "HOLD1_NAME", "PUB_ACCESS", "CONS_TYPE", "HOLDER", "OWNER_TYPE"]
    desc = " || ".join("; ".join(f"{k}={f[k]}" for k in keys if f.get(k) not in (None, "", " ")) for f in feats)
    out.append(dict(id=i, name=n, lat=round(lat, 5), lon=round(lon, 5), conserved=desc))
    print(i, n, "->", desc[:200], flush=True)
    time.sleep(0.3)
with open(ROOT / "out" / "land_status.csv", "w", newline="", encoding="utf-8") as fh:
    w = csv.DictWriter(fh, out[0].keys()); w.writeheader(); w.writerows(out)
