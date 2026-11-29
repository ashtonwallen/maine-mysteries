"""Zoomed lidar crop (and matching old-map crop) for one spot, with optional numbered markers.

  uv run --with rasterio --with scipy --with pillow --with pyproj --with numpy scripts/05_zoom.py <name> <x> <y> <size_m> <sheet key|-> [x,y,label ...] [--out dir] [--lim 0.4]
Writes <dir>/<name>_lidar.png (hillshade tinted by local relief; 50 m grid with UTM labels) and <dir>/<name>_map.png.
Default dir is out/zoom (working views). Use --out out for the final annotated crops. Markers are UTM x,y,label.
"""
import sys
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image, ImageDraw, ImageFont
from rasterio.windows import from_bounds

sys.path.insert(0, str(Path(__file__).parent))
import terrain as T  # noqa: E402
from common import ROOT, ll  # noqa: E402

a = sys.argv[1:]
outdir = ROOT / "out" / "zoom"
lim = 0.4
if "--out" in a:
    i = a.index("--out"); outdir = ROOT / a[i + 1]; del a[i:i + 2]
if "--lim" in a:
    i = a.index("--lim"); lim = float(a[i + 1]); del a[i:i + 2]
name, x, y, size, sheet = a[0], float(a[1]), float(a[2]), float(a[3]), a[4]
marks = [m.split(",", 2) for m in a[5:]]
outdir.mkdir(parents=True, exist_ok=True)
h = size / 2
b = (x - h, y - h, x + h, y + h)
pad = 40
raw = T.read_dem(b, pad)
rgb, fl = T.shaded_lrm(T.fill_nan(raw), lim)
rgb = rgb[pad:-pad, pad:-pad]
k = max(1, round(1400 / size))
im = Image.fromarray(rgb).resize((int(size * k), int(size * k)), Image.LANCZOS)
d = ImageDraw.Draw(im)
try:
    font = ImageFont.truetype("arial.ttf", 16)
    fb = ImageFont.truetype("arialbd.ttf", 20)
except Exception:  # noqa: BLE001
    font = fb = ImageFont.load_default()
step = 50 if size <= 600 else 100
gx = np.ceil(b[0] / step) * step
while gx < b[2]:
    u = (gx - b[0]) * k
    d.line([(u, 0), (u, 10)], fill=(0, 0, 0), width=2)
    d.text((u + 3, 2), f"{int(gx)}", fill=(0, 0, 0), font=font)
    gx += step
gy = np.floor(b[3] / step) * step
while gy > b[1]:
    v = (b[3] - gy) * k
    d.line([(0, v), (10, v)], fill=(0, 0, 0), width=2)
    d.text((12, v - 9), f"{int(gy)}", fill=(0, 0, 0), font=font)
    gy -= step
legend = []
for mx, my, lab in marks:
    mx, my = float(mx), float(my)
    u, v = (mx - b[0]) * k, (b[3] - my) * k
    r = 9 * k if k <= 3 else 30
    n = len(legend) + 1
    d.ellipse([u - r, v - r, u + r, v + r], outline=(255, 255, 0), width=3)
    d.text((u + r + 3, v - r - 4), str(n), fill=(255, 255, 0), font=fb, stroke_width=2, stroke_fill=(0, 0, 0))
    lon, lat = ll(mx, my)
    legend.append(f"{n}  {lab}  {lat:.5f}, {lon:.5f}")
lon, lat = ll(x, y)
yr = "2016" if "2016" in T.PROJ else "2024"
foot = [f"{name}: {yr} USGS 1 m lidar, hillshade tinted by local relief (red high, blue low). {int(size)} m square, north up, centre {lat:.5f}, {lon:.5f}. Not visited."] + legend
fh = 24 * len(foot) + 8
canvas = Image.new("RGB", (im.width, im.height + fh), (0, 0, 0))
canvas.paste(im, (0, 0))
dc = ImageDraw.Draw(canvas)
for i, t in enumerate(foot):
    dc.text((6, im.height + 4 + 24 * i), t, fill=(255, 255, 255), font=font)
# scale bar
dc.line([(im.width - 20 - 100 * k, im.height - 20), (im.width - 20, im.height - 20)], fill=(0, 0, 0), width=5)
dc.text((im.width - 20 - 100 * k, im.height - 44), "100 m", fill=(0, 0, 0), font=fb)
canvas.save(outdir / f"{name}_lidar.png")
print(outdir / f"{name}_lidar.png", canvas.size, "centre", round(lat, 5), round(lon, 5))
if sheet != "-":
    p = next((ROOT / "sources" / "topo_utm").glob(f"*{sheet}*.tif"))
    hm = max(600, size)
    with rasterio.open(p) as s:
        w = from_bounds(x - hm, y - hm, x + hm, y + hm, s.transform)
        arr = s.read(window=w, boundless=True, fill_value=255)
    m = Image.fromarray(np.moveaxis(arr, 0, -1)).resize((1000, 1000), Image.LANCZOS)
    dm = ImageDraw.Draw(m)
    c, r = 500, 1000 * h / (2 * hm)
    dm.rectangle([c - r, c - r, c + r, c + r], outline=(255, 0, 255), width=3)
    dm.rectangle([0, 972, 1000, 1000], fill=(0, 0, 0))
    dm.text((6, 976), f"{name}: USGS {p.stem.replace('_', ' ')}, {int(2 * hm)} m square; box = lidar crop", fill=(255, 255, 255), font=font)
    m.save(outdir / f"{name}_map.png")
