"""Shared helpers (EPSG:26919, NAD83 / UTM 19N, metres)."""
from pathlib import Path

from pyproj import Transformer

ROOT = Path(__file__).resolve().parents[1]
CRS = "EPSG:26919"
_tf = Transformer.from_crs(4326, 26919, always_xy=True)
_inv = Transformer.from_crs(26919, 4326, always_xy=True)


def utm(lon, lat):
    return _tf.transform(lon, lat)


def ll(x, y):
    return _inv.transform(x, y)
