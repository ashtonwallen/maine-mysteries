"""DEM window reader and terrain images. Copied and trimmed from MaineMysteries/arnold-1775/scripts/terrain.py.

Reads only the needed window of the USGS 3DEP 1 m DEM tiles (ME_WesternMtns_B24, flown 2024) from the public S3 bucket.
One process, no threads. Keep windows <= ~3 km x 3 km at 1 m.
"""
import math
import os

import numpy as np
import rasterio
from PIL import Image
from rasterio.merge import merge
from scipy import ndimage as ndi

os.environ.setdefault("GDAL_DISABLE_READDIR_ON_OPEN", "EMPTY_DIR")
os.environ.setdefault("CPL_VSIL_CURL_ALLOWED_EXTENSIONS", ".tif")
os.environ.setdefault("GDAL_NUM_THREADS", "1")
os.environ.setdefault("GDAL_HTTP_MAX_RETRY", "3")
os.environ.setdefault("GDAL_HTTP_RETRY_DELAY", "2")

PROJ = os.environ.get("LIDAR_PROJ", "ME_WesternMtns_B24")  # set LIDAR_PROJ=ME_Western_ME_LiDAR_2016_B16 for the 2016 flight
URL = "/vsicurl/https://prd-tnm.s3.amazonaws.com/StagedProducts/Elevation/1m/Projects/{p}/TIFF/USGS_1M_19_x{x}y{y}_{p}.tif"
Image.MAX_IMAGE_PIXELS = None
_open = {}


def _src(tx, ty):
    k = (tx, ty)
    if k not in _open:
        try:
            _open[k] = rasterio.open(URL.format(p=PROJ, x=tx, y=ty))
        except Exception as e:  # noqa: BLE001
            print("  missing tile", tx, ty, str(e)[:60], flush=True)
            _open[k] = None
    return _open[k]


def read_dem(b, pad=0):
    """b = (xmin, ymin, xmax, ymax) UTM 19N. float32 array, nan = nodata."""
    pb = (b[0] - pad, b[1] - pad, b[2] + pad, b[3] + pad)
    srcs = []
    for tx in range(int(pb[0] // 10000), int(pb[2] // 10000) + 1):
        for ty in range(math.ceil(pb[1] / 10000), math.ceil(pb[3] / 10000) + 1):
            s = _src(tx, ty)
            if s is not None:
                srcs.append(s)
    if not srcs:
        return None
    arr, _ = merge(srcs, bounds=pb, res=1.0, nodata=-999999.0)
    a = arr[0].astype("float32")
    a[(a <= -99999) | ~np.isfinite(a)] = np.nan
    return a


def fill_nan(a):
    if not np.isnan(a).any():
        return a
    idx = ndi.distance_transform_edt(np.isnan(a), return_distances=False, return_indices=True)
    return a[tuple(idx)]


def hillshade_md(a, cell=1.0, z=3.0, alt=35.0):
    gy, gx = np.gradient(a * z, cell)
    slope = np.arctan(np.hypot(gx, gy))
    aspect = np.arctan2(gy, -gx)
    out = np.zeros_like(a)
    azs = np.arange(0, 360, 45)
    for az in azs:
        azr = np.radians(360.0 - az + 90.0)
        out += np.clip(np.sin(np.radians(alt)) * np.cos(slope) + np.cos(np.radians(alt)) * np.sin(slope) * np.cos(azr - aspect), 0, 1)
    return out / len(azs)


def lrm(a, sigma=6.0):
    return a - ndi.gaussian_filter(a, sigma, mode="nearest")


def flat_mask(a):
    gy, gx = np.gradient(a)
    return ndi.binary_opening(np.hypot(gx, gy) < 1e-5, iterations=2)


def shaded_lrm(a, lim=0.4):
    """RGB: multi-direction hillshade tinted by local relief (red = high, blue = low), water grey-blue."""
    hs = hillshade_md(a)
    fl = flat_mask(a)
    lo, hi = np.percentile(hs[~fl] if (~fl).any() else hs, [0.5, 99.5])
    g = np.clip((hs - lo) / (hi - lo + 1e-9), 0, 1)
    t = np.clip(lrm(a) / lim, -1, 1)
    r = g * np.where(t > 0, 1.0, 1 + 0.55 * t)
    gr = g * (1 - 0.45 * np.abs(t))
    bl = g * np.where(t < 0, 1.0, 1 - 0.55 * t)
    rgb = (np.dstack([r, gr, bl]) * 255).astype("uint8")
    rgb[fl] = (140, 165, 195)
    return rgb, fl
