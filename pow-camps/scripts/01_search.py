"""Search EarthExplorer (M2M) for air photos of the Spencer Lake POW camp area.

Run: uv run --with requests python pow-camps/scripts/01_search.py
Writes data/search_<box>.json (git-ignored) and out/frames_<box>.csv.
"""
import csv, json, sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "arnold-1775" / "scripts"))
from m2m import M2M, M2MError, mbr  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
(ROOT / "data").mkdir(exist_ok=True); (ROOT / "out").mkdir(exist_ok=True)
BOXES = {"spencer_north": (-70.31, 45.425, -70.28, 45.468)}  # narrows (Spencer Lake Camps) to head of Fish Pond (Hobbstown Depot Camp)
KEEP = ("aerial", "nhap", "napp", "corona", "declass", "doq", "dasc", "mhap", "single")

def flat(m):
    return {f["fieldName"]: f.get("value") for f in (m or []) if f.get("fieldName")}

with M2M() as api:
    for key, (w, s, e, n) in BOXES.items():
        ds = api.call("dataset-search", {"spatialFilter": mbr(w, s, e, n)}) or []
        names = [d["datasetAlias"] for d in ds if any(k in d["datasetAlias"].lower() for k in KEEP)]
        print(key, "datasets:", names)
        rows, raw = [], {}
        for alias in names:
            try:
                d = api.call("scene-search", {"datasetName": alias, "sceneFilter": {"spatialFilter": mbr(w, s, e, n)},
                                              "maxResults": 1000, "metadataType": "full"})
            except M2MError as ex:
                print(" ", alias, "ERR", ex); continue
            res = (d or {}).get("results") or []
            raw[alias] = res
            for r in res:
                m = flat(r.get("metadata"))
                date = r.get("temporalCoverage", {}).get("startDate", "")[:10]
                rows.append({"dataset": alias, "entityId": r["entityId"], "date": date,
                             "scale": m.get("Scale") or m.get("Photo Scale") or "",
                             "project": m.get("Project") or m.get("Project Code") or "",
                             "browse": (r.get("browse") or [{}])[0].get("browsePath", "")})
            print(" ", alias, len(res))
        (ROOT / "data" / f"search_{key}.json").write_text(json.dumps(raw, indent=1))
        rows.sort(key=lambda r: r["date"])
        with open(ROOT / "out" / f"frames_{key}.csv", "w", newline="") as fh:
            wr = csv.DictWriter(fh, fieldnames=list(rows[0]) if rows else ["dataset"]); wr.writeheader(); wr.writerows(rows)
        for r in rows:
            if r["date"] < "1975":
                print(r["date"], r["dataset"], r["entityId"], r["scale"], r["project"])
