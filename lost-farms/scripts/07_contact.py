"""Contact sheets of candidate panels for a quick triage look: 6 panels per sheet, each shrunk to 750x500.
  uv run --with pillow scripts/07_contact.py c14 c27 ...
Writes out/panels/sheet_<n>.jpg
"""
import sys
from pathlib import Path

from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
ids = sys.argv[1:]
for n in range(0, len(ids), 6):
    sheet = Image.new("RGB", (1500, 1500), (0, 0, 0))
    for k, i in enumerate(ids[n:n + 6]):
        im = Image.open(ROOT / "out" / "panels" / f"{i}.jpg").resize((750, 500), Image.LANCZOS)
        sheet.paste(im, ((k % 2) * 750, (k // 2) * 500))
    sheet.save(ROOT / "out" / "panels" / f"sheet_{n // 6 + 1}.jpg", quality=88)
    print("sheet", n // 6 + 1, ids[n:n + 6])
