# -*- coding: utf-8 -*-
"""视觉系统 v2：产品链路风（蓝色主色 + 阶段进度）。面向非计算机专业学生。"""
import os

from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE
from pptx.enum.dml import MSO_LINE_DASH_STYLE
import theme as T

# ------------------------------------------------------------------ 色板
INK       = T.INK
INK_SOFT  = T.INK_SOFT
MUTE      = T.MUTE
FAINT     = T.FAINT
PAPER     = T.PAPER
WARM      = RGBColor(0xF5, 0xF7, 0xFA)
WARM_2    = RGBColor(0xEE, 0xF1, 0xF6)
LINE      = RGBColor(0xE2, 0xE6, 0xEC)
DARK      = RGBColor(0x0D, 0x11, 0x17)

BLUE      = RGBColor(0x2F, 0x6D, 0xF6)
BLUE_D    = RGBColor(0x1D, 0x4E, 0xD8)
BLUE_T    = RGBColor(0xEB, 0xF1, 0xFE)
BLUE_MID  = RGBColor(0x6D, 0x93, 0xF0)
ORANGE    = T.ORANGE
ORANGE_T  = T.ORANGE_T
RED       = T.RED
RED_T     = T.RED_T
GREEN     = T.GREEN
GREEN_T   = T.GREEN_T
CODE_BG   = T.CODE_BG
CODE_TX   = T.CODE_TX

CJK = T.CJK
MONO = T.MONO
LAT = T.LAT
W, H = T.W, T.H
ML, MR = T.ML, T.MR
CW = T.CW

HERE = os.path.dirname(os.path.abspath(__file__))
WAVE = os.path.join(HERE, "assets", "wave.png")
SPEC = os.path.join(HERE, "assets2", "spectro_dark.png")

STAGES = ["输入", "识别", "检索", "回答"]

tx = T.tx
rect = T.rect
hline = T.hline
vline = T.vline
seg = T.seg
notes = T.notes
code_panel_src = T.code_panel_src


