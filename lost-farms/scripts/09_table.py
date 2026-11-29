"""Build the 'every candidate checked' table and drop it into notes/00_findings.md at the <!--TABLE--> marker.
  uv run --with pyproj scripts/09_table.py
Reads sources/candidates.csv and out/land_status.csv. Verdicts below were written after looking at each panel in out/panels.
"""
import csv
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, ll  # noqa: E402

V = {
    "c01": ("Occupied private farm lot", "Faint 12 x 18 m outline in the field. Ranked 11 (Lead)"),
    "c02": ("Occupied camp lots", "Not kept"),
    "c03": ("Camp on the shore today", "150 m rock row in the woods behind. See find 7"),
    "c04": ("Open clearing, no building", "Deer Head Farm. Ranked 1 (Solid)"),
    "c05": ("Open clearing, no building", "Two steep hollows and a platform. Find 1, south part (Lead)"),
    "c06": ("Occupied camps on the shore", "Not kept"),
    "c07": ("Woods", "Nothing at 1 m. Dud"),
    "c08": ("Modern gravel pad on the spot", "Dud"),
    "c09": ("Gravel landing, recent cut", "Nothing old seen. Dud"),
    "c10": ("Island with camps", "Island missing from the 1 m DEM. Could not check"),
    "c11": ("Occupied camps", "Not kept"),
    "c12": ("Woods", "Two small pits on the bank only. Dud"),
    "c13": ("Occupied, dug boat basin", "Not kept"),
    "c14": ("Woods", "Nothing seen. Dud"),
    "c15": ("Woods, woods road", "Pits near the old road end. Ranked 9 (Lead)"),
    "c16": ("Woods", "Nothing seen. Dud"),
    "c17": ("Occupied private point", "Boat basin and a 250 m rock row. Not kept"),
    "c18": ("Occupied camps", "Old road trace only. Not kept"),
    "c19": ("Shore tip", "Nothing seen. Dud"),
    "c20": ("Woods", "Nothing seen. Dud"),
    "c21": ("Woods beside haul road", "Nothing seen. Dud"),
    "c22": ("Woods, camps nearby", "Bouldery ground, nothing clear. Dud"),
    "c23": ("Steep wooded shore", "Nothing seen. Dud"),
    "c24": ("Occupied village", "Not kept"),
    "c25": ("Occupied camps", "Not kept"),
    "c26": ("Woods", "Nothing at the spot. Dud"),
    "c27": ("State park campground", "Nothing old picked out. Dud"),
    "c28": ("Occupied lots", "Not kept"),
    "c29": ("Occupied", "Not kept"),
    "c30": ("Working fields and buildings", "Ring pit 10 m in a field. Not kept"),
    "c31": ("Woods", "Nothing seen. Dud"),
    "c32": ("Woods", "Nothing seen. Dud"),
    "c33": ("Wooded island tip", "Nothing seen. Dud"),
    "c34": ("Wooded, no building in imagery", "Island missing from the 2024 DEM; 2016 DEM too coarse. Could not check. Map-only lead"),
    "c35": ("Woods beside haul road", "Tenmile Swing. Ranked 3 (Probable)"),
    "c36": ("Woods", "Modern ditching only. Dud"),
    "c37": ("Edge of Brassua flowage", "Nothing seen. Dud"),
    "c38": ("Woods and gravel", "Nothing certain. Dud"),
    "c39": ("Stream meadow", "No dam bank seen. Dud"),
    "c40": ("Under Brassua Lake", "Drowned. Dud"),
    "c41": ("Occupied camps", "Not kept"),
    "c42": ("Brassua shore, eroded", "Drowned or washed. Dud"),
    "c43": ("Brassua shore", "Drowned or washed. Dud"),
    "c44": ("Modern gravel pits", "Site dug away. Dud"),
    "c45": ("Road bridge on the dam site", "Abutment banks only. Not kept"),
    "c46": ("Open stream meadow", "Rimmed mound, pit, curved banks. Ranked 10 (Lead)"),
    "c47": ("Modern gravel pit", "Site dug away. Dud"),
    "c48": ("Woods", "Nothing seen. Dud"),
    "c49": ("Woods beside haul road", "Nothing seen. Dud"),
    "c50": ("Woods between highway and railway, camps near", "Tarratine. Ranked 4 (Probable)"),
    "c51": ("Woods, a few camps", "Somerset Junction. Ranked 5 (Probable)"),
    "c52": ("Woods by pond", "Nothing clear. Dud"),
    "c53": ("Woods", "Nothing seen. Dud"),
    "c54": ("Woods, stream", "Possible bank at the stream. Lead, not examined closely"),
    "c55": ("Woods beside haul road", "Milliken Farm. Ranked 6 (Probable)"),
    "c56": ("Woods", "Nothing seen. Dud"),
    "c57": ("Woods", "One 10 m ringed mound 60 m off. Weak lead"),
    "c58": ("Under Indian Pond", "Drowned. Dud"),
    "c59": ("Flowage edge", "Railway grade only. Dud"),
    "c60": ("Flowage edge", "Railway grade only. Dud"),
    "c61": ("Steep woods", "Coarse ground model, nothing seen. Dud"),
    "c62": ("Woods", "Nothing seen. Dud"),
    "c63": ("Small clearing on old road", "Farmstead. Ranked 2 (Solid)"),
    "c64": ("Woods", "Nothing clear. Dud"),
    "c65": ("Woods", "Nothing seen. Dud"),
    "c66": ("Modern road junction", "Nothing seen. Dud"),
    "c67": ("Woods on river", "Nothing seen. Dud"),
    "c68": ("Woods beside Lily Bay Road", "Parallel channels 150 m long by the brook. Lead (raceways or natural)"),
    "c69": ("Clearing with buildings in use", "Folsom Farm. Ranked 7 (Solid, but occupied)"),
    "c70": ("Occupied camps", "Not kept"),
    "c71": ("Woods", "Nothing seen. Dud"),
    "c72": ("Old field growing in", "Penobscot Farm. Ranked 8 (Probable)"),
    "c73": ("Occupied camps", "Not kept"),
    "c74": ("Beaver meadow", "No dam bank seen. Dud"),
    "c75": ("Under Indian Pond", "Drowned. Dud"),
}


