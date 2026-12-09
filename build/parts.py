# -*- coding: utf-8 -*-
"""页面内可复用的「图解」组件。"""
import os
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE_DASH_STYLE
import theme as T

ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")


# ---------------------------------------------------------------- 神经网络
def neural_net(s, x, y, w, h, layers=(4, 6, 6, 2)):
    pad = 0.22
    xs = [x + pad + i * (w - 2 * pad) / (len(layers) - 1) for i in range(len(layers))]
    pts = []
    for li, n in enumerate(layers):
        if n == 1:
            ys = [y + h / 2]
        else:
            top, bot = y + 0.28, y + h - 0.28
            ys = [top + i * (bot - top) / (n - 1) for i in range(n)]
        pts.append([(xs[li], yy) for yy in ys])
    for li in range(len(layers) - 1):
        for (x1, y1) in pts[li]:
            for (x2, y2) in pts[li + 1]:
                T.seg(s, x1, y1, x2, y2, T.LINE, 0.5)
    for li, group in enumerate(pts):
        for (cx, cy) in group:
            col = T.BLUE if li == 0 else (T.ORANGE if li == len(layers) - 1 else T.INK)
            d = 0.135
            c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d / 2), Inches(cy - d / 2), Inches(d), Inches(d))
            c.fill.solid(); c.fill.fore_color.rgb = col
            c.line.color.rgb = T.PAPER; c.line.width = Pt(1)
            c.shadow.inherit = False


def pixel_grid(s, x, y, cell=0.36, gap=0.06):
    face = [
        ". . . . . . . .",
        ". . # # # # . .",
        ". # . . . . # .",
        "# . # . . # . #",
        "# . . . . . . #",
        "# . # . . # . #",
        ". # . # # . # .",
        ". . # # # # . .",
    ]
    for r, row in enumerate(face):
        for c, ch in enumerate(row.split(" ")):
            dark = ch == "#"
            T.rect(s, x + c * (cell + gap), y + r * (cell + gap), cell, cell,
                   fill=T.RGBColor(0x20, 0x30, 0x3F) if dark else T.RGBColor(0xE9, 0xEE, 0xF4), radius=0.03)


# ---------------------------------------------------------------- 终端窗口
def terminal(s, x, y, w, h, title="Windows PowerShell"):
    T.rect(s, x, y, w, h, fill=T.CODE_BG, radius=0.10)
    T.rect(s, x, y, w, 0.34, fill=T.CODE_BG_2, radius=0.10)
    T.rect(s, x, y + 0.26, w, 0.08, fill=T.CODE_BG_2)
    T.tx(s, x + 0.26, y + 0.02, w - 0.5, 0.30, title, size=8, color=T.CODE_CM, font=T.MONO,
         anchor=MSO_ANCHOR.MIDDLE, spc=40)
    return y + 0.34


def term_line(s, x, y, w, text, color=T.CODE_TX, size=9.6, prompt=False, prefix=""):
    if prompt:
        T.tx(s, x, y, 0.24, 0.3, "›", size=size + 1, color=T.ORANGE, font=T.MONO, bold=True)
        T.tx(s, x + 0.24, y, w - 0.3, 0.3, text, size=size, color=color, font=T.MONO, line_spacing=1.5)
    else:
        T.tx(s, x, y, w, 0.3, text, size=size, color=color, font=T.MONO, line_spacing=1.5)
    return y + 0.34


# ---------------------------------------------------------------- 检测框
def detection_mock(s, x, y, w, h):
    T.rect(s, x, y, w, h, fill=T.WARM_2, radius=0.06)
    T.tx(s, x + 0.22, y + 0.16, 2.0, 0.24, "教室里的一帧画面", size=8.5, color=T.MUTE, spc=60)

    bx, by, bw, bh = x + 0.55, y + 0.62, 2.45, h - 1.15
    T.rect(s, bx, by, bw, bh, fill=None, line=T.ORANGE, lw=2.0)
    T.rect(s, bx - 0.02, by - 0.30, 1.46, 0.30, fill=T.ORANGE, radius=0.04)
    T.tx(s, bx + 0.06, by - 0.30, 1.4, 0.30, "person 0.87", size=9.5, color=T.PAPER, bold=True,
         font=T.MONO, anchor=MSO_ANCHOR.MIDDLE)

    dx, dy, dw, dh = x + 3.28, y + 1.05, 1.40, 1.16
    T.rect(s, dx, dy, dw, dh, fill=None, line=T.FAINT, lw=1.0, dash=MSO_LINE_DASH_STYLE.DASH)
    T.rect(s, dx - 0.02, dy - 0.28, 1.14, 0.28, fill=T.FAINT, radius=0.04)
    T.tx(s, dx + 0.05, dy - 0.28, 1.1, 0.28, "chair 0.31", size=9, color=T.PAPER, bold=True,
         font=T.MONO, anchor=MSO_ANCHOR.MIDDLE)
    T.tx(s, x + 0.22, y + h - 0.42, w - 0.44, 0.28, "虚线框 = 置信度低于阈值，被过滤掉了", size=8.5, color=T.MUTE)