# ------------------------------------------------------------------ 页框
def stage_chip(s, x, y, idx, name, color=BLUE, bg=BLUE_T):
    """阶段小标签：01 / 语音输入"""
    if not idx:
        w = T.text_w(name, 9.5) + 0.46
        rect(s, x, y, w, 0.30, fill=bg, radius=0.15)
        tx(s, x, y - 0.005, w, 0.30, name, size=9.5, color=color, bold=True, spc=40,
           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        return w
    label = f"0{idx}"
    w_num = 0.42
    w = 0.30 + 0.22 + T.text_w(name, 9.5) + 0.20
    rect(s, x, y, w, 0.30, fill=bg, radius=0.15)
    tx(s, x + 0.09, y - 0.005, w_num, 0.30, label, size=8.5, color=color, bold=True, font=MONO,
       anchor=MSO_ANCHOR.MIDDLE)
    tx(s, x + 0.45, y - 0.005, w - 0.5, 0.30, name, size=9.5, color=color, bold=True, spc=40,
       anchor=MSO_ANCHOR.MIDDLE)
    return w


def progress(s, page, stage_idx=None, y=6.98):
    """页脚：四段链路进度 + 页码。"""
    x = ML
    for i, name in enumerate(STAGES, 1):
        on = (stage_idx == i)
        col = BLUE if on else RGBColor(0xB9, 0xC2, 0xCE)
        d = 0.055
        rect(s, x, y + 0.11, d, d, fill=col, radius=d / 2)
        tx(s, x + 0.12, y, 0.62, 0.24, f"0{i} {name}", size=7.5, color=col, bold=on,
           font=CJK, spc=20)
        x += 0.88
    tx(s, W - MR - 0.7, H - 0.52, 0.7, 0.24, f"{page:02d}", size=9.5, color=MUTE,
       font=LAT, align=PP_ALIGN.RIGHT, spc=40)


def page_frame(s, stage_idx, stage_name, label, page, chip_override=None):
    if chip_override is not None:
        stage_chip(s, ML, 0.50, chip_override[0], chip_override[1])
    elif stage_idx:
        stage_chip(s, ML, 0.50, stage_idx, stage_name)
    else:
        rect(s, ML, 0.585, 0.26, 0.055, fill=BLUE)
        tx(s, ML + 0.40, 0.505, 6.4, 0.24, stage_name, size=10, color=BLUE, bold=True, spc=150)
    tx(s, W - MR - 4.4, 0.505, 4.4, 0.24, label, size=8.5, color=MUTE, align=PP_ALIGN.RIGHT, spc=50)
    hline(s, ML, 0.86, CW, LINE, 0.75)
    progress(s, page, stage_idx)


def title_block(s, title, lead=None, y=1.06, size=30, lead_size=15, lead_gap=0.82):
    tx(s, ML, y, CW, 0.62, title, size=size, color=INK, bold=True, line_spacing=1.18)
    if lead:
        tx(s, ML, y + lead_gap, CW - 0.3, 0.6, lead, size=lead_size, color=INK_SOFT, line_spacing=1.55)


def rows(s, x, y, w, items, row_h=0.92, size=15.5, sub_size=11.5, sep=True, marker="num",
         num_color=BLUE):
    cy = y
    for i, it in enumerate(items, 1):
        main, sub = (it if isinstance(it, tuple) else (it, ""))
        if marker == "num":
            tx(s, x, cy + 0.02, 0.5, 0.28, f"0{i}", size=10.5, color=num_color, bold=True, font=LAT, spc=30)
            tx_x = x + 0.52
        elif marker == "dash":
            rect(s, x, cy + 0.19, 0.18, 0.04, fill=num_color)
            tx_x = x + 0.36
        else:
            tx_x = x
        # 有副句时，主句必须能一行放下，否则会压住副句
        m_size = size
        if sub:
            avail = w - (tx_x - x) - 0.06
            plain = main.replace("<b>", "").replace("</b>", "").replace("<code>", "").replace("</code>", "")
            while m_size > 11.0 and T.text_w(plain, m_size) > avail:
                m_size -= 0.5
        tx(s, tx_x, cy - 0.03, w - (tx_x - x), 0.40, main, size=m_size, color=INK, line_spacing=1.4)
        if sub:
            tx(s, tx_x, cy + 0.38, w - (tx_x - x), 0.30, sub, size=sub_size, color=MUTE, line_spacing=1.3)
        if sep and i < len(items):
            hline(s, x, cy + row_h - 0.16, w, LINE, 0.75)
        cy += row_h
    return cy


def kv_table(s, x, y, w, heads, rows_data, widths, head_color=MUTE, row_h=0.52, size=10.5,
             head_size=8.5, zebra=False, mono_first=True, colors=None):
    cx = x
    for hd, cwid in zip(heads, widths):
        tx(s, cx, y, cwid - 0.1, 0.26, hd, size=head_size, color=head_color, bold=True, spc=50)
        cx += cwid
    hline(s, x, y + 0.30, w, INK, 1.0)
    cy = y + 0.38
    for ri, row in enumerate(rows_data):
        if zebra and ri % 2 == 1:
            rect(s, x, cy - 0.06, w, row_h, fill=WARM, radius=0.02)
        cx = x
        for ci, (val, cwid) in enumerate(zip(row, widths)):
            col = INK
            if colors and colors.get(ri):
                col = colors[ri]
            tx(s, cx + 0.06, cy + 0.10, cwid - 0.16, row_h - 0.14, val, size=size, color=col,
               font=MONO if (mono_first and ci == 0) else CJK, line_spacing=1.3)
            cx += cwid
        cy += row_h
    hline(s, x, cy - 0.02, w, LINE, 0.75)
    return cy


def kv_panel(s, x, y, w, h, title=None, fill=WARM, radius=0.08):
    rect(s, x, y, w, h, fill=fill, radius=radius)
    if title:
        tx(s, x + 0.26, y + 0.18, w - 0.5, 0.24, title, size=8.5, color=MUTE, spc=90)


def tip_band(s, x, y, w, text, color=ORANGE, bg=ORANGE_T, size=10.5, h=0.52):
    rect(s, x, y, w, h, fill=bg, radius=0.04)
    rect(s, x, y, 0.05, h, fill=color)
    tx(s, x + 0.28, y, w - 0.5, h, text, size=size, color=INK, anchor=MSO_ANCHOR.MIDDLE,
       line_spacing=1.3)


def note_band(s, x, y, w, text, color=INK, bg=RGBColor(0x11, 0x18, 0x22), h=0.56, size=11):
    rect(s, x, y, w, h, fill=bg, radius=0.05)
    tx(s, x + 0.32, y, w - 0.6, h, text, size=size, color=color, anchor=MSO_ANCHOR.MIDDLE,
       line_spacing=1.3)


# ------------------------------------------------------------------ 页面模板
def cover(prs, tag, title, sub, meta, top_right="AI 语音问答全链路 · 课堂实操", shot=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=DARK)

    tx(s, ML, 0.62, 6.2, 0.24, top_right, size=9, color=RGBColor(0x6B, 0x77, 0x86), spc=110)
    rect(s, ML, 1.62, 0.62, 0.06, fill=BLUE)
    tx(s, ML, 1.84, 7.2, 0.30, tag, size=11.5, color=BLUE_MID, bold=True, spc=100)
    tx(s, ML + 0.02, 2.28, 7.0, 2.3, title, size=52, color=RGBColor(0xFA, 0xFA, 0xF8), bold=True,
       line_spacing=1.14)
    tx(s, ML, 4.72, 6.15, 0.9, sub, size=13.5, color=RGBColor(0x9D, 0xA9, 0xB7), line_spacing=1.62)

    bx = ML
    for v, k in meta:
        vw = T.text_w(v, 12)
        kw = T.text_w(k, 10)
        pw = 0.28 + vw + 0.14 + kw + 0.24
        rect(s, bx, 6.24, pw, 0.44, fill=None, line=RGBColor(0x33, 0x3D, 0x49), lw=0.75, radius=0.22)
        tx(s, bx + 0.20, 6.24, vw + 0.06, 0.44, v, size=12, color=RGBColor(0xF2, 0xF4, 0xF7), bold=True,
           anchor=MSO_ANCHOR.MIDDLE)
        tx(s, bx + 0.28 + vw, 6.24, kw + 0.1, 0.44, k, size=10, color=RGBColor(0x83, 0x90, 0x9E),
           anchor=MSO_ANCHOR.MIDDLE)
        bx += pw + 0.14

    # 右侧：产品截图卡（没有截图时退回时间轴）
    if shot:
        from PIL import Image as _Im
        with _Im.open(shot) as im:
            ratio = im.size[0] / im.size[1]
        iw = 4.86
        ih = iw / ratio
        ch = ih + 0.34
        cy = 3.10 - ch / 2
        rect(s, 7.24, cy - 0.12, iw + 0.24, ch + 0.24, fill=BLUE, alpha=0.12, radius=0.16)
        rect(s, 7.36, cy, iw + 0.14, ch, fill=PAPER, radius=0.09)
        rect(s, 7.36, cy, iw + 0.14, 0.30, fill=RGBColor(0x13, 0x18, 0x1F), radius=0.09)
        rect(s, 7.36, cy + 0.18, iw + 0.14, 0.12, fill=RGBColor(0x13, 0x18, 0x1F))
        for i, c in enumerate((RGBColor(0x3B, 0x44, 0x50),) * 3):
            rect(s, 7.52 + i * 0.16, cy + 0.10, 0.07, 0.07, fill=c, radius=0.035)
        tx(s, 8.02, cy + 0.01, 2.6, 0.28, "127.0.0.1:8770", size=7, color=RGBColor(0x7C, 0x88, 0x96),
           font=MONO, anchor=MSO_ANCHOR.MIDDLE)
        s.shapes.add_picture(shot, Inches(7.43), Inches(cy + 0.34), width=Inches(iw),
                             height=Inches(ih))
        tx(s, 7.36, cy + ch + 0.16, 5.0, 0.24, "↑ 真实界面：问一句，答一句，下面带依据", size=7.5,
           color=RGBColor(0x6E, 0x7C, 0x8A), spc=20)
        tx(s, W - MR - 2.0, H - 0.60, 2.0, 0.24, "2026 · 2 × 40 MIN", size=8,
           color=RGBColor(0x54, 0x60, 0x6D), font=LAT, align=PP_ALIGN.RIGHT, spc=80)
        return s

    # 右侧：四秒时间轴
    base_y = 3.62
    x0, x1 = 7.55, 12.40
    seg(s, x0, base_y, x1, base_y, RGBColor(0x27, 0x31, 0x3E), 1.0)
    marks = [(0.06, "0.0s", "麦克风"), (0.34, "0.7s", "识别"), (0.52, "0.75s", "检索"), (0.86, "1.5s", "回答")]
    for p, t, name in marks:
        mx = x0 + (x1 - x0) * p
        d = 0.10
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(mx - d / 2), Inches(base_y - d / 2), Inches(d), Inches(d))
        dot.fill.solid(); dot.fill.fore_color.rgb = BLUE if p > 0.1 else RGBColor(0x8F, 0xA9, 0xF5)
        dot.line.fill.background(); dot.shadow.inherit = False
        tx(s, mx - 0.45, base_y - 0.42, 0.9, 0.24, t, size=8, color=RGBColor(0x66, 0x73, 0x82),
           font=MONO, align=PP_ALIGN.CENTER)
        tx(s, mx - 0.55, base_y + 0.18, 1.1, 0.24, name, size=9.5, color=RGBColor(0xC2, 0xCB, 0xD6),
           align=PP_ALIGN.CENTER, spc=40)
    tx(s, W - MR - 2.0, H - 0.60, 2.0, 0.24, "2026 · 2 × 40 MIN", size=8, color=RGBColor(0x54, 0x60, 0x6D),
       font=LAT, align=PP_ALIGN.RIGHT, spc=80)
    return s


