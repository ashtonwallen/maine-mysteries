"""Poll the M2M download queue for the pow-camps and crash-scars labels and save files as they become ready.

Run: uv run --with requests python pow-camps/scripts/04_retrieve.py [minutes]
"""
import sys, time
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parents[2] / "arnold-1775" / "scripts"))
sys.path.insert(0, str(Path(__file__).parent))
from m2m import M2M  # noqa: E402
import importlib.util
spec = importlib.util.spec_from_file_location("dl", Path(__file__).parent / "03_download.py"); dl = importlib.util.module_from_spec(spec); spec.loader.exec_module(dl)

ROOTS = Path(__file__).resolve().parents[2]
LABELS = {"powcamps": ROOTS / "pow-camps" / "data" / "frames", "powcamps_med": ROOTS / "pow-camps" / "data" / "frames",
          "crashscars": ROOTS / "crash-scars" / "data" / "frames"}
mins = int(sys.argv[1]) if len(sys.argv) > 1 else 60
done = set()
with M2M() as api:
    for i in range(mins):
        left = 0
        for lab, out in LABELS.items():
            dl.OUT = out; out.mkdir(parents=True, exist_ok=True)
            r = api.call("download-retrieve", {"label": lab}) or {}
            for x in (r.get("available") or []):
                u = x.get("url")
                if u and u not in done:
                    dl.fetch(api, u); done.add(u)
            left += r.get("queueSize") or 0
        print(time.strftime("%H:%M"), "saved", len(done), "queued", left, flush=True)
        if left == 0 and done:
            break
        time.sleep(60)
