# -*- coding: utf-8 -*-
"""视觉系统 v3：深色链路风（荧光黄绿 + 青 + 锈红）

和产品界面共用一套色板：背景 #070C12、卡片 #0F1A22、细线 #24333C、
正文 #F4F7F8、次要 #9FB0B8、主强调 #D8FF5F、次强调 #35E0C8、警示 #C4693C。
"""
import json
import os
from pathlib import Path

from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
PKG = ROOT / "AI学生服务台-绿色版"
CFG = PKG / "config"

# ---------------------------------------------------------------- 色板
BG        = RGBColor(0x07, 0x0C, 0x12)
PANEL     = RGBColor(0x10, 0x1B, 0x23)
PANEL_2   = RGBColor(0x0B, 0x14, 0x1B)
PANEL_3   = RGBColor(0x13, 0x22, 0x2B)
LINE      = RGBColor(0x27, 0x38, 0x41)
LINE_SOFT = RGBColor(0x1B, 0x28, 0x31)
TX        = RGBColor(0xF4, 0xF7, 0xF8)
TX2       = RGBColor(0xAB, 0xBA, 0xC1)
TX3       = RGBColor(0x84, 0x96, 0xA1)
TX4       = RGBColor(0x5E, 0x6E, 0x79)
LIME      = RGBColor(0xD8, 0xFF, 0x5F)
LIME_D    = RGBColor(0x9C, 0xBE, 0x2E)
TEAL      = RGBColor(0x35, 0xE0, 0xC8)
TEAL_D    = RGBColor(0x1B, 0x8E, 0x80)
RUST      = RGBColor(0xC4, 0x69, 0x3C)
RED       = RGBColor(0xE2, 0x56, 0x4A)
GHOST     = RGBColor(0x10, 0x1C, 0x25)
HILITE    = RGBColor(0x2C, 0x3E, 0x48)

CJK  = "微软雅黑"
MONO = "Consolas"
LAT  = "Bahnschrift"

W, H = 13.333, 7.5
ML, MR = 0.78, 0.78
CW = W - ML - MR

STAGES = ["语音", "SKILL", "Function Calling", "MCP / CLI", "事实", "答复", "守门"]
SECTION_SHORT = ["SKILL", "表达", "通道", "链路", "验证", "交付"]
TOTAL = 44
TOTAL_PAGES = 44

BG_IMG = HERE / "assets" / "bg-deck.png"


# ---------------------------------------------------------------- 字体与估算
def text_w(text, size, cjk=1.0, latin=0.56):
    em = size / 72.0
    total = 0.0
    for ch in text:
        if "\u4e00" <= ch <= "\u9fff" or ch in "，。、；：？！“”‘’（）《》—…·「」→":
            total += em * cjk
        elif ch == " ":
            total += em * 0.30
        elif ch.isupper():
            total += em * latin * 0.94
        else:
            total += em * latin
    return total


def fit_size(text, size, width, floor=8.0):
    while size > floor and text_w(text, size) > width:
        size -= 0.5
    return size


def _set_run_font(run, font, size, bold, color, spc=None, italic=False):
    f = run.font
    f.name = font
    f.size = Pt(size)
    f.bold = bold
    f.italic = italic
    if color is not None:
        f.color.rgb = color
    rPr = run._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = OxmlElement(tag)
            rPr.append(el)
        el.set("typeface", font)
    if spc:
        rPr.set("spc", str(int(spc)))


TAGS = {
    "<b>": ("bold", True), "</b>": ("bold", False),
    "<o>": ("color", "LIME"), "</o>": ("color", None),
    "<t>": ("color", "TEAL"), "</t>": ("color", None),
    "<r>": ("color", "RUST"), "</r>": ("color", None),
    "<m>": ("color", "TX2"), "</m>": ("color", None),
    "<d>": ("color", "TX3"), "</d>": ("color", None),
    "<e>": ("color", "RED"), "</e>": ("color", None),
    "<c>": ("font", "MONO"), "</c>": ("font", None),
}


