"""Warp a window of each historical USGS topo GeoTIFF (sources/topo) to UTM 19N NAD83 and save PNG + PGW.

  uv run --with rasterio --with pillow --with numpy --with pyproj scripts/04_topo.py <name> <xmin> <ymin> <xmax> <ymax> <m_per_px> [filter]
Output: out/topo/<name>_<sheet>.png. NAD27 sheets are moved to NAD83 by GDAL's datum transform (about 40 m here).
"""
import sys
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image
from rasterio.transform import from_origin
from rasterio.warp import Resampling, reproject

ROOT = Path(__file__).resolve().parents[1]
name = sys.argv[1]
b = [float(v) for v in sys.argv[2:6]]
px = float(sys.argv[6])
flt = sys.argv[7] if len(sys.argv) > 7 else ""
W = int(round((b[2] - b[0]) / px)); H = int(round((b[3] - b[1]) / px))
dst_tr = from_origin(b[0], b[3], px, px)
out = ROOT / "out" / "topo"
out.mkdir(parents=True, exist_ok=True)
for f in sorted((ROOT / "sources" / "topo").glob("*.tif")):
    if flt and flt not in f.name:
        continue
    with rasterio.open(f) as src:
        n = min(src.count, 3)
        dst = np.full((n, H, W), 255, "uint8")
        if src.count == 1 and src.colormaps and 1 in src.colormaps or (src.count == 1 and src.colorinterp[0].name == "palette"):
            cm = src.colormap(1)
            lut = np.array([cm.get(i, (255, 255, 255, 255))[:3] for i in range(256)], "uint8")
            idx = np.zeros((H, W), "uint8")
            reproject(rasterio.band(src, 1), idx, dst_transform=dst_tr, dst_crs="EPSG:26919", resampling=Resampling.nearest, dst_nodata=0)
            img = lut[idx]
        else:
            for i in range(n):
                reproject(rasterio.band(src, i + 1), dst[i], dst_transform=dst_tr, dst_crs="EPSG:26919", resampling=Resampling.bilinear)
            img = np.moveaxis(dst, 0, 2) if n == 3 else np.dstack([dst[0]] * 3)
    if img.std() < 2:
        print("skip (blank)", f.name)
        continue
    p = out / f"{name}_{f.stem.replace('_geo', '')}.png"
    Image.fromarray(img).save(p)
    p.with_suffix(".pgw").write_text(f"{px}\n0.0\n0.0\n{-px}\n{b[0] + px / 2}\n{b[3] - px / 2}\n")
    print("ok", p, img.shape)