def section(prs, idx, title, sub, kicker, page, stages_seen=(), note=None, deco=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=DARK)
    if deco:
        import parts2 as _P
        _P.deco_strip(s, deco[0], h=deco[1], alpha=deco[2])
    head = f"STAGE 0{idx} / 4" if idx <= 4 else "FINAL · 验收与调优"
    tx(s, ML, 0.62, 6.0, 0.24, head, size=8.5, color=RGBColor(0x55, 0x62, 0x70), spc=140)
    tx(s, 0.84, 1.28, 4.4, 2.2, f"0{idx}", size=140, color=RGBColor(0x16, 0x22, 0x33), bold=True,
       font=LAT, line_spacing=0.9)
    tx(s, ML + 0.04, 3.34, 6.0, 0.26, kicker, size=11, color=BLUE_MID, bold=True, spc=140)
    tx(s, ML, 3.66, 7.2, 0.92, title, size=48, color=RGBColor(0xFA, 0xFA, 0xF8), bold=True, line_spacing=1.05)
    tx(s, ML, 4.86, 6.4, 0.8, sub, size=14.5, color=RGBColor(0x92, 0x9E, 0xAC), line_spacing=1.5)

    # 右侧链路：走过的阶段点亮
    px, py = 8.62, 2.02
    vline(s, px + 0.10, py + 0.12, 0.72 * (len(STAGES) - 1), RGBColor(0x26, 0x30, 0x3C), 1.0)
    for i, name in enumerate(STAGES, 1):
        yy = py + 0.72 * (i - 1)
        on = i in stages_seen
        d = 0.19
        dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(px), Inches(yy), Inches(d), Inches(d))
        dot.fill.solid()
        dot.fill.fore_color.rgb = BLUE if on else RGBColor(0x21, 0x2A, 0x35)
        dot.line.color.rgb = BLUE if on else RGBColor(0x33, 0x3D, 0x49)
        dot.line.width = Pt(1)
        dot.shadow.inherit = False
        tx(s, px + 0.42, yy - 0.06, 0.5, 0.3, f"0{i}", size=8.5,
           color=BLUE if on else RGBColor(0x4D, 0x59, 0x66), font=MONO)
        tx(s, px + 0.86, yy - 0.08, 2.4, 0.34, name, size=12,
           color=RGBColor(0xE8, 0xEC, 0xF1) if on else RGBColor(0x5B, 0x67, 0x75), bold=on)

    tx(s, W - MR - 0.7, H - 0.52, 0.7, 0.24, f"{page:02d}", size=9.5, color=RGBColor(0x4D, 0x59, 0x66),
       font=LAT, align=PP_ALIGN.RIGHT, spc=40)
    if note:
        notes(s, note)
    return s


