import fitz
import numpy as np
from PIL import Image
from rapidocr_onnxruntime import RapidOCR

pdf = "Scan from 2026-04-11 06_45_40 PM.pdf"
out = "temp_scan/scan_2026-04-11_ocr.txt"

ocr = RapidOCR()
doc = fitz.open(pdf)
parts = []

for i, page in enumerate(doc, start=1):
    pix = page.get_pixmap(dpi=80)
    img = Image.frombytes("RGB", [pix.width, pix.height], pix.samples)
    arr = np.array(img)
    res, _ = ocr(arr)

    lines = []
    if res:
        res_sorted = sorted(
            res,
            key=lambda r: (
                min(pt[1] for pt in r[0]),
                min(pt[0] for pt in r[0]),
            ),
        )
        lines = [r[1].strip() for r in res_sorted if r[1].strip()]

    parts.append(f"=== PAGE {i} ===\n" + "\n".join(lines))

text = "\n\n".join(parts)
with open(out, "w", encoding="utf-8") as f:
    f.write(text)

print(f"Wrote {out} ({len(text)} chars)")