# ---------------------------------------------------------------- 流水线
def flow_row(s, x, y, w, nodes, h=1.42, gap=0.34):
    n = len(nodes)
    bw = (w - gap * (n - 1)) / n
    for i, (code, name, sub) in enumerate(nodes):
        bx = x + i * (bw + gap)
        T.rect(s, bx, y, bw, h, fill=T.PAPER, line=T.LINE, lw=0.75, radius=0.07)
        T.tx(s, bx + 0.18, y + 0.16, bw - 0.3, 0.22, code, size=8, color=T.FAINT, font=T.MONO, spc=100)
        T.tx(s, bx + 0.18, y + 0.48, bw - 0.3, 0.34, name, size=16, color=T.INK, bold=True)
        T.tx(s, bx + 0.18, y + h - 0.42, bw - 0.3, 0.24, sub, size=8.5, color=T.MUTE)
        if i < n - 1:
            ax = bx + bw + 0.06
            T.seg(s, ax, y + h / 2, ax + gap - 0.14, y + h / 2, T.LINE, 0.75)
            tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(ax + gap - 0.17), Inches(y + h / 2 - 0.055),
                                     Inches(0.12), Inches(0.11))
            tri.rotation = 90
            tri.fill.solid(); tri.fill.fore_color.rgb = T.FAINT; tri.line.fill.background()
            tri.shadow.inherit = False


# ---------------------------------------------------------------- 概率条
def token_bars(s, x, y, w, tokens, probs, bar_h=0.17, row=0.50):
    cy = y
    for (t, p) in zip(tokens, probs):
        T.tx(s, x, cy - 0.02, 0.52, 0.3, t, size=13, color=T.INK, bold=True, align=PP_ALIGN.RIGHT)
        T.rect(s, x + 0.62, cy + 0.02, w - 1.36, bar_h, fill=T.WARM_2, radius=bar_h / 2)
        fw = max(0.06, (w - 1.36) * p)
        T.rect(s, x + 0.62, cy + 0.02, fw, bar_h, fill=T.ORANGE if p >= 0.5 else T.FAINT, radius=bar_h / 2)
        T.tx(s, x + w - 0.68, cy - 0.02, 0.62, 0.3, f"{int(p*100)}%", size=10, color=T.MUTE,
             font=T.MONO, align=PP_ALIGN.RIGHT)
        cy += row
    return cy


def token_chips(s, x, y, tokens, active=None, size=13):
    cx = x
    for i, t in enumerate(tokens):
        tw = 0.34 + len(t) * (size * 0.0138 if any('\u4e00' <= ch <= '\u9fff' for ch in t) else size * 0.009)
        fill = T.INK if i == active else T.WARM_2
        col = T.PAPER if i == active else T.INK
        T.rect(s, cx, y, tw, 0.44, fill=fill, radius=0.06)
        T.tx(s, cx, y, tw, 0.44, t, size=size, color=col, bold=True, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE)
        cx += tw + 0.10
    return cx


# ---------------------------------------------------------------- 缺口示意
def gap_visual(s, x, y, w):
    h1 = 1.34
    T.rect(s, x, y, w, h1, fill=T.PAPER, line=T.BLUE, lw=1.25, radius=0.08)
    T.tx(s, x + 0.24, y + 0.18, w - 0.4, 0.24, "模型脑子里有的", size=9, color=T.BLUE, bold=True, spc=100)
    T.tx(s, x + 0.24, y + 0.50, w - 0.44, 0.66, "公开语料 · 维基百科 · 网页 · 书\n→ 关于“世界”的通用规律", size=12,
         color=T.INK_SOFT, line_spacing=1.45)

    T.tx(s, x + w / 2 - 0.5, y + h1 + 0.10, 1.0, 0.28, "✕ 缺口", size=9, color=T.RED, bold=True,
         align=PP_ALIGN.CENTER, spc=60)

    y2 = y + h1 + 0.44
    T.rect(s, x, y2, w, 1.34, fill=T.RED_T, line=T.RED, lw=1.0, radius=0.08, dash=MSO_LINE_DASH_STYLE.DASH)
    T.tx(s, x + 0.24, y2 + 0.18, w - 0.4, 0.24, "模型脑子里没有的", size=9, color=T.RED, bold=True, spc=100)
    T.tx(s, x + 0.24, y2 + 0.50, w - 0.44, 0.66, "我们班的课表 · 课程手册 · 社团章程\n→ 它只能靠“猜”，而猜 = 编", size=12,
         color=T.INK_SOFT, line_spacing=1.45)


