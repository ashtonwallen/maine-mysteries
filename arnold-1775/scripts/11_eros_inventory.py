"""Inventory EarthExplorer (M2M) imagery along Arnold's 1775 route.

1. dataset-search over each corridor box to find which datasets have any coverage.
2. scene-search each relevant dataset in each box (sequential, paged), full metadata.
3. Write raw JSON to data/eros/ (git-ignored) and a flat CSV to out/eros/scenes.csv.

Run:  uv run --with requests python arnold-1775/scripts/11_eros_inventory.py
"""
import csv
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from m2m import M2M, M2MError, mbr  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
RAW = ROOT / "data" / "eros"
OUT = ROOT / "out" / "eros"
RAW.mkdir(parents=True, exist_ok=True)
OUT.mkdir(parents=True, exist_ok=True)

# (key, label, west, south, east, north)
CORRIDOR = [
    ("kennebec_lower", "Kennebec: Fort Western (Augusta) to Norridgewock", -69.90, 44.29, -69.68, 44.78),
    ("kennebec_upper", "Kennebec: Norridgewock to the Carrying Place (Wyman Lake)", -70.00, 44.70, -69.78, 45.16),
    ("carry_ponds", "Great Carrying Place: Kennebec to Bog Brook", -70.21, 45.14, -69.92, 45.20),
    ("dead_river_flagstaff", "Dead River under Flagstaff Lake (Bog Brook to Eustis)", -70.48, 45.12, -70.15, 45.30),
    ("north_branch_chain", "North Branch Dead River and Chain of Ponds", -70.75, 45.18, -70.40, 45.42),
    ("height_of_land_megantic", "Height of Land to Lac Megantic", -71.00, 45.34, -70.68, 45.62),
]

# Dataset name fragments worth keeping (historic aerial / declass / film).
KEEP = ("aerial", "nhap", "napp", "corona", "declass", "doq", "high_res", "ortho", "dasc", "aircraft", "single", "photo", "mhap", "space_acq", "lima")
MAX_PER = 20000


def flat_meta(m):
    out = {}
    for f in m or []:
        name = f.get("fieldName")
        if name:
            out[name] = f.get("value")
    return out


def main():
    rows = []
    with M2M() as api:
        # 1. Which datasets touch the corridor at all?
        datasets = {}
        for key, label, w, s, e, n in CORRIDOR:
            ds = api.call("dataset-search", {"spatialFilter": mbr(w, s, e, n)}) or []
            (RAW / f"datasets_{key}.json").write_text(json.dumps(ds, indent=1))
            for d in ds:
                datasets.setdefault(d["datasetAlias"], d)
            print(key, len(ds), "datasets")
        names = sorted(datasets)
        (RAW / "datasets_all.json").write_text(json.dumps([datasets[n] for n in names], indent=1))
        keep = [n for n in names if any(k in n.lower() or k in (datasets[n].get("collectionName") or "").lower() for k in KEEP)]
        print("all datasets:", names)
        print("searching:", keep)

        # 2. Scenes per dataset per box.
        for alias in keep:
            for key, label, w, s, e, n in CORRIDOR:
                got, start = [], 1
                while True:
                    try:
                        data = api.call("scene-search", {
                            "datasetName": alias,
                            "sceneFilter": {"spatialFilter": mbr(w, s, e, n)},
                            "maxResults": 1000,
                            "startingNumber": start,
                            "metadataType": "full",
                        })
                    except M2MError as ex:
                        print("  ", alias, key, "ERROR", ex)
                        break
                    res = (data or {}).get("results") or []
                    got += res
                    nxt = (data or {}).get("nextRecord")
                    total = (data or {}).get("totalHits")
                    if not res or not nxt or nxt <= start or len(got) >= MAX_PER or (total and len(got) >= total):
                        break
                    start = nxt
                print(f"  {alias:28s} {key:24s} {len(got)}")
                if not got:
                    continue
                (RAW / f"scenes_{alias}_{key}.json").write_text(json.dumps(got))
                for r in got:
                    meta = flat_meta(r.get("metadata"))
                    tc = r.get("temporalCoverage") or {}
                    browse = (r.get("browse") or [{}])[0]
                    rows.append({
                        "dataset": alias,
                        "box": key,
                        "entityId": r.get("entityId"),
                        "displayId": r.get("displayId"),
                        "date": (tc.get("startDate") or meta.get("Acquisition Date") or "")[:10],
                        "meta": json.dumps(meta, ensure_ascii=False),
                        "browse": browse.get("browsePath"),
                        "footprint": json.dumps((r.get("spatialCoverage") or {}).get("coordinates")),
                    })
    with (OUT / "scenes.csv").open("w", newline="", encoding="utf-8") as fh:
        wr = csv.DictWriter(fh, fieldnames=list(rows[0].keys()) if rows else ["dataset"])
        wr.writeheader()
        wr.writerows(rows)
    print("rows", len(rows))


if __name__ == "__main__":
    main()
