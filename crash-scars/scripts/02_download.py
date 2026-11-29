"""Download chosen EarthExplorer frames via M2M, one file at a time.

Usage:
  uv run --with requests python crash-scars/scripts/02_download.py options <dataset> <entityId>...
  uv run --with requests python crash-scars/scripts/02_download.py get <dataset> <high|medium> <entityId>...

Files go to arnold-1775/data/eros/frames/ (git-ignored). Already-downloaded files are skipped.
Pattern follows private-project/scripts/32_usgs_m2m.py, which worked on this account.
"""
import sys
import time
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "arnold-1775" / "scripts"))
from m2m import M2M  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "data" / "frames"
LABEL = "crashscars"


def fetch(api, url):
    r = api.s.get(url, stream=True, timeout=900)
    r.raise_for_status()
    cd = r.headers.get("content-disposition", "")
    fn = cd.split("filename=")[-1].strip('"; ') if "filename=" in cd else url.split("/")[-1].split("?")[0]
    p = OUT / fn
    if p.exists() and p.stat().st_size > 0:
        r.close()
        print("have", p.name)
        return
    tmp = p.with_suffix(p.suffix + ".part")
    with open(tmp, "wb") as fh:
        for chunk in r.iter_content(1 << 20):
            fh.write(chunk)
    tmp.replace(p)
    print("saved", p.name, round(p.stat().st_size / 1e6, 1), "MB", flush=True)


def main():
    mode, ds = sys.argv[1], sys.argv[2]
    OUT.mkdir(parents=True, exist_ok=True)
    with M2M() as api:
        if mode == "retrieve":
            # collect anything already requested under LABEL; poll once a minute for up to an hour
            done_urls = set()
            for _ in range(60):
                r = api.call("download-retrieve", {"label": LABEL}) or {}
                for x in (r.get("available") or []) + (r.get("requested") or []):
                    u = x.get("url")
                    if u and u not in done_urls:
                        fetch(api, u)
                        done_urls.add(u)
                q = r.get("queueSize", 0)
                print("fetched", len(done_urls), "queue", q, flush=True)
                if not q:
                    break
                time.sleep(60)
            return
        if mode == "options":
            for o in api.call("download-options", {"datasetName": ds, "entityIds": sys.argv[3:]}) or []:
                print(o["entityId"], "|", o.get("productName"), "|", "available" if o.get("available") else "NOT available", "|", o.get("filesize"))
            return
        want, ids = sys.argv[3], sys.argv[4:]
        opts = api.call("download-options", {"datasetName": ds, "entityIds": ids}) or []
        pick = {}
        for o in opts:
            if not o.get("available"):
                continue
            name = (o.get("productName") or "").lower()
            if "calibration" in name or "index" in name and "frame" not in name:
                continue
            is_high = "high" in name
            if (want == "high") == is_high:
                pick[o["entityId"]] = o
        # fall back to any available image product
        for o in opts:
            if o.get("available") and o["entityId"] not in pick and "calibration" not in (o.get("productName") or "").lower():
                pick[o["entityId"]] = o
        for eid in ids:
            print(eid, "->", pick[eid].get("productName") if eid in pick else "nothing available")
        if not pick:
            return
        req = api.call("download-request", {"downloads": [{"entityId": e, "productId": o["id"]} for e, o in pick.items()], "label": LABEL}) or {}
        for d in req.get("availableDownloads", []):
            fetch(api, d["url"])
        pending = len(req.get("preparingDownloads", []))
        done_urls = {d["url"] for d in req.get("availableDownloads", [])}
        for _ in range(40):
            if not pending:
                break
            time.sleep(30)
            r = api.call("download-retrieve", {"label": LABEL}) or {}
            for x in (r.get("available") or []) + (r.get("requested") or []):
                u = x.get("url")
                if u and u not in done_urls:
                    fetch(api, u)
                    done_urls.add(u)
                    pending -= 1
            print("waiting on", pending, flush=True)
        if pending:
            print("still preparing:", pending, "- rerun the same command later")


if __name__ == "__main__":
    main()
