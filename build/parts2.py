# -*- coding: utf-8 -*-
"""链路课件组件：流水线、检索、时延、对话卡。"""
import os
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE_DASH_STYLE
import theme2 as U

A = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets2")


def arrow(s, x, y, w, color=U.LINE):
    ln = s.shapes.add_connector(1, Inches(x), Inches(y), Inches(x + w - 0.10), Inches(y))
    ln.line.color.rgb = color
    ln.line.width = Pt(1.0)
    tri = s.shapes.add_shape(MSO_SHAPE.ISOSCELES_TRIANGLE, Inches(x + w - 0.12), Inches(y - 0.055),
                             Inches(0.12), Inches(0.11))
    tri.rotation = 90
    tri.fill.solid(); tri.fill.fore_color.rgb = color; tri.line.fill.background()
    tri.shadow.inherit = False


def pipeline(s, x, y, w, h=1.42, active=None, gap=0.30, times=None):
    """五段链路：麦克风 → 识别 → 检索 → 大模型 → 播报。active 从 1 开始。"""
    nodes = [("01", "麦克风", "声音"), ("02", "语音识别", "文字"),
             ("03", "检索", "资料片段"), ("04", "大模型", "回答"), ("05", "播报", "声音")]
    n = len(nodes)
    bw = (w - gap * (n - 1)) / n
    for i, (code, name, sub) in enumerate(nodes, 1):
        if times:
            sub = sub + " · " + times[i - 1]
        bx = x + (i - 1) * (bw + gap)
        on = (active == i)
        U.rect(s, bx, y, bw, h, fill=U.BLUE_T if on else U.PAPER,
               line=U.BLUE if on else U.LINE, lw=1.25 if on else 0.75, radius=0.07)
        U.tx(s, bx + 0.16, y + 0.14, bw - 0.3, 0.22, code, size=7.5,
             color=U.BLUE if on else U.FAINT, font=U.MONO, spc=100)
        U.tx(s, bx + 0.16, y + 0.42, bw - 0.3, 0.34, name, size=14.5, color=U.INK, bold=True)
        U.tx(s, bx + 0.16, y + h - 0.36, bw - 0.3, 0.24, sub, size=8,
             color=U.BLUE if on else U.MUTE)
        if i < n:
            arrow(s, bx + bw + 0.05, y + h / 2, gap - 0.06, U.BLUE if on else U.FAINT)


def vad_figure(s, x, y, w):
    path = os.path.join(A, "vad.png")
    from PIL import Image
    with Image.open(path) as im:
        r = im.size[0] / im.size[1]
    s.shapes.add_picture(path, Inches(x), Inches(y), width=Inches(w), height=Inches(w / r))
    return w / r


def score_bars(s, x, y, w, rows, max_score=1.0, row_h=0.54, highlight=0):
    """检索分数条：rows = [(标签, 分数, 摘要), ...]"""
    cy = y
    for i, (label, sc, digest) in enumerate(rows):
        on = (i == highlight)
        U.tx(s, x, cy, 0.9, 0.26, f"{sc:.2f}", size=11, color=U.BLUE if on else U.MUTE,
             bold=on, font=U.MONO)
        U.rect(s, x + 0.62, cy + 0.04, w - 0.98, 0.13, fill=U.WARM_2, radius=0.065)
        U.rect(s, x + 0.62, cy + 0.04, max(0.05, (w - 0.98) * sc / max_score), 0.13,
               fill=U.BLUE if on else U.BLUE_MID, radius=0.065)
        U.tx(s, x + 0.62, cy + 0.22, w - 0.7, 0.24, label + "　" + digest, size=8.2,
             color=U.INK_SOFT if on else U.MUTE)
        cy += row_h
    return cy


def space(s, x, y, w, h):
    """向量空间示意：资料点 + 问题点 + 近邻圈。"""
    import random
    random.seed(9)
    U.rect(s, x, y, w, h, fill=U.WARM, radius=0.06)
    pts = []
    for _ in range(26):
        px = x + 0.25 + random.random() * (w - 0.5)
        py = y + 0.25 + random.random() * (h - 0.5)
        pts.append((px, py))
    qx, qy = x + w * 0.62, y + h * 0.42
    near = sorted(pts, key=lambda p: (p[0] - qx) ** 2 + (p[1] - qy) ** 2)[:3]
    ring = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(qx - 0.86), Inches(qy - 0.70),
                              Inches(1.72), Inches(1.40))
    ring.fill.background(); ring.line.color.rgb = U.BLUE_MID; ring.line.width = Pt(1.0)
    ring.line.dash_style = MSO_LINE_DASH_STYLE.DASH
    ring.shadow.inherit = False
    for (px, py) in pts:
        d = 0.075
        if (px, py) in near:
            c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px - d), Inches(py - d), Inches(2 * d), Inches(2 * d))
            c.fill.solid(); c.fill.fore_color.rgb = U.BLUE
        else:
            c = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px - d), Inches(py - d), Inches(2 * d), Inches(2 * d))
            c.fill.solid(); c.fill.fore_color.rgb = U.RGBColor(0xC5, 0xCE, 0xDB)
        c.line.fill.background(); c.shadow.inherit = False
    q = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(qx - 0.11), Inches(qy - 0.11), Inches(0.22), Inches(0.22))
    q.fill.solid(); q.fill.fore_color.rgb = U.ORANGE; q.line.color.rgb = U.PAPER; q.line.width = Pt(1.5)
    q.shadow.inherit = False
    U.tx(s, qx - 0.42, qy + 0.16, 0.9, 0.24, "你的问题", size=8, color=U.ORANGE, bold=True,
         align=PP_ALIGN.CENTER)
    U.tx(s, x + 0.20, y + h - 0.34, w - 0.4, 0.24, "每个点 = 资料里的一段话", size=8, color=U.MUTE)


