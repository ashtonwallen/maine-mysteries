"""Crop or shrink a georeferenced PNG (with .pgw, UTM 19N) for viewing. Adapted from private-project 22_crop.py.

  overview <png> <max_px> [grid_m]                 -> out/view/<stem>_ov.png with a labelled UTM grid
  crop <png> <x|lon> <y|lat> <size_m> <out_name> [grid_m] -> out/view/<out_name>.png (upscaled to >= 1200 px)
Run: uv run --with pillow --with pyproj scripts/03_view.py ...
"""
import sys
from pathlib import Path

from PIL import Image, ImageDraw

sys.path.insert(0, str(Path(__file__).parent))
from common import ROOT, ll, utm  # noqa: E402

Image.MAX_IMAGE_PIXELS = None
OUT = ROOT / "out" / "view"
OUT.mkdir(parents=True, exist_ok=True)


def world(png):
    v = [float(x) for x in Path(png).with_suffix(".pgw").read_text().split()]
    return v[0], v[4] - v[0] / 2, v[5] + v[0] / 2  # px size, xmin, ymax


def grid(d, x0, y1, w, h, mpp, step, col=(255, 220, 0)):
    gx = (int(x0) // step + 1) * step
    while gx < x0 + w * mpp:
        u = (gx - x0) / mpp
        d.line([(u, 0), (u, h)], fill=col, width=1)
        d.text((u + 2, 2), str(gx), fill=col)
        gx += step
    gy = (int(y1) // step) * step
    while gy > y1 - h * mpp:
        v = (y1 - gy) / mpp
        d.line([(0, v), (w, v)], fill=col, width=1)
        d.text((2, v + 2), str(gy), fill=col)
        gy -= step


mode, png = sys.argv[1], Path(sys.argv[2])
if not png.is_absolute():
    png = ROOT / png
px, x0, y1 = world(png)
im = Image.open(png).convert("RGB")
if mode == "overview":
    mx = int(sys.argv[3]); step = int(sys.argv[4]) if len(sys.argv) > 4 else 1000
    f = max(im.width, im.height) / mx
    ov = im.resize((round(im.width / f), round(im.height / f)), Image.LANCZOS)
    grid(ImageDraw.Draw(ov), x0, y1, ov.width, ov.height, px * f, step)
    out = OUT / (png.stem + "_ov.png")
    ov.save(out)
    print(out, ov.size)
else:
    a, b, size, name = float(sys.argv[3]), float(sys.argv[4]), float(sys.argv[5]), sys.argv[6]
    step = int(sys.argv[7]) if len(sys.argv) > 7 else 0
    cx, cy = (a, b) if abs(a) > 1000 else utm(a, b)
    h = size / 2
    box = [round((cx - h - x0) / px), round((y1 - cy - h) / px), round((cx + h - x0) / px), round((y1 - cy + h) / px)]
    c = im.crop(box)
    k = max(1, round(1200 / c.width))
    if k > 1:
        c = c.resize((c.width * k, c.height * k), Image.LANCZOS)
    elif c.width > 1600:
        k = 1600 / c.width
        c = c.resize((1600, round(c.height * k)), Image.LANCZOS)
    if step:
        grid(ImageDraw.Draw(c), cx - h, cy + h, c.width, c.height, size / c.width, step)
    out = OUT / f"{name}.png"
    c.save(out)
    print(out, c.size, "centre UTM", round(cx), round(cy), "SW", ll(cx - h, cy - h), "NE", ll(cx + h, cy + h))