def closing(prs, kicker, title, items, foot, page):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=DARK)
    tx(s, ML, 0.62, 6.0, 0.24, "WRAP UP · 两节课回顾", size=8.5, color=RGBColor(0x55, 0x62, 0x70), spc=140)
    rect(s, ML, 1.34, 0.62, 0.06, fill=BLUE)
    tx(s, ML, 1.56, 8.0, 0.3, kicker, size=10.5, color=BLUE_MID, bold=True, spc=120)
    tx(s, ML, 1.92, 9.8, 0.8, title, size=38, color=RGBColor(0xFA, 0xFA, 0xF8), bold=True)
    y = 3.22
    for i, it in enumerate(items, 1):
        tx(s, ML, y, 0.5, 0.3, f"0{i}", size=13, color=RGBColor(0x5E, 0x6B, 0x79), bold=True, font=LAT)
        tx(s, ML + 0.56, y - 0.05, 10.6, 0.6, it, size=15.5, color=RGBColor(0xD6, 0xDD, 0xE4), line_spacing=1.4)
        y += 0.70
    hline(s, ML, 5.92, CW, RGBColor(0x26, 0x30, 0x3C), 0.75)
    tx(s, ML, 6.10, 10.9, 0.8, foot, size=12, color=RGBColor(0x8C, 0x99, 0xA7), line_spacing=1.5)
    tx(s, W - MR - 0.7, H - 0.52, 0.7, 0.24, f"{page:02d}", size=9.5, color=RGBColor(0x4D, 0x59, 0x66),
       font=LAT, align=PP_ALIGN.RIGHT, spc=40)
    return s
