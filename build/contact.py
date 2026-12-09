# -*- coding: utf-8 -*-
"""把导出的幻灯片拼成联系表，便于整体校对。"""
import os, glob
from PIL import Image, ImageDraw

SRC = r"E:\project\ppt\.tmp\render"
OUT = r"E:\project\ppt\.tmp\sheets"
os.makedirs(OUT, exist_ok=True)
files = sorted(glob.glob(os.path.join(SRC, "*.PNG")), key=lambda p: int(''.join(filter(str.isdigit, os.path.basename(p))) or 0))
print(len(files), "slides")

TW, TH = 760, 428
COLS, ROWS = 2, 3
PER = COLS * ROWS
PAD = 14

for si in range(0, len(files), PER):
    chunk = files[si:si + PER]
    sheet = Image.new("RGB", (COLS * TW + PAD * (COLS + 1), ROWS * TH + PAD * (ROWS + 1)), (28, 30, 34))
    d = ImageDraw.Draw(sheet)
    for i, f in enumerate(chunk):
        im = Image.open(f).convert("RGB").resize((TW, TH), Image.LANCZOS)
        r, c = divmod(i, COLS)
        x = PAD + c * (TW + PAD)
        y = PAD + r * (TH + PAD)
        sheet.paste(im, (x, y))
        d.text((x + 8, y + 6), f"{si + i + 1:02d}", fill=(255, 90, 31))
    out = os.path.join(OUT, f"sheet-{si // PER + 1}.png")
    sheet.save(out)
    print("wrote", out)
