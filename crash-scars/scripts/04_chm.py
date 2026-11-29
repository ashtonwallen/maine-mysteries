"""Canopy height model (1 m) from a USGS lidar point cloud tile, clipped to a box around a point.

Run: uv run --with "laspy[lazrs]" --with numpy --with scipy --with pillow --with pyproj \
         python crash-scars/scripts/04_chm.py <laz> <name> <lat> <lon> [half_width_m]
Writes out/lidar/<name>_chm.png (0-20 m, white = tall), <name>_chm.npy and prints height stats
in rings around the point.
"""
import sys
from pathlib import Path
import numpy as np, laspy
from pyproj import Transformer
from scipy import ndimage as ndi
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
laz, name, lat, lon = sys.argv[1], sys.argv[2], float(sys.argv[3]), float(sys.argv[4])
hw = float(sys.argv[5]) if len(sys.argv) > 5 else 600
f = laspy.read(laz)
crs = f.header.parse_crs()
print("crs", crs.to_epsg() if crs else None, "points", len(f.points))
t = Transformer.from_crs(4326, crs if crs else 26919, always_xy=True)
cx, cy = t.transform(lon, lat)
x, y, z = np.asarray(f.x), np.asarray(f.y), np.asarray(f.z)
cls, rn = np.asarray(f.classification), np.asarray(f.return_number)
m = (abs(x - cx) < hw) & (abs(y - cy) < hw) & (cls != 7) & (cls != 18)
x, y, z, cls, rn = x[m], y[m], z[m], cls[m], rn[m]
n = int(2 * hw)
ix = np.clip(((x - (cx - hw))).astype(int), 0, n - 1)
iy = np.clip((((cy + hw) - y)).astype(int), 0, n - 1)
dsm = np.full((n, n), -np.inf); np.maximum.at(dsm, (iy, ix), z)
g = cls == 2
dtm = np.full((n, n), np.inf); np.minimum.at(dtm, (iy[g], ix[g]), z[g])
# fill ground gaps with nearest ground cell
miss = ~np.isfinite(dtm)
if miss.any():
    idx = ndi.distance_transform_edt(miss, return_distances=False, return_indices=True)
    dtm = dtm[tuple(idx)]
dsm[~np.isfinite(dsm)] = dtm[~np.isfinite(dsm)]
chm = np.clip(dsm - dtm, 0, 40)
chm = ndi.maximum_filter(chm, 3)  # close small gaps between returns
np.save(ROOT / "out" / "lidar" / f"{name}_chm.npy", chm.astype("float32"))
Image.fromarray((np.clip(chm / 20, 0, 1) * 255).astype("uint8")).save(ROOT / "out" / "lidar" / f"{name}_chm.png")
yy, xx = np.mgrid[0:n, 0:n]; r = np.hypot(xx - hw, yy - hw)
for a, b in [(0, 50), (50, 100), (100, 200), (200, 400), (400, 600)]:
    s = chm[(r >= a) & (r < b)]
    print(f"ring {a}-{b} m: median {np.median(s):.1f} m, p90 {np.percentile(s, 90):.1f} m, share<3m {np.mean(s < 3):.2f}")
