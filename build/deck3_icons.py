# -*- coding: utf-8 -*-
"""一套统一的线性图标：把链路七段画出来，而不是全靠文字

每个图标都画在一个圆角方片里（chip），线宽 1.2–1.4 pt，只用一个强调色。
学生不需要读字，先看形状就知道这一段在做什么。
"""
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.text import PP_ALIGN
from pptx.util import Pt

from deck3_theme import (
    PANEL, PANEL_3, LINE, TX, TX3, TX4, LIME, TEAL, RUST, BG, MONO,
    rect, dot, seg, tx,
)

STAGE_COLOR = {
    "语音": TEAL,
    "SKILL": LIME,
    "Function Calling": LIME,
    "MCP / CLI": TEAL,
    "事实": TX3,
    "答复": LIME,
    "守门": RUST,
}

STAGE_ICON = {
    "语音": "voice",
    "SKILL": "skill",
    "Function Calling": "call",
    "MCP / CLI": "plug",
    "事实": "db",
    "答复": "bubble",
    "守门": "shield",
}


# ---------------------------------------------------------------- 单个图标
def _voice(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    bars = (0.34, 0.60, 1.0, 0.54, 0.26)
    bw = w * 0.10
    for i, k in enumerate(bars):
        bh = max(h * k, bw)
        bx = x + m + i * (w - bw) / (len(bars) - 1)
        rect(s, bx, y + (sz - bh) / 2, bw, bh, fill=c, radius=bw / 2)


def _skill(s, x, y, sz, c):
    m = sz * 0.21
    w, h = sz - 2 * m, sz - 2 * m
    rect(s, x + m, y + m + h * 0.12, w, h * 0.88, fill=None, line=c, lw=1.2, radius=sz * 0.05)
    rect(s, x + m + w * 0.16, y + m + h * 0.34, w * 0.52, h * 0.055, fill=c, radius=h * 0.03)
    rect(s, x + m + w * 0.16, y + m + h * 0.52, w * 0.38, h * 0.055, fill=c, radius=h * 0.03)
    rect(s, x + m + w * 0.60, y + m, w * 0.24, h * 0.12, fill=c, radius=h * 0.05)


def _call(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    rect(s, x + m, y + m + h * 0.08, w, h * 0.84, fill=None, line=c, lw=1.2, radius=sz * 0.06)
    dot(s, x + m + w * 0.16, y + m + h * 0.30, w * 0.08, c)
    rect(s, x + m + w * 0.30, y + m + h * 0.26, w * 0.44, h * 0.06, fill=c, radius=h * 0.03)
    rect(s, x + m + w * 0.16, y + m + h * 0.50, w * 0.60, h * 0.06, fill=c, radius=h * 0.03)
    rect(s, x + m + w * 0.16, y + m + h * 0.66, w * 0.36, h * 0.06, fill=c, radius=h * 0.03)


def _plug(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    # 插头两个脚
    rect(s, x + m + w * 0.30, y + m, w * 0.07, h * 0.20, fill=c, radius=w * 0.03)
    rect(s, x + m + w * 0.63, y + m, w * 0.07, h * 0.20, fill=c, radius=w * 0.03)
    # 插头身体
    rect(s, x + m + w * 0.18, y + m + h * 0.20, w * 0.64, h * 0.34,
         fill=None, line=c, lw=1.2, radius=sz * 0.05)
    # 线缆
    seg(s, x + m + w * 0.50, y + m + h * 0.54, x + m + w * 0.50, y + m + h * 0.74, c, 1.2)
    seg(s, x + m + w * 0.50, y + m + h * 0.74, x + m + w * 0.78, y + m + h * 0.74, c, 1.2)
    dot(s, x + m + w * 0.82, y + m + h * 0.74, w * 0.10, c)


def _db(s, x, y, sz, c):
    m = sz * 0.22
    w, h = sz - 2 * m, sz - 2 * m
    can = s.shapes.add_shape(MSO_SHAPE.CAN, int((x + m) * 914400), int((y + m) * 914400),
                             int(w * 914400), int(h * 914400))
    can.fill.background()
    can.line.color.rgb = c
    can.line.width = Pt(1.2)
    can.shadow.inherit = False
    try:
        can.adjustments[0] = 0.28
    except Exception:
        pass
    seg(s, x + m, y + m + h * 0.52, x + m + w, y + m + h * 0.52, c, 1.0)


def _bubble(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    rect(s, x + m, y + m + h * 0.06, w, h * 0.66, fill=None, line=c, lw=1.2, radius=sz * 0.07)
    tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                             int((x + m + w * 0.14) * 914400), int((y + m + h * 0.62) * 914400),
                             int(w * 0.24 * 914400), int(h * 0.26 * 914400))
    tri.rotation = 180
    tri.fill.solid()
    tri.fill.fore_color.rgb = PANEL_3
    tri.line.color.rgb = c
    tri.line.width = Pt(1.2)
    tri.shadow.inherit = False
    seg(s, x + m + w * 0.20, y + m + h * 0.24, x + m + w * 0.80, y + m + h * 0.24, c, 1.4)
    seg(s, x + m + w * 0.20, y + m + h * 0.42, x + m + w * 0.58, y + m + h * 0.42, c, 1.0)


def _shield(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    rect(s, x + m, y + m, w, h * 0.56, fill=None, line=c, lw=1.2, radius=sz * 0.05)
    tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE,
                             int((x + m) * 914400), int((y + m + h * 0.52) * 914400),
                             int(w * 914400), int(h * 0.48 * 914400))
    tri.rotation = 180
    tri.fill.solid()
    tri.fill.fore_color.rgb = PANEL_3
    tri.line.color.rgb = c
    tri.line.width = Pt(1.2)
    tri.shadow.inherit = False
    # 勾
    seg(s, x + m + w * 0.30, y + m + h * 0.36, x + m + w * 0.46, y + m + h * 0.50, c, 1.6)
    seg(s, x + m + w * 0.46, y + m + h * 0.50, x + m + w * 0.72, y + m + h * 0.22, c, 1.6)


def _terminal(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    rect(s, x + m, y + m + h * 0.08, w, h * 0.84, fill=None, line=c, lw=1.2, radius=sz * 0.05)
    seg(s, x + m + w * 0.18, y + m + h * 0.32, x + m + w * 0.34, y + m + h * 0.44, c, 1.4)
    seg(s, x + m + w * 0.34, y + m + h * 0.44, x + m + w * 0.18, y + m + h * 0.56, c, 1.4)
    seg(s, x + m + w * 0.42, y + m + h * 0.56, x + m + w * 0.60, y + m + h * 0.56, c, 1.4)


def _human(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    dot(s, x + m + w * 0.50, y + m + h * 0.26, w * 0.26, c)
    arc = s.shapes.add_shape(MSO_SHAPE.ARC,
                             int((x + m + w * 0.14) * 914400), int((y + m + h * 0.40) * 914400),
                             int(w * 0.72 * 914400), int(h * 0.62 * 914400))
    arc.fill.background()
    arc.line.color.rgb = c
    arc.line.width = Pt(1.3)
    arc.shadow.inherit = False
    try:
        arc.adjustments[0] = 180.0
        arc.adjustments[1] = 0.0
    except Exception:
        pass


def _doc(s, x, y, sz, c):
    m = sz * 0.22
    w, h = sz - 2 * m, sz - 2 * m
    doc = s.shapes.add_shape(MSO_SHAPE.FLOWCHART_DOCUMENT,
                             int((x + m) * 914400), int((y + m) * 914400),
                             int(w * 914400), int(h * 914400))
    doc.fill.background()
    doc.line.color.rgb = c
    doc.line.width = Pt(1.2)
    doc.shadow.inherit = False


def _folder(s, x, y, sz, c):
    m = sz * 0.20
    w, h = sz - 2 * m, sz - 2 * m
    rect(s, x + m + w * 0.04, y + m + h * 0.16, w * 0.38, h * 0.16, fill=c, radius=h * 0.04)
    rect(s, x + m, y + m + h * 0.26, w, h * 0.56, fill=None, line=c, lw=1.2, radius=sz * 0.04)


DRAW = {
    "voice": _voice, "skill": _skill, "call": _call, "plug": _plug,
    "db": _db, "bubble": _bubble, "shield": _shield, "terminal": _terminal,
    "human": _human, "doc": _doc, "folder": _folder,
}


# ---------------------------------------------------------------- 图标片
def icon(s, x, y, sz, name, color, chip=True, fill=PANEL_3):
    """画一个图标片：chip 底 + 描边图标。"""
    if chip:
        rect(s, x, y, sz, sz, fill=fill, line=LINE, lw=0.75, radius=sz * 0.24)
    DRAW[name](s, x, y, sz, color)


def stage_icon(s, x, y, sz, stage, chip=True):
    name = STAGE_ICON.get(stage, "call")
    color = STAGE_COLOR.get(stage, TX3)
    icon(s, x, y, sz, name, color, chip=chip)
    return color


# ---------------------------------------------------------------- 链条
def chain_with_icons(s, x, y, w, h, active=None, stages=("语音", "SKILL", "Function Calling",
                                                         "MCP / CLI", "事实", "答复", "守门"),
                     detail=None, gap=0.30, icon_sz=0.46):
    """七段带图标的链：图标 + 名称 + 产物。"""
    n = len(stages)
    node_w = (w - gap * (n - 1)) / n
    cx = x
    for i, name in enumerate(stages, 1):
        on = (active == i)
        rect(s, cx, y, node_w, h, fill=(PANEL_3 if on else PANEL_3), line=(LIME if on else LINE),
             lw=(1.1 if on else 0.75), radius=0.10)
        col = stage_icon(s, cx + (node_w - icon_sz) / 2, y + 0.20, icon_sz, name)
        tx(s, cx + 0.06, y + 0.76, node_w - 0.12, 0.30, name, size=(11.4 if len(name) <= 6 else 9.4),
           color=TX, bold=True, align=PP_ALIGN.CENTER, line_spacing=1.05)
        tx(s, cx + 0.06, y + 0.76 + 0.30, node_w - 0.12, 0.24, f"0{i}", size=7.0, color=TX4,
           font=MONO, align=PP_ALIGN.CENTER)
        if detail:
            tx(s, cx + 0.08, y + h - 0.40, node_w - 0.16, 0.34, detail.get(name, ""),
               size=7.2, color=TX3, align=PP_ALIGN.CENTER, line_spacing=1.2)
        if i < n:
            tx(s, cx + node_w - 0.02, y + h / 2 - 0.20, gap + 0.04, 0.40, "›", size=16,
               color=TX4, align=PP_ALIGN.CENTER)
        cx += node_w + gap
    return y + h
