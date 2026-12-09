# -*- coding: utf-8 -*-
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

plt.rcParams["font.family"] = "Microsoft YaHei"
plt.rcParams["axes.unicode_minus"] = False

W, H = 13.333, 7.5
fig = plt.figure(figsize=(W, H), dpi=200)
ax = fig.add_axes([0, 0, 1, 1])
ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
ax.add_patch(plt.Rectangle((0, 0), W, H, facecolor="#FFFFFF", edgecolor="none"))

INK = "#1B1B1B"; GREEN = "#0E5B4A"; MUTED = "#6B6B6B"
MINT = "#F4FAF7"; CREAM = "#FBF4DE"; BORDER = "#CFE3DA"; RISK = "#9A5B2E"

# header
ax.text(0.62, 7.08, "方案 v2　/　校园场景 · 纯离线 · 零代码", fontsize=9,
        color=GREEN, weight="bold", va="center")
ax.text(0.62, 6.62, "模型是发动机，我们造方向盘和刹车", fontsize=25, color=INK, weight="bold", va="center")
ax.text(0.62, 6.12,
        "四次实操，每次都是「纸面 → 屏幕 → 说清」；不写一行代码，也要把系统讲明白。",
        fontsize=10.5, color=MUTED, va="center")
ax.plot([0.62, 12.72], [5.82, 5.82], color=BORDER, lw=1.1)

cards = [
    ("01", "第一次课 · 25 min", "《使用说明书》",
     ["给工具写一份说明书，", "再拿 6 个用例验收它。"],
     "纸面 7　·　屏幕 13　·　说清 5",
     "说明书 + 6 行用例表",
     "空结果 ≠ 没有记录"),
    ("02", "第一次课 · 30 min", "《传球练习》",
     ["四个人先演一遍，", "再让系统跑一遍。"],
     "纸面 12　·　屏幕 12　·　说清 6",
     "3 张交接单 + 损耗表",
     "待确认被当已确认"),
    ("03", "第二次课 · 30 min", "《错图医生》",
     ["先拼一张关系图，", "再给 3 处错看病。"],
     "纸面 12　·　屏幕 13　·　说清 5",
     "修图记录 + 2 条路径答案",
     "差一天 / 缺例外 / 范围宽"),
    ("04", "第二次课 · 30 min", "《三盏灯》",
     ["三种人格各答一遍，", "你当质检员开灯。"],
     "屏幕 12　·　说清 6　·　对抗 12",
     "判定记录 + 攻防卡",
     "自信型会编数字"),
]
x0, gap, cw = 0.62, 0.26, 2.85
top, bot = 5.45, 1.78
for i, (num, sess, title, body, split, out, trap) in enumerate(cards):
    x = x0 + i * (cw + gap)
    ax.add_patch(FancyBboxPatch((x, bot), cw, top - bot, boxstyle="round,pad=0,rounding_size=0.10",
                                facecolor=MINT, edgecolor=BORDER, lw=1.0))
    ax.add_patch(FancyBboxPatch((x, top - 0.05), cw, 0.05, boxstyle="round,pad=0,rounding_size=0.02",
                                facecolor=GREEN, edgecolor="none"))
    ax.text(x + 0.22, top - 0.42, num, fontsize=20, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.22, top - 0.78, sess, fontsize=8.4, color=MUTED, va="center")
    ax.text(x + 0.22, top - 1.18, title, fontsize=13, color=INK, weight="bold", va="center")

    ax.text(x + 0.22, top - 1.52, split, fontsize=7.6, color="#4E6B61", va="center")

    yy = top - 1.95
    for ln in body:
        ax.text(x + 0.22, yy, ln, fontsize=9.2, color="#3A3A3A", va="center")
        yy -= 0.33

    ax.text(x + 0.22, bot + 0.95, "产出", fontsize=7.2, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.66, bot + 0.95, out, fontsize=7.8, color="#4E6B61", va="center")
    ax.plot([x + 0.22, x + cw - 0.22], [bot + 0.62, bot + 0.62], color=BORDER, lw=0.9)
    ax.text(x + 0.22, bot + 0.40, "埋雷", fontsize=7.2, color=RISK, weight="bold", va="center")
    ax.text(x + 0.66, bot + 0.40, trap, fontsize=7.8, color="#5E4635", va="center")

    if i < 3:
        ax.add_patch(FancyArrowPatch((x + cw + 0.02, (top + bot) / 2 - 0.1),
                                     (x + cw + gap - 0.02, (top + bot) / 2 - 0.1),
                                     arrowstyle="-|>", mutation_scale=9, color="#B9CFC6", lw=1.3))

# bottom: three gates
gy, gh = 0.62, 0.58
ax.text(0.62, gy + gh / 2 + 0.10, "三关", fontsize=9.2, color=GREEN, weight="bold", va="center")
ax.text(0.62, gy + gh / 2 - 0.16, "检索成功 ≠ 回答正确", fontsize=7.4, color=MUTED, va="center")

gates = [("找到", "依据找到了吗", "11 / 12"),
         ("用对", "引用对了吗", "9 / 11"),
         ("算对", "数字日期对吗", "7 / 9")]
gx, gw = 1.95, 2.45
for i, (g1, g2, val) in enumerate(gates):
    x = gx + i * (gw + 0.52)
    ax.add_patch(FancyBboxPatch((x, gy - 0.02), gw, gh, boxstyle="round,pad=0,rounding_size=0.07",
                                facecolor=CREAM, edgecolor="#EADFBC", lw=0.9))
    ax.text(x + 0.16, gy + 0.38, g1, fontsize=9.0, color=GREEN, weight="bold", va="center")
    ax.text(x + 0.16, gy + 0.15, g2, fontsize=7.2, color=MUTED, va="center")
    ax.text(x + gw - 0.16, gy + 0.28, val, fontsize=10.2, color=INK, weight="bold", ha="right", va="center")
    if i < 2:
        ax.add_patch(FancyArrowPatch((x + gw + 0.08, gy + gh / 2), (x + gw + 0.44, gy + gh / 2),
                                     arrowstyle="-|>", mutation_scale=9, color="#C9B98F", lw=1.2))

# credit score
ax.text(10.78, gy + 0.40, "信誉分", fontsize=8.6, color=GREEN, weight="bold", va="center")
ax.text(10.78, gy + 0.16, "答对 +2　编答案 −3　正确拒答 +1", fontsize=7.2, color=MUTED, va="center")

ax.text(0.62, 0.28, "离线工作台：双击即开 · 无网络 · 无安装 · 三种模型人格", fontsize=7.4, color="#8A8A8A", va="center")
ax.text(12.72, 0.28, "场景包可换：校园 / 企业 / 政务 / 售后（迁移）", fontsize=7.4, color="#8A8A8A", ha="right", va="center")

fig.savefig(r"E:\project\ppt\方案总览-v2.png", dpi=200, facecolor="white")
print("saved")
