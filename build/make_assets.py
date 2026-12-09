# -*- coding: utf-8 -*-
"""生成课件所需的位图素材（透明底，配色与主题一致）。"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import rcParams

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
os.makedirs(OUT, exist_ok=True)

ORANGE = "#FF5A1F"
BLUE = "#2F6DF6"
INK = "#0F141A"
MUTE = "#7A8591"
rcParams["font.family"] = "DejaVu Sans"


def _save(fig, name, dpi=220):
    path = os.path.join(OUT, name)
    fig.savefig(path, dpi=dpi, transparent=True, bbox_inches="tight", pad_inches=0.0)
    plt.close(fig)
    print("wrote", path)


# ---------------------------------------------------------------- 决策边界
def boundary(x):
    return 0.22 * np.sin(3.0 * x) + 0.12 * np.sin(5.4 * x + 1.1)


def decision_field():
    rng = np.random.default_rng(11)
    xs = np.linspace(-2.2, 2.2, 420)
    fig, ax = plt.subplots(figsize=(7.2, 4.9))
    # 背景两片判断区域
    gx = np.linspace(-2.2, 2.2, 400)
    gy = np.linspace(-1.5, 1.5, 320)
    GX, GY = np.meshgrid(gx, gy)
    D = GY - boundary(GX)
    ax.contourf(GX, GY, D, levels=[-9, 0, 9], colors=[ORANGE, BLUE], alpha=0.12, antialiased=True)
    ax.plot(xs, boundary(xs), color="#2B3642", lw=1.6, zorder=4)

    # 两类样本（离边界留出间隔）
    n = 210
    px = rng.uniform(-2.05, 2.05, n)
    gap = rng.uniform(0.10, 1.25, n)
    side = rng.random(n) < 0.5
    py = boundary(px) + np.where(side, gap, -gap)
    keep = np.abs(py) < 1.42
    px, py, side = px[keep], py[keep], side[keep]

    ax.scatter(px[~side], py[~side], s=34, facecolors="none", edgecolors="#B93F12", linewidths=1.1, zorder=5)
    ax.scatter(px[side], py[side], s=34, facecolors="none", edgecolors="#1D4ED8", linewidths=1.1, zorder=5)

    # 几个分错的点：红圈标注
    bad = np.argsort(np.abs(py - boundary(px)))[:5]
    ax.scatter(px[bad], py[bad], s=150, facecolors="none", edgecolors="#C0341A", linewidths=1.3, zorder=6)

    ax.set_xlim(-2.2, 2.2); ax.set_ylim(-1.5, 1.5)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.subplots_adjust(0, 0, 1, 1)
    _save(fig, "decision.png")


# ---------------------------------------------------------------- 波形
def waveform():
    x = np.linspace(0, 1, 2600)
    carrier = (np.sin(2 * np.pi * 118 * x) * 0.55
               + np.sin(2 * np.pi * 231 * x) * 0.26
               + np.sin(2 * np.pi * 613 * x) * 0.13
               + np.sin(2 * np.pi * 37 * x) * 0.18)
    # 语音包络：几个音节 + 停顿
    env = (0.10
           + 0.85 * np.exp(-((x - 0.14) ** 2) / 0.0016)
           + 0.95 * np.exp(-((x - 0.30) ** 2) / 0.0018)
           + 0.70 * np.exp(-((x - 0.44) ** 2) / 0.0014)
           + 1.00 * np.exp(-((x - 0.62) ** 2) / 0.0020)
           + 0.80 * np.exp(-((x - 0.78) ** 2) / 0.0016)
           + 0.55 * np.exp(-((x - 0.90) ** 2) / 0.0012))
    y = carrier * env
    fig, ax = plt.subplots(figsize=(7.4, 1.9))
    ax.axhline(0, color="#DCD9D3", lw=0.8, zorder=0)
    ax.plot(x * 100, y, color=BLUE, lw=1.1, solid_joinstyle="round")
    ax.set_xlim(0, 100); ax.set_ylim(-1.15, 1.15)
    ax.set_xticks([]); ax.set_yticks([])
    for sp in ax.spines.values():
        sp.set_visible(False)
    fig.subplots_adjust(0, 0, 1, 1)
    _save(fig, "wave.png")


# ---------------------------------------------------------------- 训练曲线
def curves():
    n = 90
    ep = np.linspace(0, n, n)
    rng = np.random.default_rng(3)
    loss = 0.72 * np.exp(-ep / 22) + 0.05 + rng.normal(0, 0.006, n)
    acc = 0.52 + 0.45 * (1 - np.exp(-ep / 17)) + rng.normal(0, 0.004, n)
    fig, ax = plt.subplots(figsize=(4.6, 2.0))
    ax.plot(ep, loss, color=ORANGE, lw=1.8)
    ax.plot(ep, acc, color="#1B7F5A", lw=1.8)
    ax.set_ylim(0, 1.02); ax.set_xlim(0, n)
    ax.set_xticks([]); ax.set_yticks([0, .5, 1.0])
    ax.tick_params(colors=MUTE, labelsize=7)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    for s in ("left", "bottom"):
        ax.spines[s].set_color("#DCD9D3")
    ax.grid(axis="y", color="#EDEAE4", lw=0.7)
    ax.set_axisbelow(True)
    _save(fig, "curves.png")


if __name__ == "__main__":
    decision_field()
    waveform()
    curves()