def _parse_rich(text, base):
    runs, buf, i = [], "", 0
    cur = dict(base)
    while i < len(text):
        hit = None
        for tag in TAGS:
            if text.startswith(tag, i):
                hit = tag
                break
        if hit is None:
            buf += text[i]
            i += 1
            continue
        if buf:
            runs.append((buf, dict(cur)))
            buf = ""
        attr, val = TAGS[hit]
        if attr == "color":
            cur["color"] = globals()[val] if val else base.get("color", TX)
        elif attr == "font":
            cur["font"] = MONO if val else base.get("font", CJK)
            if val:
                cur["size"] = max(7.5, base.get("size", 14) * 0.92)
            else:
                cur["size"] = base.get("size", 14)
        else:
            cur[attr] = val
        i += len(hit)
    if buf:
        runs.append((buf, dict(cur)))
    return runs


def tx(slide, x, y, w, h, text="", size=14, color=TX, bold=False, font=CJK,
       align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=1.3,
       space_after=0, spc=None, wrap=True, italic=False, margins=(0, 0, 0, 0)):
    box = slide.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = wrap
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.vertical_anchor = anchor
    for side, val in zip(("margin_left", "margin_right", "margin_top", "margin_bottom"), margins):
        setattr(tf, side, Inches(val))
    paras = text.split("\n") if isinstance(text, str) else text
    base = dict(font=font, size=size, bold=bold, color=color, italic=italic)
    for idx, p_text in enumerate(paras):
        p = tf.paragraphs[0] if idx == 0 else tf.add_paragraph()
        p.alignment = align
        if line_spacing:
            p.line_spacing = line_spacing
        if space_after:
            p.space_after = Pt(space_after)
        if isinstance(p_text, tuple):
            p_text, ov = p_text
            b = dict(base); b.update(ov)
        else:
            b = dict(base)
        for chunk, style in _parse_rich(p_text, b):
            r = p.add_run()
            r.text = chunk
            _set_run_font(r, style.get("font", font), style.get("size", size),
                          style.get("bold", bold), style.get("color", color), spc,
                          style.get("italic", italic))
    return box


def rect(slide, x, y, w, h, fill=None, line=None, lw=0.75, radius=None,
         dash=None, alpha=None, shape=MSO_SHAPE.RECTANGLE):
    if radius is not None:
        s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y),
                                   Inches(w), Inches(h))
        try:
            s.adjustments[0] = min(0.5, radius / min(w, h)) if min(w, h) else 0.1
        except Exception:
            pass
    else:
        s = slide.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if fill is None:
        s.fill.background()
    else:
        s.fill.solid()
        s.fill.fore_color.rgb = fill
        if alpha is not None:
            try:
                clr = s.fill.fore_color._xFill.find(qn("a:srgbClr"))
                a = OxmlElement("a:alpha")
                a.set("val", str(int(alpha * 100000)))
                clr.append(a)
            except Exception:
                pass
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(lw)
        if dash:
            s.line.dash_style = dash
    s.shadow.inherit = False
    s.text_frame.word_wrap = True
    return s


def hline(slide, x, y, w, color=LINE, lw=0.75, dash=None):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y),
                                    Inches(x + w), Inches(y))
    ln.line.color.rgb = color
    ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = dash
    return ln


def vline(slide, x, y, h, color=LINE, lw=0.75, dash=None):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y),
                                    Inches(x), Inches(y + h))
    ln.line.color.rgb = color
    ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = dash
    return ln


def seg(slide, x1, y1, x2, y2, color=LINE, lw=0.75, dash=None):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1),
                                    Inches(x2), Inches(y2))
    ln.line.color.rgb = color
    ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = dash
    return ln


def dot(slide, cx, cy, d, color, line=None):
    s = slide.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d / 2), Inches(cy - d / 2),
                               Inches(d), Inches(d))
    s.fill.solid()
    s.fill.fore_color.rgb = color
    if line is None:
        s.line.fill.background()
    else:
        s.line.color.rgb = line
        s.line.width = Pt(0.75)
    s.shadow.inherit = False
    return s


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


def bg(slide):
    """全册共用的环境底图（渐层 + 点阵 + 柔光），必须最先调用。"""
    slide.shapes.add_picture(str(BG_IMG), 0, 0, width=Inches(W), height=Inches(H))


