# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

plt.rcParams["font.family"] = "Microsoft YaHei"
plt.rcParams["axes.unicode_minus"] = False

W, H = 13.333, 7.5
fig = plt.figure(figsize=(W, H), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.add_patch(plt.Rectangle((0, 0), W, H, facecolor="#FFFFFF", edgecolor="none"))

INK = "#1B1B1B"; GREEN = "#0E5B4A"; MUTED = "#6B6B6B"
MINT = "#E4F1EA"; CREAM = "#F3E3B8"; PALE = "#DDEBE4"; BORDER = "#CFE3DA"

# header
ax.text(0.62, 7.08, "方案 v3　/　每节 40 分钟 · 纯离线 · 零代码", fontsize=9,
        color=GREEN, weight="bold", va="center")
ax.text(0.62, 6.62, "80 分钟，只够做两件事：找故障、判答案", fontsize=25, color=INK, weight="bold", va="center")
ax.text(0.62, 6.12,
        "课上不搭建，只诊断；搭建放到绿色包的课后任务。44 页就地改，不新开文件。",
        fontsize=10.5, color=MUTED, va="center")
ax.plot([0.62, 12.72], [5.82, 5.82], color=BORDER, lw=1.1)

# timeline helper
x_start, bar_w = 3.62, 9.02
def bar(y, segs, pages):
    ax.text(0.62, y + 0.46, segs[0][3], fontsize=12.5, color=GREEN, weight="bold", va="center")
    ax.text(0.62, y + 0.16, segs[0][4], fontsize=8.6, color=MUTED, va="center")
    total = sum(s[0] for s in segs[1:])
    x = x_start
    for mins, color, fg, label, _ in segs[1:]:
        w = bar_w * mins / total
        ax.add_patch(FancyBboxPatch((x, y), w - 0.04, 0.62,
                                    boxstyle="round,pad=0,rounding_size=0.06",
                                    facecolor=color, edgecolor="none"))
        ax.text(x + (w - 0.04) / 2, y + 0.31, label, fontsize=8.4, color=fg,
                ha="center", va="center", weight="bold")
        x += w
    ax.text(x_start, y - 0.18, pages, fontsize=7.4, color="#8A8A8A", va="center")

bar(4.62, [
    (0, None, None, "第一节 40′", "系统说没查到，你信吗？"),
    (3, MINT, GREEN, "开场 3′", None),
    (12, GREEN, "#FFFFFF", "讲 12′：工具 + 交接", None),
    (20, CREAM, INK, "实操《找故障》20′", None),
    (5, PALE, GREEN, "评 5′", None),
], "p1–22　·　13 页讲，20 分钟诊断")

bar(3.30, [
    (0, None, None, "第二节 40′", "三个答案，哪个敢发？"),
    (3, MINT, GREEN, "盲测 3′", None),
    (10, GREEN, "#FFFFFF", "讲 10′：三关 + 图谱", None),
    (20, CREAM, INK, "实操《判答案》20′", None),
    (7, PALE, GREEN, "评 7′", None),
], "p23–40　·　7 页讲，20 分钟判定")

ax.text(0.62, 2.78, "同一条工单、同一套系统：第一节解决「查得到」，第二节解决「答得对」。", fontsize=9.2, color=MUTED, va="center")

# bottom boxes
boxes = [
    ("课上 20′", "2 必修 + 1 加分，填一张诊断单"),
    ("课后 10′", "换工具 / 补边 / 5 题自测"),
    ("分工", "你做工作台，我做 44 页 + 数据包"),
]
bx, bw, gap = 0.62, 3.92, 0.19
for i, (t, s) in enumerate(boxes):
    x = bx + i * (bw + gap)
    ax.add_patch(FancyBboxPatch((x, 1.22), bw, 1.06, boxstyle="round,pad=0,rounding_size=0.08",
                                facecolor="#FBFDFC", edgecolor=BORDER, lw=1.0))
    ax.text(x + 0.22, 1.92, t, fontsize=10.2, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.22, 1.55, s, fontsize=8.4, color="#3A3A3A", va="center")

ax.text(0.62, 0.48, "44 页就地改：版式不变，只换内容", fontsize=8.0, color="#8A8A8A", va="center")
ax.text(12.72, 0.48, "工作台 P0 验收 10 条，见方案第 6 节", fontsize=8.0, color="#8A8A8A", ha="right", va="center")

fig.savefig(r"E:\project\ppt\方案总览-v3.png", dpi=200, facecolor="white")
print("saved")
