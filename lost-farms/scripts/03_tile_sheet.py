"""Warp a historical sheet to UTM 19N (4 m) and cut it into gridded crops for reading.

  uv run --with rasterio --with pillow --with pyproj --with numpy scripts/03_tile_sheet.py <sheet key> <w> <s> <e> <n> [tile_km]
Writes sources/topo_utm/<key>.tif (UTM, clipped to the quad) and out/tiles/<key>/r<row>c<col>.png with a 1 km UTM grid.
Grid labels are UTM km (easting 3 digits, northing 4 digits).
"""
import sys
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image, ImageDraw, ImageFont
from rasterio.transform import from_origin
from rasterio.warp import Resampling, reproject

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, utm  # noqa: E402

key = sys.argv[1]
w, s, e, n = [float(v) for v in sys.argv[2:6]]
tile_km = float(sys.argv[6]) if len(sys.argv) > 6 else 6.0
RES = 4.0
src_path = next((ROOT / "sources" / "topo").glob(f"*{key}*_geo.tif"))
xs, ys = zip(*[utm(a, b) for a in (w, e) for b in (s, n)])
x0, x1 = np.floor(min(xs) / 100) * 100 - 200, np.ceil(max(xs) / 100) * 100 + 200
y0, y1 = np.floor(min(ys) / 100) * 100 - 200, np.ceil(max(ys) / 100) * 100 + 200
W, H = int((x1 - x0) / RES), int((y1 - y0) / RES)
tr = from_origin(x0, y1, RES, RES)
dst = np.zeros((3, H, W), dtype="uint8")
with rasterio.open(src_path) as src:
    for i in range(3):
        reproject(rasterio.band(src, i + 1), dst[i], dst_transform=tr, dst_crs="EPSG:26919", resampling=Resampling.bilinear, num_threads=1)
utm_dir = ROOT / "sources" / "topo_utm"
utm_dir.mkdir(exist_ok=True)
with rasterio.open(utm_dir / f"{key}.tif", "w", driver="GTiff", width=W, height=H, count=3, dtype="uint8", crs="EPSG:26919",
                   transform=tr, compress="jpeg", photometric="ycbcr", tiled=True) as d:
    d.write(dst)
img = Image.fromarray(np.moveaxis(dst, 0, -1))
out = ROOT / "out" / "tiles" / key
out.mkdir(parents=True, exist_ok=True)
try:
    font = ImageFont.truetype("arial.ttf", 20)
except Exception:  # noqa: BLE001
    font = ImageFont.load_default()
tp = int(tile_km * 1000 / RES)
ov = 100  # px overlap
r = 0
ty = 0
while ty < H - ov:
    c = 0
    tx = 0
    while tx < W - ov:
        box = (tx, ty, min(tx + tp + ov, W), min(ty + tp + ov, H))
        im = img.crop(box).convert("RGB")
        d = ImageDraw.Draw(im)
        gx0, gy1 = x0 + tx * RES, y1 - ty * RES
        gx = np.ceil(gx0 / 1000) * 1000
        while gx < gx0 + im.width * RES:
            u = (gx - gx0) / RES
            d.line([(u, 0), (u, im.height)], fill=(255, 0, 255), width=1)
            d.text((u + 3, 2), f"{int(gx / 1000)}", fill=(200, 0, 200), font=font)
            d.text((u + 3, im.height - 24), f"{int(gx / 1000)}", fill=(200, 0, 200), font=font)
            gx += 1000
        gy = np.floor(gy1 / 1000) * 1000
        while gy > gy1 - im.height * RES:
            v = (gy1 - gy) / RES
            d.line([(0, v), (im.width, v)], fill=(255, 0, 255), width=1)
            d.text((2, v + 2), f"{int(gy / 1000)}", fill=(200, 0, 200), font=font)
            d.text((im.width - 50, v + 2), f"{int(gy / 1000)}", fill=(200, 0, 200), font=font)
            gy -= 1000
        im.save(out / f"r{r}c{c}.jpg", quality=88)
        c += 1
        tx += tp
    r += 1
    ty += tp
print(key, "UTM box", x0, y0, x1, y1, "tiles", r, "x", c, "tile px", tp + ov)