def land(s):
    if not s:
        return "Not in conserved-lands layer"
    if "Easement" in s and "Moosehead Region" in s:
        return "Moosehead Region Conservation Easement"
    if "Days Academy" in s:
        return "State public land (Days Academy)"
    for k, v in (("Lily Bay State Park", "Lily Bay State Park"), ("Farm Island", "State park property (Farm Island)"), ("Little Moose", "State public land (Little Moose)"),
                 ("East Shore", "State public land (east shore)"), ("Roach River", "State wildlife management area")):
        if k in s:
            return v
    return s[:40]


ls = {r["id"]: r["conserved"] for r in csv.DictReader(open(ROOT / "out" / "land_status.csv", encoding="utf-8"))}
rows = ["| ID | Name | Old map | Lat, lon | Today (imagery) | Lidar verdict | Land (point test) |", "|---|---|---|---|---|---|---|"]
for r in csv.DictReader(open(ROOT / "sources" / "candidates.csv", encoding="utf-8")):
    lon, lat = ll(float(r["x"]), float(r["y"]))
    t, v = V[r["id"]]
    rows.append(f"| {r['id']} | {r['name']} | {r['sheet']}: {r['what']} | {lat:.5f}, {lon:.5f} | {t} | {v} | {land(ls.get(r['id'], ''))} |")
p = ROOT / "notes" / "00_findings.md"
txt = p.read_text(encoding="utf-8")
if "<!--TABLE-->" not in txt:
    sys.exit("marker missing")
p.write_text(txt.replace("<!--TABLE-->", "\n".join(rows)), encoding="utf-8")
print(len(rows) - 2, "rows written")
