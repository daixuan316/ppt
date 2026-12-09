# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch
import matplotlib.patheffects as pe

plt.rcParams["font.family"] = "Microsoft YaHei"
plt.rcParams["axes.unicode_minus"] = False

W, H = 13.333, 7.5
fig = plt.figure(figsize=(W, H), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.add_patch(plt.Rectangle((0, 0), W, H, facecolor="#FFFFFF", edgecolor="none"))

INK = "#1B1B1B"; GREEN = "#0E5B4A"; MUTED = "#6B6B6B"
MINT = "#EAF4EF"; MINT2 = "#F4FAF7"; CREAM = "#FBF4DE"; BORDER = "#CFE3DA"

# ---------------- header ----------------
ax.text(0.62, 7.08, "方案总览　/　两次课 · 四个实操 · 一场对抗", fontsize=9,
        color=GREEN, weight="bold", va="center")
ax.text(0.62, 6.62, "从会调用，到会协作，再到答得对", fontsize=25, color=INK, weight="bold", va="center")
ax.text(0.62, 6.12,
        "同一套通用骨架：制度 → 事项 → 条件 → 结论。换场景只换 Domain Pack，不改代码。",
        fontsize=10.5, color=MUTED, va="center")
ax.plot([0.62, 12.72], [5.82, 5.82], color=BORDER, lw=1.1)

# ---------------- four cards ----------------
cards = [
    ("01", "第一次课 · 28 min", "工具契约与证据台账",
     ["把「能调用」变成「可验收」：", "写契约卡，跑 6 条契约测试，", "再逐句核对结论的出处。"],
     "6 条测试全过，每句结论可追溯", "contract.md　ledger.jsonl"),
    ("02", "第一次课 · 30 min", "四种拓扑，同一道三跳题",
     ["单 Agent / 主管制 / 去中心化，", "交接必须填交接单，", "把信息损耗数出来。"],
     "损耗率可复算，冲突必须转人工", "3 份 trace　损耗表　选型结论"),
    ("03", "第二次课 · 30 min", "给图谱验图，再走三跳",
     ["5 道探针题找出 3 处埋雷，", "修图后写条件查询，", "答案要写「为什么不是另一条」。"],
     "探针题全过，排除理由有原文", "fix.diff　路径化答案"),
    ("04", "第二次课 · 28 min", "答案守门员与红蓝对抗",
     ["引用核验 / 数字复算 / 四类拒答，", "再互出陷阱题攻防，", "按三关漏斗定榜。"],
     "引用 100% 可核验，数字全部复算", "gate.py　漏斗图　计分卡"),
]
x0, gap, cw = 0.62, 0.26, 2.85
top, bot = 5.52, 1.62
for i, (num, sess, title, body, check, out) in enumerate(cards):
    x = x0 + i * (cw + gap)
    ax.add_patch(FancyBboxPatch((x, bot), cw, top - bot, boxstyle="round,pad=0,rounding_size=0.10",
                                facecolor=MINT2, edgecolor=BORDER, lw=1.0))
    ax.add_patch(FancyBboxPatch((x, top - 0.05), cw, 0.05, boxstyle="round,pad=0,rounding_size=0.02",
                                facecolor=GREEN, edgecolor="none"))
    ax.text(x + 0.22, top - 0.42, num, fontsize=20, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.22, top - 0.80, sess, fontsize=8.5, color=MUTED, va="center")
    ax.text(x + 0.22, top - 1.22, title, fontsize=12.2, color=INK, weight="bold", va="center")
    yy = top - 1.72
    for ln in body:
        ax.text(x + 0.22, yy, ln, fontsize=9.0, color="#3A3A3A", va="center")
        yy -= 0.33
    ax.text(x + 0.22, bot + 0.92, "验收", fontsize=7.6, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.66, bot + 0.92, check, fontsize=7.6, color="#4E6B61", va="center")
    ax.plot([x + 0.22, x + cw - 0.22], [bot + 0.62, bot + 0.62], color=BORDER, lw=0.9)
    ax.text(x + 0.22, bot + 0.38, "产出", fontsize=7.6, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.22, bot + 0.14, out, fontsize=8.0, color=MUTED, va="center")
    if i < 3:
        ax.add_patch(FancyArrowPatch((x + cw + 0.02, (top + bot) / 2 - 0.1),
                                     (x + cw + gap - 0.02, (top + bot) / 2 - 0.1),
                                     arrowstyle="-|>", mutation_scale=9, color="#B9CFC6", lw=1.3))

# ---------------- bottom: three gates ----------------
gy, gh = 0.62, 0.60
ax.text(0.62, gy + gh / 2, "正确性三关", fontsize=9.5, color=GREEN, weight="bold", va="center")
ax.text(0.62, gy + gh / 2 - 0.30, "检索成功 ≠ 回答正确", fontsize=7.8, color=MUTED, va="center")

gates = [("一关 · 召回", "依据找到了吗", "11 / 12"),
         ("二关 · 采用", "引用对了吗", "9 / 11"),
         ("三关 · 结论", "数值、条件、例外对吗", "7 / 9")]
gx, gw = 2.05, 2.62
for i, (g1, g2, val) in enumerate(gates):
    x = gx + i * (gw + 0.80)
    ax.add_patch(FancyBboxPatch((x, gy - 0.02), gw, gh, boxstyle="round,pad=0,rounding_size=0.07",
                                facecolor=CREAM, edgecolor="#EADFBC", lw=0.9))
    ax.text(x + 0.16, gy + 0.40, g1, fontsize=8.6, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.16, gy + 0.17, g2, fontsize=7.4, color=MUTED, va="center")
    ax.text(x + gw - 0.18, gy + 0.30, val, fontsize=10.5, color=INK, weight="bold", ha="right", va="center")
    if i < 2:
        ax.add_patch(FancyArrowPatch((x + gw + 0.10, gy + gh / 2), (x + gw + 0.68, gy + gh / 2),
                                     arrowstyle="-|>", mutation_scale=9, color="#C9B98F", lw=1.2))

ax.text(12.72, 0.30, "Domain Pack：校园 / 企业 HR / 政务热线 / 原售后（迁移）",
        fontsize=7.6, color="#8A8A8A", ha="right", va="center")

fig.savefig(r"E:\project\ppt\方案总览.png", dpi=200, facecolor="white")
print("saved")
