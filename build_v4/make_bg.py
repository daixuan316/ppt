# -*- coding: utf-8 -*-
"""生成全册共用的环境底图：深色渐变 + 极淡点阵 + 两处柔光。

只做一层，44 页复用（python-pptx 会按图片哈希去重，duplicate 只存一份）。
"""
import os

import numpy as np
from PIL import Image, ImageDraw, ImageFilter

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets", "bg-deck.png")
os.makedirs(os.path.dirname(OUT), exist_ok=True)

W, H = 1920, 1080
yy, xx = np.mgrid[0:H, 0:W].astype(np.float64)
u, v = xx / (W - 1), yy / (H - 1)

# 四角双线性渐变：左上略亮，右下最深
TL = np.array([12, 24, 33], float)
TR = np.array([9, 19, 27], float)
BL = np.array([7, 12, 17], float)
BR = np.array([5, 9, 13], float)
img = (TL[None, None, :] * (1 - u)[..., None] * (1 - v)[..., None]
       + TR[None, None, :] * u[..., None] * (1 - v)[..., None]
       + BL[None, None, :] * (1 - u)[..., None] * v[..., None]
       + BR[None, None, :] * u[..., None] * v[..., None])


def glow(arr, cx, cy, rx, ry, color, amp, power=2.4):
    d = ((xx - cx) / rx) ** 2 + ((yy - cy) / ry) ** 2
    m = amp * np.exp(-d ** (power / 2))
    arr += np.array(color, float)[None, None, :] * m[..., None]
    return arr


# 右上青、左下荧光黄绿、左上一点点冷光
img = glow(img, W * 0.90, H * 0.02, W * 0.46, H * 0.42, (53, 224, 200), 0.085)
img = glow(img, W * 0.05, H * 1.04, W * 0.44, H * 0.46, (216, 255, 95), 0.040)
img = glow(img, W * 0.18, H * 0.04, W * 0.40, H * 0.34, (120, 170, 210), 0.035)

# 点阵：40px 一格，2px 点，只在放大后隐约可见
dots = ((xx % 40 < 2) & (yy % 40 < 2))
img[dots] += 6.0

# 四角压暗
r2 = ((xx - W / 2) / (W / 2)) ** 2 + ((yy - H / 2) / (H / 2)) ** 2
vig = np.clip(1.0 - 0.16 * r2, 0.0, 1.0)
img *= vig[..., None]

# 4×4 Bayer 抖动：消色带，又比随机噪声好压缩
BAYER = np.array([[0, 8, 2, 10],
                  [12, 4, 14, 6],
                  [3, 11, 1, 9],
                  [15, 7, 13, 5]], float)
dither = (BAYER[yy.astype(int) % 4, xx.astype(int) % 4] / 16.0) - 0.5
img += dither[..., None] * 0.9

img = np.clip(img, 0, 255).astype(np.uint8)
Image.fromarray(img).save(OUT, optimize=True)
print("wrote", OUT, os.path.getsize(OUT) // 1024, "KB")
