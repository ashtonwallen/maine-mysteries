"""Summarise the EROS inventory (data/eros/scenes_*.json from 11_eros_inventory.py).

Writes:
  out/eros/flights.csv   one row per dataset x box x flight (project/date): frames, scale, availability
  out/eros/points.csv    for each route point, every frame whose footprint contains it
Prints a short report. No network.
Run: uv run --with shapely python arnold-1775/scripts/12_eros_summary.py
"""
import csv
import glob
import json
from collections import defaultdict
from pathlib import Path

from shapely.geometry import Point, shape

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "eros"
OUT = ROOT / "out" / "eros"
OUT.mkdir(parents=True, exist_ok=True)

# Route points (lat, lon). Approximate where marked ~.
POINTS = [
    ("fort_western", "Fort Western, Augusta", 44.3157, -69.7697),
    ("norridgewock", "Norridgewock (Old Point mission site) ~", 44.7128, -69.8195),
    ("carry_east", "Great Carrying Place, Kennebec end (now Wyman Lake) ~", 45.1530, -69.9330),
    ("carry_p3", "Portage 3, Middle to West Carry Pond (pt 9)", 45.17877, -70.07293),
    ("gap", "Portage 4 gap in the mountain (pt 2)", 45.17135, -70.14215),
    ("w1_bog_brook", "Bog Brook launch W1 (pt 5, drowned)", 45.17343, -70.18584),
    ("bog_brook_mouth", "Bog Brook mouth on the Dead River (pt 7, drowned)", 45.18213, -70.18857),
    ("flagstaff", "Old Flagstaff village, Bigelow's flagstaff ~ (drowned)", 45.2060, -70.3180),
    ("dead_river_vil", "Old Dead River village ~ (drowned)", 45.1830, -70.2550),
    ("eustis", "Eustis / head of Flagstaff Lake ~", 45.2170, -70.4790),
    ("chain_of_ponds", "Chain of Ponds ~", 45.3300, -70.6600),
    ("height_of_land", "Height of Land, Arnold's crossing ~", 45.4000, -70.8100),
    ("megantic_south", "South end of Lac Megantic ~", 45.4650, -70.8900),
]


def meta(r):
    return {m.get("fieldName"): m.get("value") for m in r.get("metadata") or []}


def date_of(r, m):
    d = (r.get("temporalCoverage") or {}).get("startDate") or m.get("Acquisition Date") or m.get("Beginning  Date") or ""
    return d[:10].replace("/", "-")


def scale_of(m):
    for k in ("Scale", "Camera Resolution", "Resolution in Meters"):
        if m.get(k):
            return f"{k}: {m[k]}"
    return ""


def avail(r, m):
    o = r.get("options") or {}
    if o.get("download"):
        hi = m.get("High Resolution Download Avail", m.get("High Resolution Download"))
        return "download" + ("" if hi in (None, True, "True") else " (medium only)")
    if o.get("order"):
        return "scan order"
    return "none"


def main():
    scenes = {}  # (dataset, entityId) -> (r, boxes)
    for f in sorted(glob.glob(str(RAW / "scenes_*.json"))):
        name = Path(f).stem[len("scenes_"):]
        for r in json.loads(Path(f).read_text()):
            ds = None
            for cand in ("aerial_combin_index", "aerial_combin", "air_space_acquired", "corona2", "declassiii", "declassii",
                         "doq_qq", "hdds_baseline", "high_res_ortho", "land_cover_trend_block", "napp", "nhap",
                         "ortho_mosaic_etm", "ortho_mosaic", "ortho_mss_scene"):
                if name.startswith(cand + "_"):
                    ds, box = cand, name[len(cand) + 1:]
                    break
            key = (ds, r["entityId"])
            if key not in scenes:
                scenes[key] = (r, set())
            scenes[key][1].add(box)

    flights = defaultdict(lambda: {"n": 0, "boxes": set(), "scale": "", "avail": set(), "ids": []})
    for (ds, eid), (r, boxes) in scenes.items():
        m = meta(r)
        d = date_of(r, m)
        proj = m.get("Project") or m.get("Mission") or m.get("Dataset") or ""
        k = (ds, proj, d)
        fl = flights[k]
        fl["n"] += 1
        fl["boxes"] |= boxes
        fl["scale"] = fl["scale"] or scale_of(m)
        fl["avail"].add(avail(r, m))
        fl["ids"].append(eid)
    with (OUT / "flights.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.writer(fh)
        w.writerow(["dataset", "project_or_mission", "date", "frames", "scale_or_resolution", "availability", "boxes", "example_entity_ids"])
        for (ds, proj, d), fl in sorted(flights.items(), key=lambda kv: (kv[0][2], kv[0][0])):
            w.writerow([ds, proj, d, fl["n"], fl["scale"], "/".join(sorted(fl["avail"])), " ".join(sorted(fl["boxes"])), " ".join(sorted(fl["ids"])[:3])])

    rows = []
    for key, label, lat, lon in POINTS:
        p = Point(lon, lat)
        for (ds, eid), (r, boxes) in scenes.items():
            cov = r.get("spatialCoverage")
            if not cov:
                continue
            try:
                poly = shape(cov)
            except Exception:
                continue
            if poly.area > 4 or not poly.contains(p):  # skip continental-scale scenes
                continue
            m = meta(r)
            c = poly.centroid
            rows.append({"point": key, "dataset": ds, "entityId": eid, "date": date_of(r, m),
                         "project": m.get("Project") or m.get("Mission") or "", "scale": scale_of(m),
                         "availability": avail(r, m),
                         "offcentre": round(c.distance(p) / max(poly.length / 4, 1e-9), 3),
                         "browse": ((r.get("browse") or [{}])[0]).get("browsePath")})
    rows.sort(key=lambda x: (x["point"], x["date"], x["offcentre"]))
    with (OUT / "points.csv").open("w", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)

    # Report: per point, dates by dataset (pre-2000 film + declass only)
    film = {"aerial_combin", "nhap", "napp", "corona2", "declassii", "declassiii", "doq_qq"}
    for key, label, *_ in POINTS:
        print(f"\n## {label}")
        by = defaultdict(lambda: defaultdict(int))
        for x in rows:
            if x["point"] == key and x["dataset"] in film:
                by[x["dataset"]][x["date"]] += 1
        for ds in sorted(by):
            ds_dates = sorted(by[ds])
            print(f"  {ds:14s} {len(ds_dates):3d} dates: " + ", ".join(ds_dates[:40]))


if __name__ == "__main__":
    main()
