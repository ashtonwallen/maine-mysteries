"""1 m lidar terrain images for the named windows (UTM 19N boxes). One window at a time, single process.
Run: uv run --with rasterio --with scipy --with pillow --with numpy --with pyproj scripts/07_windows.py <name> [epoch]
"""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import terrain as T  # noqa: E402

WIN = {
    # fourth portage, dry part: West Carry Pond west shore, the gap, down to the Flagstaff Lake shore
    "p4_gap": (407600, 5001400, 412000, 5004200),
    # third portage: Middle Carry Pond and Sandy Stream to West Carry Pond (Arnold Point and the north-east cove)
    "p3_mid": (413000, 5001600, 417300, 5004400),
    # Flagstaff shore where the fourth portage goes under water (for the 2016 epoch too)
    "p4_shore": (407600, 5002000, 409400, 5003800),
    # whole fourth portage incl. the drowned Dead River / Bog Brook ground (run with res 2)
    "p4_all": (405800, 5001400, 412200, 5004600),
}
name = sys.argv[1]
ep = sys.argv[2] if len(sys.argv) > 2 else "2024"
res = float(sys.argv[3]) if len(sys.argv) > 3 else 1.0
T.products(name, WIN[name], res=res, epoch=ep, outdir=T.ROOT / "out" / "terrain")