# ---------------------------------------------------------------- 任务卡
def task_card(s, x, y, w, rows, footer):
    """按内容自动计算高度，返回卡片底部 y。"""
    heights = [0.94 if sub else 0.70 for (_, _, sub) in rows]
    h = 0.62 + sum(heights) + 0.62
    T.rect(s, x, y, w, h, fill=T.PAPER, line=T.LINE, lw=0.75, radius=0.08)
    T.rect(s, x, y, 0.07, h, fill=T.ORANGE)
    T.tx(s, x + 0.44, y + 0.28, 2.4, 0.24, "TASK CARD / 任务卡", size=8, color=T.FAINT, font=T.MONO, spc=100)
    cy = y + 0.64
    for (label, text, sub), rh in zip(rows, heights):
        T.tx(s, x + 0.44, cy + 0.02, 1.0, 0.3, label, size=10, color=T.ORANGE, bold=True, spc=60)
        T.tx(s, x + 1.50, cy - 0.04, w - 1.95, 0.34, text, size=14, color=T.INK, line_spacing=1.35)
        if sub:
            T.tx(s, x + 1.50, cy + 0.34, w - 1.95, 0.28, sub, size=9.5, color=T.MUTE)
        cy += rh
    T.hline(s, x + 0.44, y + h - 0.60, w - 0.88, T.LINE, 0.75)
    T.tx(s, x + 0.44, y + h - 0.44, w - 0.88, 0.3, footer, size=9.5, color=T.INK_SOFT, spc=20)
    return y + h


# ---------------------------------------------------------------- 假答案卡
def fake_answer(s, x, y, w, h):
    T.rect(s, x, y, w, h, fill=T.PAPER, line=T.LINE, lw=0.75, radius=0.08)
    T.tx(s, x + 0.28, y + 0.22, 1.4, 0.22, "你的提问", size=8.5, color=T.FAINT, spc=80)
    T.rect(s, x + 0.28, y + 0.48, w - 0.56, 0.52, fill=T.WARM, radius=0.06)
    T.tx(s, x + 0.42, y + 0.48, w - 0.84, 0.52, "推荐一本 2019 年出版、研究中学生 AI 教育的专著",
         size=10, color=T.INK_SOFT, anchor=MSO_ANCHOR.MIDDLE)
    T.tx(s, x + 0.28, y + 1.18, 1.4, 0.22, "它的回答", size=8.5, color=T.FAINT, spc=80)
    T.tx(s, x + 0.28, y + 1.44, w - 0.56, 1.9,
         "《中小学人工智能教育实践》\n作者：李明远　出版：教育科学出版社（2019）\nISBN：978-7-5191-2317-6\n\n"
         "该书系统梳理了项目式学习在 AI 课程中的落地路径……",
         size=10, color=T.INK_SOFT, line_spacing=1.55)
    stamp = s.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x + w - 1.62), Inches(y + h - 0.92),
                               Inches(1.34), Inches(0.46))
    stamp.adjustments[0] = 0.10
    stamp.fill.background()
    stamp.line.color.rgb = T.RED; stamp.line.width = Pt(2.0)
    stamp.rotation = -7
    stamp.shadow.inherit = False
    T.tx(s, x + w - 1.62, y + h - 0.90, 1.34, 0.44, "查无此书", size=13, color=T.RED, bold=True,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spc=80)


# ---------------------------------------------------------------- 小流程图
def mini_flow(s, x, y, w, items, h=0.62, gap=0.26):
    cy = y
    for i, (step, name) in enumerate(items):
        T.rect(s, x, cy, w, h, fill=T.PAPER, line=T.LINE, lw=0.75, radius=0.06)
        T.tx(s, x + 0.16, cy, 0.4, h, step, size=9, color=T.ORANGE, bold=True, font=T.MONO,
             anchor=MSO_ANCHOR.MIDDLE)
        T.tx(s, x + 0.52, cy, w - 0.66, h, name, size=11, color=T.INK, anchor=MSO_ANCHOR.MIDDLE)
        if i < len(items) - 1:
            T.seg(s, x + w / 2, cy + h, x + w / 2, cy + h + gap - 0.06, T.LINE, 0.75)
        cy += h + gap
    return cy
