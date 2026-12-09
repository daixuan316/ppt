# -*- coding: utf-8 -*-
"""链路课件素材：VAD 能量包络。"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets2")
os.makedirs(OUT, exist_ok=True)

BLUE = "#2F6DF6"
ORANGE = "#FF5A1F"
INK = "#0F141A"


def vad():
    rng = np.random.default_rng(5)
    n = 112                      # 3.36 s / 30 ms
    t = np.arange(n) * 0.03
    env = np.full(n, 0.012) + rng.normal(0, 0.004, n).clip(-0.006, 0.006)

    def burst(a, b, amp):
        m = (t >= a) & (t < b)
        k = np.hanning(m.sum())
        env[m] += amp * k * (0.75 + 0.25 * rng.random(m.sum()))

    burst(0.66, 0.98, 0.30)
    burst(1.02, 1.34, 0.24)
    burst(1.46, 1.92, 0.26)
    burst(2.28, 2.52, 0.09)      # 一句轻的（低于阈值，被丢弃）

    fig, ax = plt.subplots(figsize=(7.6, 2.25))
    ax.fill_between(t, 0, env, color=BLUE, alpha=0.16, lw=0)
    ax.plot(t, env, color=BLUE, lw=1.7)

    thr = 0.055
    ax.axhline(thr, color=ORANGE, lw=1.4, ls=(0, (4, 3)))
    ax.axvspan(0.63, 2.04, color="#2F6DF6", alpha=0.05, lw=0)
    for x in (0.63, 2.04):
        ax.axvline(x, color="#6D93F0", lw=0.9, ls=(0, (2, 2)))

    ax.set_xlim(0, 3.36)
    ax.set_ylim(0, 0.36)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.subplots_adjust(0.02, 0.06, 0.99, 0.97)
    path = os.path.join(OUT, "vad.png")
    fig.savefig(path, dpi=230, transparent=True)
    plt.close(fig)
    print("wrote", path)


if __name__ == "__main__":
    vad()
