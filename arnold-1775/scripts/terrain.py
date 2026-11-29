"""DEM window reader and terrain images. Adapted from private-project scripts 05/21/25.

Reads only the needed window of the USGS 3DEP 1 m DEM tiles from the public S3 bucket (cloud-optimised GeoTIFF).
One process, no threads. Windows should stay <= ~4 km x 4 km at 1 m.
"""
import math
import os
from pathlib import Path

import numpy as np
import rasterio
from PIL import Image
from rasterio.merge import merge
from scipy import ndimage as ndi

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif")
os.environ.setdefault("GDAL_NUM_THREADS", "1")

ROOT = Path(__file__).resolve().parents[1]
EPOCHS = {"2024": "ME_WesternMtns_B24", "2016": "ME_Western_ME_LiDAR_2016_B16"}
URL = "/vsicurl/https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/1m/Projects/{p}/TIFF/USGS_1M_19_x{x}y{y}_{p}.tif"
Image.MAX_IMAGE_PIXELS = None


def read_dem(b, res=1.0, epoch="2024", pad=0):
    """b = (xmin, ymin, xmax, ymax) UTM 19N. Returns float32 array (nan = nodata) covering b padded by `pad` metres."""
    p = EPOCHS[epoch]
    pb = (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)
    srcs = []
    for tx in range(int(pb[0] // 10000), int(pb[2] // 10000) + 1):
        for ty in range(math.ceil(pb[1] / 10000), math.ceil(pb[3] / 10000) + 1):
            try:
                srcs.append(rasterio.open(URL.format(p=p, x=tx, y=ty)))
            except Exception as e:  # noqa: BLE001
                print("  missing tile", tx, ty, p, str(e)[:60], flush=True)
    arr, _ = merge(srcs, bounds=pb, res=res, nodata=-999999.0)
    for s in srcs:
        s.close()
    a = arr[0].astype("float32")
    a[(a <= -99999) | ~np.isfinite(a)] = np.nan
    return a


def fill_nan(a):
    if not np.isnan(a).any():
        return a
    idx = ndi.distance_transform_edt(np.isnan(a), return_distances=False, return_indices=True)
    return a[tuple(idx)]


def hillshade_md(a, cell=1.0, z=2.0, alt=35.0):
    gy, gx = np.gradient(a * z, cell)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(gy, -gx)
    out = np.zeros_like(a)
    azs = np.arange(0, 360, 45)
    for az in azs:
        azr = np.radians(360.0 - az + 90.0)
        out += np.clip(np.sin(np.radians(alt)) * np.cos(slope) + np.cos(np.radians(alt)) * np.sin(slope) * np.cos(azr - aspect), 0, 1)
    return out / len(azs)


def slope_deg(a, cell=1.0):
    gy, gx = np.gradient(a, cell)
    return np.degrees(np.arctan(np.hypot(gx, gy)))


def lrm(a, sigma=8.0):
    return a - ndi.gaussian_filter(a, sigma, mode="nearest")


def flat_mask(a, cell=1.0):
    """hydro-flattened water: exactly level cells."""
    gy, gx = np.gradient(a, cell)
    return ndi.binary_opening(np.hypot(gx, gy) < 1e-5, iterations=2)


def gray(v, lo, hi, invert=False):
    g = np.clip((v - lo) / (hi - lo), 0, 1)
    if invert:
        g = 1 - g
    g = (g * 255).astype("uint8")
    return np.dstack([g, g, g])


def diverging(v, lim):
    t = np.clip(v / lim, -1, 1)
    r = np.where(t > 0, 255, 255 * (1 + t)).astype("uint8")
    bl = np.where(t < 0, 255, 255 * (1 - t)).astype("uint8")
    g = (255 * (1 - np.abs(t))).astype("uint8")
    return np.dstack([r, g, bl])


def save_png(img, path, b, px):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    Image.fromarray(img).save(path, optimize=True)
    path.with_suffix(".pgw").write_text(f"{px}\n0.0\n0.0\n{-px}\n{b[0] + px / 2}\n{b[3] - px / 2}\n")


def products(name, b, res=1.0, epoch="2024", outdir=None, lrm_sigma_m=8.0, lrm_lim=0.5, keep_dem=True):
    """Write <name>_<epoch>_hs.png, _lrm.png, _slope.png (+pgw) and optionally _dem.npy. Returns stats dict."""
    outdir = Path(outdir or ROOT / "out" / "terrain")
    outdir.mkdir(parents=True, exist_ok=True)
    pad = int(round(60 / res)) * res
    raw = read_dem(b, res, epoch, pad)
    k = int(round(pad / res))
    nan = np.isnan(raw)
    a = fill_nan(raw)
    c = lambda v: v[k:-k, k:-k]  # noqa: E731
    hs = c(hillshade_md(a, res)); sl = c(slope_deg(a, res)); lr = c(lrm(a, lrm_sigma_m / res)); fl = c(flat_mask(a, res))
    lo, hi = np.percentile(hs[~fl] if (~fl).any() else hs, [0.5, 99.5])
    g = gray(hs, lo, hi); g[fl] = (150, 170, 195); g[c(nan)] = (60, 60, 60)
    save_png(g, outdir / f"{name}_{epoch}_hs.png", b, res)
    rgb = diverging(lr, lrm_lim); rgb[fl] = (170, 180, 190); rgb[c(nan)] = (60, 60, 60)
    save_png(rgb, outdir / f"{name}_{epoch}_lrm.png", b, res)
    s = gray(sl, 0, 25, invert=True); s[fl] = (150, 170, 195)
    save_png(s, outdir / f"{name}_{epoch}_slope.png", b, res)
    if keep_dem:
        np.save(outdir / f"{name}_{epoch}_dem.npy", c(raw).astype("float32"))
    cr = c(raw)
    # water levels: most common exactly-flat elevations
    vals, cnt = np.unique(np.round(c(a)[fl], 2), return_counts=True)
    top = sorted(zip(cnt, vals), reverse=True)[:6]
    st = dict(shape=cr.shape, zmin=float(np.nanmin(cr)), zmax=float(np.nanmax(cr)), nodata_pct=float(100 * nan.mean()),
              flat_levels=[(float(v), int(n)) for n, v in top])
    print(name, epoch, st, flush=True)
    return st
