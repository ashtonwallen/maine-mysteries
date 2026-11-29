"""Coarse (5 m) hillshade of the whole Great Carrying Place, Kennebec to Dead River, for both lidar epochs.
Also prints the hydro-flattened water levels (to see how far Flagstaff Lake was drawn down at flight time).
Run: uv run --with rasterio --with scipy --with pillow --with numpy --with pyproj scripts/02_overview.py [epoch]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import terrain as T  # noqa: E402
from common import ll_box  # noqa: E402

B = ll_box(-70.235, 45.125, -69.905, 45.275)
print("bounds", B)
for ep in (sys.argv[1:] or ["2024", "2016"]):
    T.products("overview5m", B, res=5.0, epoch=ep, outdir=T.ROOT / "out" / "overview", lrm_sigma_m=40, lrm_lim=2.0, keep_dem=True)
