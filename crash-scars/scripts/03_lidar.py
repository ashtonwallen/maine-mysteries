"""Hillshade, local relief and closed-depression map from USGS 1 m lidar for a lon/lat box.

Finds the 1 m DEM tiles through the TNM API, keeps the newest project that covers the box,
and reads only the needed window from each cloud-optimised tile.

Run: uv run --with rasterio --with scipy --with pillow --with pyproj --with numpy --with requests --with scikit-image \
         python crash-scars/scripts/03_lidar.py <name> W S E N
Writes out/lidar/<name>_{hs,lrm,dep}.png (+ .pgw world files, UTM 19N), data/<name>_dem.tif,
and out/lidar/<name>_depressions.csv (closed depressions 4-60 m across, deepest first).
"""
import sys, csv
from pathlib import Path
import numpy as np, rasterio, requests
from rasterio.merge import merge
from pyproj import Transformer
from scipy import ndimage as ndi
from skimage.morphology import reconstruction
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / "lidar"; OUT.mkdir(parents=True, exist_ok=True)
(ROOT / "data").mkdir(exist_ok=True)

name = sys.argv[1]; w, s, e, n = map(float, sys.argv[2:6])
r = requests.get("https://tnmaccess.nationalmap.gov/api/v1/products", timeout=60, params={
    "datasets": "Digital Elevation Model (DEM) 1 meter", "bbox": f"{w},{s},{e},{n}", "max": 100})
items = r.json()["items"]
by = {}
for it in items:
    proj = it["downloadURL"].split("/Projects/")[1].split("/")[0]
    by.setdefault(proj, []).append(it)
# Use every project; fuller tiles first (file size is a fair proxy for coverage), so merge()
# takes their values and only fills gaps from the others.
order = sorted(items, key=lambda i: -(i.get("sizeInBytes") or 0))
urls = [i["downloadURL"] for i in order]
print("tiles", [(u.split("/Projects/")[1].split("/")[0], i.get("sizeInBytes")) for u, i in zip(urls, order)])

t = Transformer.from_crs(4326, 26919, always_xy=True)
xs, ys = zip(*[t.transform(a, b) for a in (w, e) for b in (s, n)])
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
srcs = [rasterio.open(u) for u in urls]
dem, tr = merge(srcs, bounds=(x0, y0, x1, y1), res=1.0, nodata=np.nan)
dem = dem[0].astype("float32")
prof = srcs[0].profile.copy(); prof.update(height=dem.shape[0], width=dem.shape[1], transform=tr, count=1,
                                           dtype="float32", nodata=np.nan, driver="GTiff", compress="deflate")
with rasterio.open(ROOT / "data" / f"{name}_dem.tif", "w", **prof) as d: d.write(dem, 1)
nan = np.isnan(dem)
z = np.where(nan, np.nanmedian(dem), dem)

gy, gx = np.gradient(z)
def hs(az, alt=35):
    a, b = np.radians(az), np.radians(alt)
    slope = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
    return np.sin(b) * np.cos(slope) + np.cos(b) * np.sin(slope) * np.cos(a - asp)
h = (hs(315) + hs(45) + hs(135)) / 3
h = np.clip((h - np.percentile(h, 1)) / (np.percentile(h, 99) - np.percentile(h, 1)), 0, 1)
lrm = z - ndi.uniform_filter(z, 25)
l = np.clip((lrm + 0.6) / 1.2, 0, 1)

# Closed depressions: fill sinks by morphological reconstruction, depth = filled - dem.
seed = z.copy(); seed[1:-1, 1:-1] = z.max()
filled = reconstruction(seed, z, method="erosion")
depth = filled - z
depth[nan] = 0
d = np.clip(depth / 1.5, 0, 1)

for tag, arr in (("hs", h), ("lrm", l), ("dep", d)):
    Image.fromarray((arr * 255).astype("uint8")).save(OUT / f"{name}_{tag}.png")
    (OUT / f"{name}_{tag}.pgw").write_text(f"1\n0\n0\n-1\n{tr.c + 0.5}\n{tr.f - 0.5}\n")

lab, nlab = ndi.label(depth > 0.3)
inv = Transformer.from_crs(26919, 4326, always_xy=True)
rows = []
for i, sl in enumerate(ndi.find_objects(lab), 1):
    m = lab[sl] == i
    area = int(m.sum())
    hgt, wid = m.shape
    if not (12 <= area <= 3000) or max(hgt, wid) > 60:
        continue
    dd = depth[sl][m]
    roundness = area / (np.pi * (max(hgt, wid) / 2) ** 2)
    cy, cx = ndi.center_of_mass(m)
    X = tr.c + (sl[1].start + cx + 0.5); Y = tr.f - (sl[0].start + cy + 0.5)
    lon, lat = inv.transform(X, Y)
    rows.append(dict(lat=round(lat, 6), lon=round(lon, 6), px=int(sl[1].start + cx), py=int(sl[0].start + cy),
                     area_m2=area, span_m=max(hgt, wid), max_depth_m=round(float(dd.max()), 2),
                     mean_depth_m=round(float(dd.mean()), 2), roundness=round(float(roundness), 2)))
rows.sort(key=lambda r: -r["max_depth_m"])
with open(OUT / f"{name}_depressions.csv", "w", newline="") as f:
    wr = csv.DictWriter(f, fieldnames=list(rows[0]) if rows else ["lat"]); wr.writeheader(); wr.writerows(rows)
print(name, dem.shape, "origin", tr.c, tr.f, "nodata %.1f%%" % (100 * nan.mean()), "depressions", len(rows))