def latency_rows(s, x, y, w, rows, max_v=1.0, row_h=0.90):
    """时延明细：rows = [(名称, 数值文本, 比例, 颜色, 说明)]"""
    cy = y
    for name, val_text, ratio, color, note in rows:
        U.tx(s, x, cy, 2.5, 0.28, name, size=9.5, color=U.INK, bold=True)
        U.tx(s, x + w - 1.05, cy, 1.0, 0.28, val_text, size=10, color=color, font=U.MONO,
             align=PP_ALIGN.RIGHT)
        U.rect(s, x + 1.95, cy + 0.06, w - 3.15, 0.15, fill=U.WARM_2, radius=0.075)
        if ratio > 0:
            U.rect(s, x + 1.95, cy + 0.06, max(0.10, (w - 3.15) * ratio / max_v), 0.15,
                   fill=color, radius=0.075)
        else:
            for k in range(7):
                U.rect(s, x + 1.95 + k * 0.20, cy + 0.06, 0.11, 0.15, fill=color, radius=0.02)
        U.tx(s, x + 1.95, cy + 0.25, w - 3.2, 0.24, note, size=8, color=U.MUTE)
        cy += row_h
    return cy


def chat_card(s, x, y, w, h):
    """一问一答的卡片：问题 + 回答 + 依据 + 来源。"""
    U.rect(s, x, y, w, h, fill=U.PAPER, line=U.LINE, lw=0.75, radius=0.07)
    U.tx(s, x + 0.24, y + 0.18, 1.2, 0.22, "你问", size=8, color=U.FAINT, spc=60)
    U.rect(s, x + 0.24, y + 0.42, w - 0.48, 0.46, fill=U.BLUE_T, radius=0.06)
    U.tx(s, x + 0.36, y + 0.42, w - 0.7, 0.46, "我们班周几上人工智能课？", size=10,
         color=U.BLUE_D, anchor=MSO_ANCHOR.MIDDLE)
    U.tx(s, x + 0.24, y + 1.02, 1.2, 0.22, "它答", size=8, color=U.FAINT, spc=60)
    U.tx(s, x + 0.24, y + 1.24, w - 0.48, 0.62, "每周二下午第二节，在科创楼 302 机房。", size=10,
         color=U.INK, line_spacing=1.45)
    U.hline(s, x + 0.24, y + 1.92, w - 0.48, U.LINE, 0.75)
    U.tx(s, x + 0.24, y + 2.02, 1.2, 0.22, "依据", size=8, color=U.FAINT, spc=60)
    U.tx(s, x + 0.24, y + 2.24, w - 0.48, 0.6,
         "“本学期人工智能课安排在每周二下午第二节，地点是科创楼 302 机房。”", size=8.6,
         color=U.INK_SOFT, line_spacing=1.4)
    U.tx(s, x + 0.24, y + h - 0.36, w - 0.48, 0.24, "来源：班级课程手册.md · 第 2 块 · 相似度 0.68", size=7.5,
         color=U.MUTE, font=U.MONO)


def chunk_flow(s, x, y, w):
    """一页资料 → 6 张卡片。"""
    U.rect(s, x, y + 0.42, 2.05, 2.30, fill=U.PAPER, line=U.LINE, lw=0.75, radius=0.05)
    U.tx(s, x + 0.18, y + 0.54, 1.7, 0.24, "班级课程手册.md", size=8, color=U.MUTE, font=U.MONO)
    for i in range(6):
        yy = y + 0.84 + i * 0.28
        U.tx(s, x + 0.18, yy, 1.7, 0.22, f"## {['课程与事务','课程安排','成绩构成','社团活动','请假考勤','常用信息'][i]}",
             size=6.5, color=U.FAINT, font=U.MONO)
    arrow(s, x + 2.12, y + 1.55, 0.42, U.FAINT)
    for i in range(6):
        cx = x + 2.62 + (i % 3) * 1.30
        cy = y + 0.30 + (i // 3) * 1.24
        U.rect(s, cx, cy, 1.18, 1.06, fill=U.PAPER, line=U.BLUE_MID, lw=0.75, radius=0.05)
        U.tx(s, cx + 0.10, cy + 0.08, 1.0, 0.20, f"#{i + 1}", size=7, color=U.BLUE, font=U.MONO, bold=True)
        for k in range(5):
            U.rect(s, cx + 0.12, cy + 0.34 + k * 0.13, 0.86 - (k % 3) * 0.14, 0.045,
                   fill=U.RGBColor(0xD8, 0xDF, 0xE8))
    U.tx(s, x + 2.62, y + 2.74, 3.9, 0.24, "6 个知识点 → 6 块，每块带【标题】", size=8, color=U.MUTE)


def deco_strip(s, path, h=1.35, alpha=0.16, y=None):
    """页底装饰条：把图片裁成一条，降低透明度。"""
    from PIL import Image
    from pptx.util import Inches
    from pptx.oxml.ns import qn
    from pptx.oxml.xmlchemy import OxmlElement
    with Image.open(path) as im:
        ratio = im.size[0] / im.size[1]
    w = 13.333
    full_h = w / ratio
    crop = max(0.0, 1 - h / full_h)
    if y is None:
        y = 7.5 - h
    pic = s.shapes.add_picture(path, Inches(-0.02), Inches(y), width=Inches(w + 0.04),
                               height=Inches(h))
    if crop > 0:
        pic.crop_top = crop / 2
        pic.crop_bottom = crop / 2
    blip = pic._element.blipFill.blip
    a = OxmlElement("a:alphaModFix")
    a.set("amt", str(int(alpha * 100000)))
    blip.append(a)
    return pic
