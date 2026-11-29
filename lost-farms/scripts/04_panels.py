"""One comparison panel per candidate: 2024 lidar (shaded local relief), old map crop, current imagery.

  uv run --with rasterio --with scipy --with pillow --with pyproj --with numpy --with requests scripts/04_panels.py [ids...] [--size 600]
Writes out/panels/<id>.jpg and appends stats to out/panels/stats.csv.
Left: lidar window (size m square, drawn 1000 px, 100 m grid ticks). Right top: old map, 1.2 km square. Right bottom: USGS imagery, same window as lidar.
"""
import csv
import io
import sys
import time
from pathlib import Path

import numpy as np
import rasterio
import requests
from PIL import Image, ImageDraw, ImageFont
from rasterio.windows import from_bounds

sys.path.insert(0, str(Path(__file__).parent))
import terrain as T  # noqa: E402
from common import ROOT, ll  # noqa: E402

SHEETS = {"Moosehead Lake 1922": "Moosehead_Lake_807571_1922", "Brassua Lake 1923": "Brassua_Lake_807404_1923",
          "Greenville 1951": "Greenville_460463_1951", "First Roach Pond 1952": "First_Roach_Pond_460392_1952",
          "North East Carry 1954": "North_East_Carry_808130_1954", "The Forks 1907": "The_Forks_807702_1907"}
args = [a for a in sys.argv[1:] if not a.startswith("--")]
size = 600
if "--size" in sys.argv:
    size = int(sys.argv[sys.argv.index("--size") + 1])
    args = [a for a in args if a != str(size)]
OUT = ROOT / "out" / "panels"
OUT.mkdir(parents=True, exist_ok=True)
try:
    font = ImageFont.truetype("arial.ttf", 18)
except Exception:  # noqa: BLE001
    font = ImageFont.load_default()
rows = list(csv.DictReader(open(ROOT / "sources" / "candidates.csv", encoding="utf-8")))


def old_map(sheet, x, y, half=600, px=500):
    with rasterio.open(ROOT / "sources" / "topo_utm" / f"{SHEETS[sheet]}.tif") as s:
        w = from_bounds(x - half, y - half, x + half, y + half, s.transform)
        a = s.read(window=w, boundless=True, fill_value=255)
    im = Image.fromarray(np.moveaxis(a, 0, -1)).resize((px, px), Image.LANCZOS)
    d = ImageDraw.Draw(im)
    c = px / 2
    r = px * (size / 2) / (2 * half)
    d.rectangle([c - r, c - r, c + r, c + r], outline=(255, 0, 255), width=2)
    return im


def imagery(b, px=500):
    u = "https://basemap.nationalmap.gov/arcgis/rest/services/USGSImageryOnly/MapServer/export"
    p = dict(bbox=f"{b[0]},{b[1]},{b[2]},{b[3]}", bboxSR=26919, imageSR=26919, size=f"{px},{px}", format="jpg", f="image")
    try:
        r = requests.get(u, params=p, timeout=90, headers={"User-Agent": "desk-research-script"})
        r.raise_for_status()
        return Image.open(io.BytesIO(r.content)).convert("RGB")
    except Exception as e:  # noqa: BLE001
        print("  imagery failed", str(e)[:80], flush=True)
        return Image.new("RGB", (px, px), (80, 80, 80))


stats = []
for row in rows:
    if args and row["id"] not in args:
        continue
    x, y = float(row["x"]), float(row["y"])
    h = size / 2
    b = (x - h, y - h, x + h, y + h)
    pad = 40
    raw = T.read_dem(b, pad)
    if raw is None:
        print(row["id"], "no DEM", flush=True)
        continue
    nanp = float(np.isnan(raw).mean())
    a = T.fill_nan(raw)
    rgb, fl = T.shaded_lrm(a)
    rgb = rgb[pad:-pad, pad:-pad]
    flat = float(fl[pad:-pad, pad:-pad].mean())
    L = Image.fromarray(rgb).resize((1000, 1000), Image.LANCZOS)
    d = ImageDraw.Draw(L)
    k = 1000 / size
    for g in range(0, size + 1, 100):
        d.line([(g * k, 0), (g * k, 8)], fill=(255, 255, 0), width=2)
        d.line([(0, g * k), (8, g * k)], fill=(255, 255, 0), width=2)
    lon, lat = ll(x, y)
    d.rectangle([0, 972, 1000, 1000], fill=(0, 0, 0))
    d.text((6, 976), f"{row['id']} {row['name']} | {row['sheet']} | centre {lat:.5f}, {lon:.5f} | {size} m square, ticks 100 m, north up | lidar 2024", fill=(255, 255, 255), font=font)
    panel = Image.new("RGB", (1500, 1000), (0, 0, 0))
    panel.paste(L, (0, 0))
    panel.paste(old_map(row["sheet"], x, y), (1000, 0))
    panel.paste(imagery(b), (1000, 500))
    panel.save(OUT / f"{row['id']}.jpg", quality=88)
    stats.append(dict(id=row["id"], name=row["name"], lat=round(lat, 5), lon=round(lon, 5), water_frac=round(flat, 3), nodata=round(nanp, 3),
                      zmin=round(float(np.nanmin(raw)), 1), zmax=round(float(np.nanmax(raw)), 1)))
    print(stats[-1], flush=True)
    time.sleep(0.5)
if stats:
    f = OUT / "stats.csv"
    new = not f.exists()
    with open(f, "a", newline="", encoding="utf-8") as fh:
        w = csv.DictWriter(fh, stats[0].keys())
        if new:
            w.writeheader()
        w.writerows(stats)
