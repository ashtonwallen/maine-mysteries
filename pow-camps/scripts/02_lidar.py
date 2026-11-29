"""Hillshade + local relief from USGS 1 m lidar (2024 Western Mountains) for a lon/lat box.

Run: uv run --with rasterio --with scipy --with pillow --with pyproj --with numpy python pow-camps/scripts/02_lidar.py <name> W S E N
Writes out/lidar/<name>_hs.png, <name>_lrm.png (+ .pgw world files, UTM 19N) and data/<name>_dem.tif.
"""
import sys
from pathlib import Path
import numpy as np, rasterio
from rasterio.merge import merge
from pyproj import Transformer
from scipy import ndimage as ndi
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / "lidar"; OUT.mkdir(parents=True, exist_ok=True)
URL = "https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/1m/Projects/{p}/TIFF/USGS_1M_19_x{x}y{y}_{p}.tif"
PROJ = "ME_WesternMtns_B24"

name = sys.argv[1]; w, s, e, n = map(float, sys.argv[2:6])
t = Transformer.from_crs(4326, 26919, always_xy=True)
xs, ys = zip(*[t.transform(a, b) for a in (w, e) for b in (s, n)])
x0, x1, y0, y1 = min(xs), max(xs), min(ys), max(ys)
tiles = {(int(x // 10000), int(y // 10000) + 1) for x in (x0, x1) for y in (y0, y1)}
srcs = [rasterio.open(URL.format(p=PROJ, x=tx, y=ty)) for tx, ty in sorted(tiles)]
dem, tr = merge(srcs, bounds=(x0, y0, x1, y1), res=1.0, nodata=np.nan)
dem = dem[0].astype("float32")
prof = srcs[0].profile.copy(); prof.update(height=dem.shape[0], width=dem.shape[1], transform=tr, count=1, dtype="float32", nodata=np.nan, driver="GTiff")
(ROOT / "data").mkdir(exist_ok=True)
with rasterio.open(ROOT / "data" / f"{name}_dem.tif", "w", **prof) as d: d.write(dem, 1)
z = np.where(np.isnan(dem), np.nanmedian(dem), dem)
gy, gx = np.gradient(z)
def hs(az, alt=35):
    a, b = np.radians(az), np.radians(alt)
    slope = np.arctan(np.hypot(gx, gy)); asp = np.arctan2(-gx, gy)
    return np.sin(b) * np.cos(slope) + np.cos(b) * np.sin(slope) * np.cos(a - asp)
h = (hs(315) + hs(45) + hs(135)) / 3
h = np.clip((h - np.percentile(h, 1)) / (np.percentile(h, 99) - np.percentile(h, 1)), 0, 1)
lrm = z - ndi.uniform_filter(z, 25)
l = np.clip((lrm + 0.8) / 1.6, 0, 1)
for tag, arr in (("hs", h), ("lrm", l)):
    Image.fromarray((arr * 255).astype("uint8")).save(OUT / f"{name}_{tag}.png")
    (OUT / f"{name}_{tag}.pgw").write_text(f"1\n0\n0\n-1\n{tr.c + 0.5}\n{tr.f - 0.5}\n")
print(name, dem.shape, "origin", tr.c, tr.f)
