# -*- coding: utf-8 -*-
"""从 PDF 渲染全部页面并拼 2x3 联系表，用于整册视觉校对。"""
import os
import sys
import glob

import fitz
from PIL import Image, ImageDraw

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PDF = os.path.join(ROOT, sys.argv[1] if len(sys.argv) > 1 else "AI学生服务台_两次课_44页_深色版.pdf")
OUT = os.path.join(ROOT, ".tmp", "sheets")
REN = os.path.join(ROOT, ".tmp", "render")
os.makedirs(OUT, exist_ok=True)
os.makedirs(REN, exist_ok=True)
for f in glob.glob(os.path.join(REN, "*.png")):
    os.remove(f)

doc = fitz.open(PDF)
print("pages", doc.page_count)
TW, TH = 800, 450
for i, page in enumerate(doc):
    pix = page.get_pixmap(matrix=fitz.Matrix(2, 2), alpha=False)
    pix.save(os.path.join(REN, f"p{i + 1:02d}.png"))

PAD, COLS, ROWS = 12, 2, 3
PER = COLS * ROWS
for si in range(0, doc.page_count, PER):
    sheet = Image.new("RGB", (COLS * TW + PAD * (COLS + 1), ROWS * TH + PAD * (ROWS + 1)), (32, 34, 38))
    d = ImageDraw.Draw(sheet)
    for k in range(PER):
        idx = si + k
        if idx >= doc.page_count:
            break
        im = Image.open(os.path.join(REN, f"p{idx + 1:02d}.png")).convert("RGB").resize((TW, TH), Image.LANCZOS)
        r, c = divmod(k, COLS)
        x = PAD + c * (TW + PAD)
        y = PAD + r * (TH + PAD)
        sheet.paste(im, (x, y))
        d.text((x + 8, y + 6), f"{idx + 1:02d}", fill=(255, 90, 31))
    out = os.path.join(OUT, f"sheet-{si // PER + 1}.png")
    sheet.save(out)
    print("wrote", out)
