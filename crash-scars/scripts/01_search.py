"""Search EarthExplorer (M2M) for air photos over crash-candidate boxes.

Run: uv run --with requests python crash-scars/scripts/01_search.py
Writes data/search_<key>.json (git-ignored) and out/frames_<key>.csv.
"""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "arnold-1775" / "scripts"))
from m2m import M2M, M2MError, mbr  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
(ROOT / "data").mkdir(exist_ok=True); (ROOT / "out").mkdir(exist_ok=True)
# key: (west, south, east, north, crash date)
BOXES = {
    "f106_caswell_1966": (-67.86, 46.97, -67.76, 47.03, "1966-03-17"),
    "b52_loring_1969": (-67.93, 46.96, -67.84, 47.01, "1969-09-04"),
}
DATASETS = ["aerial_combin", "nhap", "napp", "corona2", "declassii", "declassiii"]

def flat(m):
    return {f["fieldName"]: f.get("value") for f in (m or []) if f.get("fieldName")}

with M2M() as api:
    for key, (w, s, e, n, crash) in BOXES.items():
        rows, raw = [], {}
        for alias in DATASETS:
            try:
                d = api.call("scene-search", {"datasetName": alias, "sceneFilter": {"spatialFilter": mbr(w, s, e, n)},
                                              "maxResults": 1000, "metadataType": "full"})
            except M2MError as ex:
                print(" ", alias, "ERR", ex); continue
            res = (d or {}).get("results") or []
            raw[alias] = res
            for r in res:
                m = flat(r.get("metadata"))
                rows.append({"dataset": alias, "entityId": r["entityId"],
                             "date": r.get("temporalCoverage", {}).get("startDate", "")[:10],
                             "scale": m.get("Scale") or "", "project": m.get("Project") or ""})
        (ROOT / "data" / f"search_{key}.json").write_text(json.dumps(raw))
        rows.sort(key=lambda r: r["date"])
        with open(ROOT / "out" / f"frames_{key}.csv", "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=["dataset", "entityId", "date", "scale", "project"]); wr.writeheader(); wr.writerows(rows)
        dates = sorted({(r["date"], r["dataset"], r["scale"]) for r in rows})
        print(key, "crash", crash)
        for dt in dates:
            if "1950" <= dt[0] <= "1980":
                print("  ", *dt)
