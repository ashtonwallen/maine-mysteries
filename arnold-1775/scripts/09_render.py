"""Re-render saved DEM windows (out/terrain/<name>_<epoch>_dem.npy) into easier-to-read images:
  <name>_<epoch>_shade.png : NW-lit hillshade (z x4) multiplied by a slope shade, stretched for gentle ground
  <name>_<epoch>_lrm5.png  : local relief, sigma 5 m, +/-0.3 m (red high, blue low), water grey
  <name>_<epoch>_drown.png : shade with the pre-1950 ground now lost marked: flat lake = blue, land below full pool (349.3 m) = light blue
Run: uv run --with scipy --with pillow --with numpy scripts/09_render.py <name> [epoch]
"""
import sys
from pathlib import Path

import numpy as np
from scipy import ndimage as ndi

sys.path.insert(0, str(Path(__file__).parent))
import terrain as T  # noqa: E402

name = sys.argv[1]; ep = sys.argv[2] if len(sys.argv) > 2 else "2024"
d = T.ROOT / "out" / "terrain"
a = np.load(d / f"{name}_{ep}_dem.npy")
v = [float(x) for x in (d / f"{name}_{ep}_hs.pgw").read_text().split()]
px = v[0]
b = (v[4] - px / 2, v[5] + px / 2 - a.shape[0] * px, v[4] - px / 2 + a.shape[1] * px, v[5] + px / 2)
a = T.fill_nan(a)
fl = T.flat_mask(a, px)
gy, gx = np.gradient(a * 4.0, px)
slope = np.arctan(np.hypot(gx, gy)); aspect = np.arctan2(gy, -gx)
az = np.radians(360 - 315 + 90); alt = np.radians(45)
hs = np.clip(np.sin(alt) * np.cos(slope) + np.cos(alt) * np.sin(slope) * np.cos(az - aspect), 0, 1)
sl = T.slope_deg(a, px)
shade = np.clip(hs / np.sin(alt), 0, 1.4) / 1.4 * np.clip(1 - sl / 60, 0.3, 1)
lo, hi = np.percentile(shade[~fl], [1, 99.7])
g = T.gray(shade, lo, hi)
img = g.copy(); img[fl] = (120, 150, 190)
T.save_png(img, d / f"{name}_{ep}_shade.png", b, px)
lr = a - ndi.gaussian_filter(a, 5 / px, mode="nearest")
rgb = T.diverging(lr, 0.3); rgb[fl] = (170, 180, 190)
T.save_png(rgb, d / f"{name}_{ep}_lrm5.png", b, px)
dr = g.copy()
low = (a < 349.3) & ~fl
dr[low] = (0.5 * dr[low] + 0.5 * np.array([120, 200, 255])).astype("uint8")
dr[fl & (a < 349.3)] = (90, 120, 180)
dr[fl & (a >= 349.3)] = (150, 170, 195)
T.save_png(dr, d / f"{name}_{ep}_drown.png", b, px)
print("ok", name, ep, "lake cells", int((fl & (a < 349.3)).sum()), "exposed below full pool", int(low.sum()))
