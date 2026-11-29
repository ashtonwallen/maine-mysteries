"""Georeference EROS browse frames against the 2024 lidar hillshade with a GCP affine fit.

GCPs are hand-picked (browse pixel in a 2x enlarged crop -> UTM 19N metres) and stored in
scripts/eros_gcp/. Writes out/eros/<id>_utm.png + .pgw and a comparison panel around the
Bog Brook candidates. Affine on an unrectified photo: expect about 50 m (1956) to 100-300 m
(1951) error. Run: uv run --with pillow --with numpy --with pyproj python arnold-1775/scripts/14_eros_georef.py
"""
import json, sys
from pathlib import Path
import numpy as np
from PIL import Image, ImageDraw
sys.path.insert(0, str(Path(__file__).parent))
from common import utm  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "out" / "eros"
Image.MAX_IMAGE_PIXELS = None

# frame: (browse file, crop box used for GCP picking, enlargement, ref grid origin W, N, ref px size)
FRAMES = {
    "AR1VLV000020059": ("1956-05-14_AR1VLV000020059.jpg", (80, 20, 760, 690), (1360, 1340), 400952.2106585013, 5008910.899510296, 5),
    "ARA000730070294": ("1951-10-13_ARA000730070294.jpg", (95, 25, 750, 680), (1310, 1310), 402900, 5012000, 10),
}
POINTS = [("2 gap", 45.17135, -70.14215), ("3 trail end", 45.17281, -70.16228), ("4 Jerome Bk", 45.17173, -70.16659),
          ("5 W1", 45.17343, -70.18584), ("6 W2", 45.17927, -70.18622), ("7 mouth", 45.18213, -70.18857), ("8 camp", 45.17068, -70.18986)]
PX = 5.0  # output pixel size, m
BOX = (402900, 4999000, 413000, 5010500)  # output extent W, S, E, N (UTM 19N)


def main():
    hs = Image.open(ROOT / "out" / "overview" / "overview5m_2024_hs.png").convert("L")
    hx0, hy0 = 402880, 5014240
    W, S, E, N = BOX
    size = (int((E - W) / PX), int((N - S) / PX))
    ref = hs.crop((int((W - hx0) / 5), int((hy0 - N) / 5), int((E - hx0) / 5), int((hy0 - S) / 5)))
    panels = [("2024 lidar hillshade (lake flat = full pool)", ref.convert("RGB"))]
    for eid, (fn, crop, big, rW, rN, rpx) in FRAMES.items():
        gcp = json.loads((ROOT / "scripts" / "eros_gcp" / f"{eid}_browse_gcp.json").read_text())
        src = np.array([g[0] for g in gcp], float)
        dst = np.array([[rW + g[1][0] * rpx, rN - g[1][1] * rpx] for g in gcp])  # UTM
        A = np.c_[src, np.ones(len(src))]
        coef, *_ = np.linalg.lstsq(A, dst, rcond=None)
        res = np.hypot(*(A @ coef - dst).T)
        print(eid, "GCP residuals (m):", np.round(res).astype(int).tolist())
        # output pixel -> UTM -> source pixel
        T = np.array([[PX, 0, W], [0, -PX, N], [0, 0, 1]])
        M = np.r_[coef.T, [[0, 0, 1]]]
        Mi = np.linalg.inv(M) @ T
        b = Image.open(ROOT / "data" / "eros" / "browse" / fn).convert("L").crop(crop).resize(big)
        w = b.transform(size, Image.AFFINE, tuple(Mi[:2].ravel()), resample=Image.BILINEAR)
        w.save(OUT / f"{eid}_browse_utm.png")
        (OUT / f"{eid}_browse_utm.pgw").write_text(f"{PX}\n0\n0\n{-PX}\n{W + PX / 2}\n{N - PX / 2}\n")
        panels.append((f"{eid} ({fn[:10]}), affine, max GCP residual {int(res.max())} m", w.convert("RGB")))
    # comparison panel around the west end
    cW, cS, cE, cN = 405500, 5001000, 410500, 5005000
    tiles = []
    for title, im in panels:
        t = im.crop((int((cW - W) / PX), int((N - cN) / PX), int((cE - W) / PX), int((N - cS) / PX)))
        d = ImageDraw.Draw(t)
        for nm, la, lo in POINTS:
            x, y = utm(lo, la)
            px, py = (x - cW) / PX, (cN - y) / PX
            d.ellipse([px - 6, py - 6, px + 6, py + 6], outline=(0, 220, 255), width=2)
            d.text((px + 8, py - 6), nm, fill=(255, 60, 60))
        d.rectangle([0, 0, t.size[0], 18], fill=(255, 255, 255))
        d.text((4, 3), title, fill=(0, 0, 0))
        tiles.append(t)
    tw, th = tiles[0].size
    sheet = Image.new("RGB", (tw * len(tiles) + 10 * (len(tiles) - 1), th + 20), "white")
    for i, t in enumerate(tiles):
        sheet.paste(t, (i * (tw + 10), 0))
    ImageDraw.Draw(sheet).text((4, th + 4), "UTM 19N, 5 m px, 5 x 4 km window. Points from notes/00_findings.md. Browse images (800 px), not full scans.", fill=(0, 0, 0))
    sheet.save(ROOT / "out" / "06_west_end_1951_1956_air_photos.png")
    print("saved", sheet.size)


if __name__ == "__main__":
    main()
