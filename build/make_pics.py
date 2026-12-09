# -*- coding: utf-8 -*-
"""生成课件用图片：产品截图裁剪 + 声谱图。"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.colors import LinearSegmentedColormap
from PIL import Image

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets2")
os.makedirs(OUT, exist_ok=True)
SRC = r"E:\project\ppt\.tmp2"


def crop_ui():
    im = Image.open(os.path.join(SRC, "ui2.png")).convert("RGB")   # 2880 x 1400
    w, h = im.size
    # 对话区：问题 + 回答 + 依据 + 来源（去掉大片空白与输入栏）
    chat = im.crop((560, 230, 2280, 1120))
    chat.save(os.path.join(OUT, "ui_chat.png"))
    print("ui_chat", chat.size)
    # 整窗（保留顶部与底部输入区），缩到 2400 宽
    win = im.resize((2400, int(2400 * h / w)), Image.LANCZOS)
    win.save(os.path.join(OUT, "ui_window.png"))
    print("ui_window", win.size)


def spectrogram():
    sr = 16000
    rng = np.random.default_rng(3)
    n = int(sr * 2.6)
    t = np.arange(n) / sr
    # 造一段“有音节结构”的类语音：基频滑动 + 三个共振峰
    f0 = 120 + 60 * np.sin(2 * np.pi * 0.9 * t) + 25 * np.sin(2 * np.pi * 3.1 * t)
    phase = 2 * np.pi * np.cumsum(f0) / sr
    sig = np.zeros(n)
    for k in range(1, 26):
        sig += (1.0 / k) * np.sin(k * phase)
    env = np.zeros(n)
    for start, dur, amp in ((0.18, 0.22, .9), (0.46, 0.18, .7), (0.70, 0.30, 1.0),
                            (1.12, 0.16, .55), (1.34, 0.26, .85), (1.70, 0.34, 1.0),
                            (2.14, 0.20, .6)):
        m = (t >= start) & (t < start + dur)
        k = np.hanning(m.sum())
        env[m] += amp * k
    sig *= env
    sig += rng.normal(0, 0.006, n)
    # 共振峰调制
    sig *= (1 + 0.6 * np.sin(2 * np.pi * 5 * t))

    # STFT
    win_ = int(0.025 * sr)
    hop = int(0.008 * sr)
    frames = 1 + (n - win_) // hop
    S = np.zeros((win_ // 2 + 1, frames))
    w = np.hanning(win_)
    for i in range(frames):
        seg = sig[i * hop:i * hop + win_] * w
        S[:, i] = np.abs(np.fft.rfft(seg))
    S = 20 * np.log10(S + 1e-6)
    S = np.clip((S - S.max() + 70) / 70, 0, 1)
    # 只保留 0–4 kHz，看着更像语音
    keep = int((4000 / (sr / 2)) * S.shape[0])
    S = S[:keep]

    cmap = LinearSegmentedColormap.from_list(
        "dsh", ["#0B1220", "#16305C", "#2F6DF6", "#7FA8FF", "#FFB37A", "#FF5A1F"])

    for name, bg, figsize in (("spectro_dark", "#0D1117", (7.6, 2.15)),
                              ("spectro_light", None, (7.6, 2.15))):
        fig, ax = plt.subplots(figsize=figsize)
        fig.patch.set_alpha(0 if bg is None else 1)
        if bg:
            fig.patch.set_facecolor(bg)
        ax.imshow(S, origin="lower", aspect="auto", cmap=cmap, interpolation="bilinear")
        ax.set_xticks([]); ax.set_yticks([])
        for sp in ax.spines.values():
            sp.set_visible(False)
        fig.subplots_adjust(0, 0, 1, 1)
        path = os.path.join(OUT, name + ".png")
        fig.savefig(path, dpi=230, transparent=(bg is None))
        plt.close(fig)
        print("wrote", path)


if __name__ == "__main__":
    crop_ui()
    spectrogram()
