"""Annotated map crop: base georeferenced PNG + OSM lines + numbered candidate points + survey rays.

  uv run --with pillow --with pyproj scripts/08_map.py <base_png> <xmin> <ymin> <xmax> <ymax> <out_png> [--osm trails|all|none] [--pts] [--grid 500] [--width 1800]
Points and lines come from scripts/candidates.json:
  {"points": [{"id": "1", "x":..., "y":..., "label": "..."}], "lines": [{"pts": [[x,y],...], "color": [r,g,b], "label": "..."}]}
"""
import json
import sys
from pathlib import Path

from PIL import Image, ImageDraw, ImageFont

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, utm  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
a = sys.argv[1:]
base = Path(a[0]); base = base if base.is_absolute() else ROOT / base
b = [float(v) for v in a[1:5]]
out = Path(a[5]); out = out if out.is_absolute() else ROOT / out
opt = dict(osm="trails", grid=0, width=1800, pts=False)
i = 6
while i < len(a):
    if a[i] == "--pts":
        opt["pts"] = True; i += 1
    else:
        opt[a[i][2:]] = a[i + 1]; i += 2
v = [float(x) for x in base.with_suffix(".pgw").read_text().split()]
px, x0, y1 = v[0], v[4] - v[0] / 2, v[5] + v[0] / 2
im = Image.open(base).convert("RGB")
box = [round((b[0] - x0) / px), round((y1 - b[3]) / px), round((b[2] - x0) / px), round((y1 - b[1]) / px)]
c = im.crop(box)
W = int(opt["width"]); k = W / c.width
c = c.resize((W, round(c.height * k)), Image.LANCZOS)
mpp = (b[2] - b[0]) / W
d = ImageDraw.Draw(c)
try:
    font = ImageFont.truetype("arial.ttf", 18); small = ImageFont.truetype("arial.ttf", 13)
except Exception:  # noqa: BLE001
    font = small = ImageFont.load_default()


def P(x, y):
    return ((x - b[0]) / mpp, (b[3] - y) / mpp)


def text(xy, s, fill, f=font):
    x, y = xy
    for dx, dy in ((-1, -1), (1, -1), (-1, 1), (1, 1), (0, 2), (2, 0), (-2, 0), (0, -2)):
        d.text((x + dx, y + dy), s, fill=(0, 0, 0), font=f)
    d.text((x, y), s, fill=fill, font=f)


g = int(opt["grid"])
if g:
    gx = (int(b[0]) // g + 1) * g
    while gx < b[2]:
        u = P(gx, 0)[0]; d.line([(u, 0), (u, c.height)], fill=(255, 230, 0), width=1); text((u + 2, 2), str(gx), (255, 230, 0), small); gx += g
    gy = (int(b[3]) // g) * g
    while gy > b[1]:
        w = P(0, gy)[1]; d.line([(0, w), (c.width, w)], fill=(255, 230, 0), width=1); text((2, w + 2), str(gy), (255, 230, 0), small); gy -= g

if opt["osm"] != "none":
    j = json.loads((ROOT / "sources" / "osm_gcp.json").read_text())
    for e in j["elements"]:
        if e["type"] != "way":
            continue
        t = e.get("tags", {}); nm = t.get("name", "")
        col = wd = None
        if "Appalachian" in nm:
            col, wd = (230, 30, 30), 2
        elif "Arnold" in nm or "Portage" in nm:
            col, wd = (255, 140, 0), 3
        elif t.get("highway") in ("path", "footway"):
            col, wd = (200, 80, 200), 1
        elif opt["osm"] == "all" and t.get("highway"):
            col, wd = (255, 255, 0), 1
        elif opt["osm"] == "all" and t.get("waterway"):
            col, wd = (0, 140, 255), 1
        elif nm in ("Spring Road", "Storey Road"):
            col, wd = (255, 255, 0), 2
        if col:
            pts = [P(*utm(q["lon"], q["lat"])) for q in e["geometry"]]
            if any(0 <= x <= c.width and 0 <= y <= c.height for x, y in pts):
                d.line(pts, fill=col, width=wd)

if opt["pts"]:
    cj = json.loads((Path(__file__).parent / "candidates.json").read_text())
    for ln in cj.get("lines", []):
        pts = [P(*q) for q in ln["pts"]]
        col = tuple(ln.get("color", (0, 255, 255)))
        if ln.get("dash"):
            for (xa, ya), (xb, yb) in zip(pts[:-1], pts[1:]):
                n = max(2, int(((xb - xa) ** 2 + (yb - ya) ** 2) ** 0.5 / 14))
                for s in range(0, n, 2):
                    d.line([(xa + (xb - xa) * s / n, ya + (yb - ya) * s / n), (xa + (xb - xa) * (s + 1) / n, ya + (yb - ya) * (s + 1) / n)], fill=col, width=ln.get("width", 3))
        else:
            d.line(pts, fill=col, width=ln.get("width", 3))
        if ln.get("label"):
            m = pts[len(pts) // 2] if len(pts) > 2 else ((pts[0][0] + pts[1][0]) / 2, (pts[0][1] + pts[1][1]) / 2)
            text((m[0] + 6, m[1] + 6), ln["label"], col, small)
    for p in cj.get("points", []):
        x, y = P(p["x"], p["y"])
        if not (0 <= x <= c.width and 0 <= y <= c.height):
            continue
        r = 11
        d.ellipse([x - r, y - r, x + r, y + r], outline=(0, 0, 0), width=5)
        d.ellipse([x - r, y - r, x + r, y + r], outline=(0, 255, 255), width=3)
        text((x + 14, y - 12), p["id"] + (" " + p["label"] if p.get("label") else ""), (0, 255, 255))
# scale bar
L = 500 if (b[2] - b[0]) > 2500 else 100
x_, y_ = 20, c.height - 30
d.rectangle([x_, y_, x_ + L / mpp, y_ + 6], fill=(255, 255, 255), outline=(0, 0, 0))
text((x_, y_ - 20), f"{L} m   (north up, UTM 19N grid)", (255, 255, 255), small)
out.parent.mkdir(parents=True, exist_ok=True)
c.save(out)
print(out, c.size)