# ---------------------------------------------------------------- 页面骨架
def page(slide, kicker, label, num, active=None, footer=True):
    rect(slide, ML, 0.415, 0.28, 0.05, fill=LIME)
    tx(slide, ML + 0.40, 0.335, 7.6, 0.24, kicker, size=9, color=LIME, bold=True, spc=190)
    tx(slide, W - MR - 4.6, 0.335, 4.6, 0.24, label, size=8.5, color=TX3,
       align=PP_ALIGN.RIGHT, spc=80)
    hline(slide, ML, 0.66, 1.10, LIME_D, 0.9)
    hline(slide, ML + 1.10, 0.66, CW - 1.10, LINE, 0.6)
    tx(slide, W - MR - 1.15, 7.03, 1.15, 0.24, f"{num:02d} / {TOTAL}", size=8.2, color=TX3,
       font=MONO, align=PP_ALIGN.RIGHT, spc=20)
    if footer:
        chain_footer(slide, active)


def chain_footer(slide, active=None):
    """页脚七段时间轴：当前页讲哪一段，点亮哪一段。"""
    y = 7.10
    x = ML
    hline(slide, ML, y, 6.86, LINE_SOFT, 0.5)
    for i, name in enumerate(STAGES, 1):
        on = (active == i)
        col = LIME if on else TX4
        if on:
            dot(slide, x + 0.04, y, 0.20, LIME_D)
        dot(slide, x + 0.04, y, 0.125 if on else 0.07, col)
        tx(slide, x + 0.14, y + 0.10, 0.84, 0.20, name, size=6.6, color=col,
           bold=on, spc=8)
        x += 0.98


def title(slide, text, lead=None, y=0.92, size=38, lead_size=14.5, lead_y=None,
          title_h=0.86, width=None):
    tx(slide, ML, y, width or CW - 0.2, title_h, text, size=size, color=TX, bold=True,
       line_spacing=1.12, spc=-12)
    if lead:
        tx(slide, ML, lead_y if lead_y is not None else y + 0.80,
           width or CW - 1.2, 0.7, lead, size=lead_size, color=TX2, line_spacing=1.55)


