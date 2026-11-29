"""Compare Lt. Church's 1775 compass courses and distances (from Arnold's journal) with candidate lines on the ground.

Magnetic declination Oct 1775 at 45.19 N 70.05 W: 10.95 deg W (NOAA NCEI calculator, gufm1 model).
Grid convergence of UTM 19N here is about -0.76 deg. So grid azimuth = magnetic azimuth - 10.95 + 0.76.
Prints a markdown table and the candidate list with lat/lon. Writes notes/02_fit_table.md.
Run: uv run --with pyproj scripts/10_fit.py
"""
import json
import math
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, ll  # noqa: E402

DECL, CONV = -10.95, -0.76
MILE, ROD = 1609.344, 5.0292


def grid_az_from_mag(mag_az):
    return mag_az + DECL - CONV


def az_len(a, b):
    dx, dy = b[0] - a[0], b[1] - a[1]
    return (math.degrees(math.atan2(dx, dy)) % 360, math.hypot(dx, dy))


def wn(az):
    """azimuth -> 'W x N' style"""
    d = az - 270
    return f"W {abs(d):.1f} {'N' if d >= 0 else 'S'}"


C = {p["id"]: (p["x"], p["y"]) for p in json.loads((Path(__file__).parent / "candidates.json").read_text())["points"]}
KEN = (422700, 5001700)      # mouth of Carrying Place Stream (now under Wyman Lake), from OSM stream end
EC_PUT = (418290, 5002909)   # East Carry Pond put-in (west end of OSM 'Arnold Trail')
legs = [
    ("Portage 1 Kennebec - East Carry", 297, 3.25 * MILE, [("stream mouth to OSM trail end at pond", KEN, EC_PUT)]),
    ("Portage 3 Middle - West Carry", 280, 1.375 * MILE, [("creek-arm head to Arnold Pt cove (AT, pt 10)", C["9"], C["10"]),
                                                             ("creek-arm head to bog shore (pt 11)", C["9"], C["11"]),
                                                             ("creek-arm head to north base of Arnold Pt", C["9"], (413750, 5002250))]),
    ("Pond 3 crossing (Church 'W by N')", 281.25, None, [("Arnold Pt cove (10) to W. Carry landing (1)", C["10"], C["1"]),
                                                          ("bog shore (11) to W. Carry landing (1)", C["11"], C["1"])]),
    ("Portage 4 West Carry - Bog Brook", 290, 2.75 * MILE + 60 * ROD, [("landing (1) to Bog Brook W1 (5)", C["1"], C["5"]),
                                                                        ("landing (1) to alt. W2 (6)", C["1"], C["6"])]),
]
out = ["| Leg | Church (magnetic) | = grid course | Church distance | Candidate line | Grid course | Straight length | Course misfit | Straight / Church |",
       "|---|---|---|---|---|---|---|---|---|"]
for name, mag, dist, cands in legs:
    g = grid_az_from_mag(mag)
    for label, a, b in cands:
        az, L = az_len(a, b)
        out.append(f"| {name} | {wn(mag)} | {wn(g)} | {'%.2f km' % (dist / 1000) if dist else '-'} | {label} | {wn(az)} | {L / 1000:.2f} km | {az - g:+.1f} deg | {'%.2f' % (L / dist) if dist else '-'} |")
out.append("")
out.append("| # | What | UTM 19N E, N | Lat, Lon (NAD83) | Confidence |")
out.append("|---|---|---|---|---|")
for p in json.loads((Path(__file__).parent / "candidates.json").read_text())["points"]:
    lon, lat = ll(p["x"], p["y"])
    out.append(f"| {p['id']} | {p['what']} | {p['x']}, {p['y']} | {lat:.5f}, {lon:.5f} | {p['conf']} |")
txt = "\n".join(out)
print(txt)
(ROOT / "notes" / "02_fit_table.md").write_text(
    "# Church's survey against the ground\n\nMade by scripts/10_fit.py. Magnetic declination in October 1775 here was 10.95 deg west (NOAA NCEI historical calculator). "
    "A straight length longer than Church's distance means Church's figure is too short for that line (a path cannot be shorter than the straight line).\n\n" + txt + "\n", encoding="utf-8")