def section(prs, idx, title_text, sub, items, num, footer=True, note=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    tx(s, ML, 0.42, 6.0, 0.24, f"SECTION 0{idx} / 06", size=8.5, color=TX3, spc=240)
    tx(s, W - MR - 3.0, 0.42, 3.0, 0.24, "两次课 · 44 页", size=8.2, color=TX4,
       align=PP_ALIGN.RIGHT, spc=80)
    hline(s, ML, 0.66, CW, LINE_SOFT, 0.6)
    tx(s, 0.58, 0.98, 5.2, 2.9, f"0{idx}", size=230, color=GHOST, bold=True,
       font=LAT, line_spacing=0.80)
    hline(s, ML, 3.16, 6.30, LINE_SOFT, 0.6)
    tx(s, ML + 0.02, 3.32, 6.4, 0.28, "本节", size=9.5, color=LIME, bold=True, spc=320)
    size = 46
    while size > 32 and text_w(title_text, size) * 1.10 > 6.90:
        size -= 2
    tx(s, ML, 3.62, 7.2, 1.0, title_text, size=size, color=TX, bold=True, line_spacing=1.06,
       spc=-12)
    tx(s, ML, 4.90, 6.55, 0.86, sub, size=13.5, color=TX2, line_spacing=1.5)

    if items:
        ox = 8.30
        vline(s, ox - 0.40, 1.52, 4.55, LINE, 0.75)
        tx(s, ox, 1.52, 3.6, 0.24, "这一节讲什么", size=8, color=TX3, spc=200)
        oy = 1.94
        for i, (name, note_) in enumerate(items, 1):
            tx(s, ox, oy, 0.5, 0.26, f"0{i}", size=8.5, color=LIME, font=MONO, bold=True)
            tx(s, ox + 0.46, oy - 0.03, 3.5, 0.30, name, size=12.5, color=TX)
            if note_:
                tx(s, ox + 0.46, oy + 0.26, 3.5, 0.26, note_, size=8.8, color=TX3)
            if i < len(items):
                hline(s, ox, oy + 0.62, 3.55, LINE_SOFT, 0.4)
            oy += 0.78

    # 底部课程进度：六节一条轨，当前节点点亮
    rail_y = 6.56
    cell = (CW - 0.15 * 5) / 6
    rx = ML
    for j in range(1, 7):
        on = (j == idx)
        hline(s, rx, rail_y, cell, LIME if on else LINE, 1.0 if on else 0.5)
        tx(s, rx, rail_y + 0.10, 0.38, 0.20, f"0{j}", size=6.8, color=(LIME if on else TX4),
           font=MONO, bold=on)
        tx(s, rx + 0.38, rail_y + 0.10, cell - 0.40, 0.20, SECTION_SHORT[j - 1], size=7.2,
           color=(TX if on else TX4), bold=on, spc=30)
        rx += cell + 0.15
    tx(s, W - MR - 1.15, 7.03, 1.15, 0.24, f"{num:02d} / {TOTAL}", size=8.2, color=TX3,
       font=MONO, align=PP_ALIGN.RIGHT, spc=20)
    if note:
        notes(s, note)
    return s


# ---------------------------------------------------------------- 组件
def card(slide, x, y, w, h, fill=PANEL, line=LINE, lw=0.75, radius=0.10, top=None):
    rect(slide, x, y, w, h, fill=fill, line=line, lw=lw, radius=radius)
    if top is not None:
        rect(slide, x + 0.02, y, w - 0.04, 0.045, fill=top)
    else:
        rect(slide, x + 0.03, y, w - 0.06, 0.012, fill=HILITE)


def chip(slide, x, y, text, color=LIME, bg=None, size=8.5, h=0.26, pad=0.14, mono=False):
    w = text_w(text, size) + pad * 2
    if bg is None:
        rect(slide, x, y, w, h, fill=None, line=color, lw=0.75, radius=h / 2)
        tx(slide, x, y, w, h, text, size=size, color=color, bold=True,
           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spc=30,
           font=MONO if mono else CJK)
    else:
        rect(slide, x, y, w, h, fill=bg, radius=h / 2)
        tx(slide, x, y, w, h, text, size=size, color=color, bold=True,
           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spc=30,
           font=MONO if mono else CJK)
    return w


def rows(slide, x, y, w, items, row_h=0.86, size=14.5, sub_size=10.5, marker="num",
         num_color=LIME, sep=True, main_color=TX, sub_color=TX2):
    cy = y
    for i, it in enumerate(items, 1):
        main, sub = (it if isinstance(it, tuple) else (it, ""))
        if marker == "num":
            tx(slide, x, cy + 0.03, 0.46, 0.28, f"0{i}", size=9.5, color=num_color,
               bold=True, font=MONO, spc=20)
            tx_x = x + 0.46
        elif marker == "dash":
            rect(slide, x, cy + 0.16, 0.18, 0.035, fill=num_color)
            tx_x = x + 0.34
        else:
            tx_x = x
        tx(slide, tx_x, cy - 0.02, w - (tx_x - x), 0.38, main, size=size,
           color=main_color, line_spacing=1.35)
        if sub:
            tx(slide, tx_x, cy + 0.36, w - (tx_x - x), 0.32, sub, size=sub_size,
               color=sub_color, line_spacing=1.35)
        if sep and i < len(items):
            hline(slide, x, cy + row_h - 0.14, w, LINE_SOFT, 0.6)
        cy += row_h
    return cy


def table(slide, x, y, w, heads, widths, data, size=10.5, head_size=8.5,
          row_h=0.46, mono_cols=(), colors=None, zebra=True, head_color=TX3):
    cx = x
    for hd, cw in zip(heads, widths):
        tx(slide, cx, y, cw - 0.12, 0.26, hd, size=head_size, color=head_color,
           bold=True, spc=70)
        cx += cw
    hline(slide, x, y + 0.28, w, LINE, 0.9)
    rect(slide, x, y + 0.263, 0.42, 0.035, fill=LIME_D)
    cy = y + 0.40
    for ri, row in enumerate(data):
        if zebra and ri % 2 == 1:
            rect(slide, x - 0.04, cy - 0.05, w + 0.08, row_h, fill=PANEL, radius=0.03,
                 alpha=0.55)
        cx = x
        for ci, (val, cw) in enumerate(zip(row, widths)):
            col = TX
            if colors and colors.get(ri):
                col = colors[ri]
            tx(slide, cx + 0.04, cy + 0.05, cw - 0.16, row_h - 0.08, val,
               size=size, color=col, font=MONO if ci in mono_cols else CJK,
               line_spacing=1.2)
            cx += cw
        cy += row_h
    return cy


def codebox(slide, x, y, w, h, lines, title_text="", size=10.2, lh=0.228, pad_top=0.44):
    rect(slide, x, y, w, h, fill=PANEL_2, line=LINE, lw=0.75, radius=0.06)
    rect(slide, x, y, w, 0.32, fill=PANEL, radius=0.06)
    rect(slide, x, y + 0.24, w, 0.08, fill=PANEL)
    tx(slide, x + 0.20, y + 0.02, w - 0.6, 0.28, title_text, size=7.5, color=TX3,
       font=MONO, anchor=MSO_ANCHOR.MIDDLE, spc=30)
    for i, c in enumerate((LIME, TEAL, RUST)):
        dot(slide, x + w - 0.28 - i * 0.16, y + 0.16, 0.055, c)
    yy = y + pad_top
    for raw in lines:
        if isinstance(raw, tuple):
            text, ov = raw
        else:
            text, ov = raw, {}
        color = ov.get("color", TX)
        if text == "":
            yy += lh * 0.55
            continue
        tx(slide, x + 0.20, yy, w - 0.36, lh, text, size=ov.get("size", size),
           color=color, font=MONO, line_spacing=1.0,
           bold=ov.get("bold", False))
        yy += ov.get("h", lh)
    return yy


def code_src(slide, x, y, w, h, src, title_text="", size=10.2, lh=0.228):
    """# 注释灰、$ 命令行荧光、> 输出青、其余正文。"""
    lines = []
    for raw in src.strip("\n").split("\n"):
        t = raw.rstrip()
        if not t.strip():
            lines.append(("", {"h": lh * 0.5}))
        elif t.lstrip().startswith("#"):
            lines.append((t, {"color": TX3}))
        elif t.lstrip().startswith("$"):
            lines.append((t, {"color": LIME, "bold": True}))
        elif t.lstrip().startswith(">"):
            lines.append((t, {"color": TEAL}))
        else:
            lines.append((t, {"color": TX2}))
    return codebox(slide, x, y, w, h, lines, title_text=title_text, size=size, lh=lh)


def keyline(slide, y, text, color=LIME, size=15, x=None, w=None):
    rect(slide, ML, y, 0.32, 0.05, fill=color)
    tx(slide, ML + 0.48, y - 0.14, (w or CW - 0.4), 0.5, text, size=size, color=TX,
       bold=True, line_spacing=1.3)


def legend(slide, x, y, items, size=8.5, gap=1.5):
    cx = x
    for color, name in items:
        dot(slide, cx + 0.05, y + 0.10, 0.09, color)
        tx(slide, cx + 0.18, y, gap, 0.22, name, size=size, color=TX2)
        cx += gap


# ---------------------------------------------------------------- 数据
def _load(name, default=None):
    p = CFG / name
    if not p.is_file():
        return default if default is not None else {}
    return json.loads(p.read_text(encoding="utf-8"))


SKILLS = _load("skills.json", {"skills": {}}).get("skills", {})
FUNCS = _load("functions.json", {"tools": []}).get("tools", [])
MCP = _load("mcp.json", {})
CLI = _load("cli.json", {"commands": []}).get("commands", [])
GUARD = _load("guard.json", {})
TICKETS = _load("tickets.json", {"tickets": [], "checks": []})

SKILL_ORDER = ["award_elig", "major_status", "credit_recognize", "credit_rule",
               "award_rule", "policy_rag", "human_transfer", "smalltalk"]
SKILL_SHORT = {
    "award_elig": "奖学金资格",
    "major_status": "转专业进度",
    "credit_recognize": "学分认定",
    "credit_rule": "学分门槛",
    "award_rule": "奖学金规则",
    "policy_rag": "制度检索",
    "human_transfer": "跨部门转人工",
    "smalltalk": "问候与说明",
}
SKILL_WHEN = {
    "award_elig": "转专业 + 奖学金/资格",
    "major_status": "转专业 + 状态/进度",
    "credit_recognize": "转专业 + 学分认定",
    "credit_rule": "学分/门槛（不含其它事项）",
    "award_rule": "奖学金/评奖（不含国奖、助学金）",
    "policy_rag": "兜底：其余制度问题",
    "human_transfer": "宿舍 + 休学/复学",
    "smalltalk": "问候 / 功能 / 致谢 / 告别",
}


def tool_names(sid):
    return [s.get("tool") for s in (SKILLS.get(sid) or {}).get("steps") or []]
