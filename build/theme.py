# -*- coding: utf-8 -*-
"""视觉系统：调色板、排版原语、页面模板。"""
import os
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.enum.dml import MSO_LINE_DASH_STYLE
from pptx.oxml.ns import qn
from pptx.oxml.xmlchemy import OxmlElement

# ---------------------------------------------------------------- 调色板
INK        = RGBColor(0x0F, 0x14, 0x1A)
INK_SOFT   = RGBColor(0x36, 0x3E, 0x48)
MUTE       = RGBColor(0x7A, 0x85, 0x91)
FAINT      = RGBColor(0xA9, 0xB2, 0xBC)
LINE       = RGBColor(0xE4, 0xE1, 0xDB)
LINE_DARK  = RGBColor(0x2A, 0x33, 0x3D)
PAPER      = RGBColor(0xFF, 0xFF, 0xFF)
WARM       = RGBColor(0xF7, 0xF5, 0xF1)
WARM_2     = RGBColor(0xF2, 0xEF, 0xE9)

ORANGE     = RGBColor(0xFF, 0x5A, 0x1F)
ORANGE_D   = RGBColor(0xD9, 0x46, 0x12)
ORANGE_T   = RGBColor(0xFD, 0xEE, 0xE7)
BLUE       = RGBColor(0x2F, 0x6D, 0xF6)
BLUE_T     = RGBColor(0xEB, 0xF1, 0xFE)
RED        = RGBColor(0xC0, 0x34, 0x1A)
RED_T      = RGBColor(0xFC, 0xF0, 0xEC)
GREEN      = RGBColor(0x1B, 0x7F, 0x5A)
GREEN_T    = RGBColor(0xEA, 0xF5, 0xEF)
CODE_BG    = RGBColor(0x0D, 0x11, 0x16)
CODE_BG_2  = RGBColor(0x11, 0x17, 0x1E)
CODE_TX    = RGBColor(0xE6, 0xEA, 0xF0)
CODE_CM    = RGBColor(0x6E, 0x7E, 0x90)
CODE_KW    = RGBColor(0xFF, 0x8A, 0x5B)
CODE_ST    = RGBColor(0x9B, 0xE3, 0xB4)
CODE_NUM   = RGBColor(0xFF, 0xC7, 0x6B)

CJK   = "微软雅黑"
MONO  = "Consolas"
LAT   = "Bahnschrift"

W, H = 13.333, 7.5
ML, MR = 0.9, 0.9
CW = W - ML - MR           # 11.533


# ---------------------------------------------------------------- 估算
def text_w(text, size, cjk_ratio=1.0, latin_ratio=0.54):
    """粗估一段文字在给定字号下的宽度（英寸）。"""
    em = size / 72.0
    total = 0.0
    for ch in text:
        if "\u4e00" <= ch <= "\u9fff" or ch in "，。、；：？！“”‘’（）《》—…·":
            total += em * cjk_ratio
        elif ch == " ":
            total += em * 0.30
        elif ch.isupper():
            total += em * latin_ratio * 0.92
        else:
            total += em * latin_ratio
    return total


# ---------------------------------------------------------------- 基础原语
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


def _parse_rich(text, base):
    """把 '<b>..</b>' / '<code>..</code>' / '<o>..</o>' 拆成 run 列表。"""
    runs, buf, i = [], "", 0
    cur = dict(base)
    while i < len(text):
        if text.startswith("<b>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["bold"] = True; i += 3
        elif text.startswith("</b>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["bold"] = base.get("bold", False); i += 4
        elif text.startswith("<code>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["font"] = MONO; cur["size"] = base.get("size", 16) * 0.9
            cur["color"] = base.get("code_color", ORANGE_D)
            i += 6
        elif text.startswith("</code>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur = dict(base); i += 7
        elif text.startswith("<o>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["color"] = ORANGE; i += 3
        elif text.startswith("</o>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["color"] = base.get("color", INK); i += 4
        elif text.startswith("<m>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["color"] = MUTE; cur["bold"] = False; i += 3
        elif text.startswith("</m>", i):
            if buf:
                runs.append((buf, dict(cur))); buf = ""
            cur["color"] = base.get("color", INK); i += 4
        else:
            buf += text[i]; i += 1
    if buf:
        runs.append((buf, dict(cur)))
    return runs


def tx(slide, x, y, w, h, text="", size=16, color=INK, bold=False, font=CJK,
       align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP, line_spacing=None,
       space_after=0, spc=None, wrap=True, italic=False, margins=(0, 0, 0, 0)):
    """通用文本框。text 支持 \n 分段与 <b>/<code>/<o>/<m> 行内标记。"""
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
        if isinstance(p_text, tuple):          # (text, override_dict)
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
        s = slide.shapes.add_shape(MSO_SHAPE.ROUNDED_RECTANGLE, Inches(x), Inches(y), Inches(w), Inches(h))
        try:
            s.adjustments[0] = radius / min(w, h) if min(w, h) else 0.1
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
            clr = s.fill.fore_color._xFill.find(qn("a:srgbClr"))
            a = OxmlElement("a:alpha"); a.set("val", str(int(alpha * 100000)))
            clr.append(a)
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
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y), Inches(x + w), Inches(y))
    ln.line.color.rgb = color
    ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = dash
    return ln


def vline(slide, x, y, h, color=LINE, lw=0.75, dash=None):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x), Inches(y), Inches(x), Inches(y + h))
    ln.line.color.rgb = color
    ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = dash
    return ln


def seg(slide, x1, y1, x2, y2, color=LINE, lw=0.75, dash=None):
    ln = slide.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(x1), Inches(y1), Inches(x2), Inches(y2))
    ln.line.color.rgb = color
    ln.line.width = Pt(lw)
    if dash:
        ln.line.dash_style = dash
    return ln


def page_frame(slide, kicker, lesson_label, page, dark=False):
    """浅色内容页统一页眉页脚。"""
    c_txt = FAINT if dark else MUTE
    c_line = LINE_DARK if dark else LINE
    rect(slide, ML, 0.585, 0.30, 0.055, fill=ORANGE)
    tx(slide, ML + 0.46, 0.505, 6.2, 0.24, kicker, size=10.5, color=ORANGE if not dark else ORANGE,
       bold=True, spc=170)
    tx(slide, W - MR - 4.2, 0.505, 4.2, 0.24, lesson_label, size=9, color=c_txt, align=PP_ALIGN.RIGHT, spc=60)
    hline(slide, ML, 0.80, CW, c_line, 0.75)
    tx(slide, W - MR - 0.7, H - 0.50, 0.7, 0.24, f"{page:02d}", size=9.5, color=c_txt,
       font=LAT, align=PP_ALIGN.RIGHT, spc=40)


def title_block(slide, title, lead=None, y=1.10, size=30, lead_size=15.5, color=INK,
                lead_color=INK_SOFT, title_w=None, spacing=1.22):
    tx(slide, ML, y, title_w or CW, 0.75, title, size=size, color=color, bold=True, line_spacing=spacing)
    if lead:
        tx(slide, ML, y + 0.86, CW - 0.4, 0.9, lead, size=lead_size, color=lead_color, line_spacing=1.55)


def notes(slide, text):
    slide.notes_slide.notes_text_frame.text = text.strip()


# ---------------------------------------------------------------- 页面模板
def slide_cover(prs, tag, title, sub, meta, top_right="GITHUB 开源 AI 项目 · 课堂实操"):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg = rect(s, 0, 0, W, H, fill=CODE_BG)
    # 同心环
    cx, cy = 10.05, 3.72
    for d, c in ((5.0, RGBColor(0x22, 0x2A, 0x34)), (3.7, RGBColor(0x1B, 0x23, 0x2C)), (2.45, RGBColor(0x2A, 0x33, 0x3E))):
        ring = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d / 2), Inches(cy - d / 2), Inches(d), Inches(d))
        ring.fill.background(); ring.line.color.rgb = c; ring.line.width = Pt(1)
        ring.shadow.inherit = False
    seg(s, cx - 2.9, cy, cx + 2.9, cy, RGBColor(0x26, 0x2F, 0x39), 0.75)
    seg(s, cx, cy - 2.9, cx, cy + 2.9, RGBColor(0x26, 0x2F, 0x39), 0.75)
    dot = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx + 2.18), Inches(cy - 0.14), Inches(0.28), Inches(0.28))
    dot.fill.solid(); dot.fill.fore_color.rgb = ORANGE; dot.line.fill.background(); dot.shadow.inherit = False
    for i, lab in enumerate(("看见", "听见", "说话")):
        pass

    tx(s, ML, 0.62, 6.0, 0.24, top_right, size=9, color=RGBColor(0x6E, 0x7C, 0x8A), spc=120)
    rect(s, ML, 1.72, 0.72, 0.06, fill=ORANGE)
    tx(s, ML, 1.94, 7.6, 0.30, tag, size=12, color=ORANGE, bold=True, spc=110)
    tx(s, ML, 2.42, 7.4, 2.5, title, size=52, color=RGBColor(0xFA, 0xFA, 0xF8), bold=True, line_spacing=1.12)
    tx(s, ML, 4.92, 7.1, 1.0, sub, size=14.5, color=RGBColor(0x9C, 0xA8, 0xB6), line_spacing=1.62)
    # meta 胶囊
    bx = ML
    for v, k in meta:
        vw = text_w(v, 12.5)
        kw = text_w(k, 10.5)
        pw = 0.30 + vw + 0.16 + kw + 0.26
        rect(s, bx, 6.24, pw, 0.46, fill=None, line=RGBColor(0x33, 0x3D, 0x48), lw=0.75, radius=0.23)
        tx(s, bx + 0.22, 6.24, vw + 0.06, 0.46, v, size=12.5, color=RGBColor(0xF4, 0xF5, 0xF7), bold=True,
           anchor=MSO_ANCHOR.MIDDLE)
        tx(s, bx + 0.30 + vw + 0.06, 6.24, kw + 0.1, 0.46, k, size=10.5,
           color=RGBColor(0x84, 0x91, 0x9F), anchor=MSO_ANCHOR.MIDDLE)
        bx += pw + 0.16
    tx(s, W - MR - 2.0, H - 0.62, 2.0, 0.24, "2026 · 40 MIN × 2", size=8.5,
       color=RGBColor(0x54, 0x60, 0x6D), font=LAT, align=PP_ALIGN.RIGHT, spc=80)
    return s


def slide_section(prs, num, title, sub, kicker, page, outline=None, top_right="LESSON 01 · AI 的三种感官",
                  num_size=150, note=None):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=CODE_BG)
    tx(s, ML, 0.62, 6.0, 0.24, top_right, size=9, color=RGBColor(0x54, 0x60, 0x6D), spc=120)
    tx(s, 0.86, 1.36, 5.2, 2.4, num, size=num_size, color=RGBColor(0x1D, 0x25, 0x2F), bold=True,
       font=LAT, line_spacing=0.9)
    tx(s, ML + 0.06, 3.52, 6.0, 0.26, kicker, size=11.5, color=ORANGE, bold=True, spc=140)
    tx(s, ML, 3.86, 7.0, 1.1, title, size=52, color=RGBColor(0xFA, 0xFA, 0xF8), bold=True, line_spacing=1.05)
    tx(s, ML, 5.06, 6.6, 0.9, sub, size=15.5, color=RGBColor(0x93, 0xA0, 0xAE), line_spacing=1.5)

    # 右侧：本节目录
    if outline:
        ox = 8.55
        vline(s, ox - 0.42, 1.62, 4.5, RGBColor(0x25, 0x2E, 0x38), 0.75)
        tx(s, ox, 1.62, 3.6, 0.24, "本节内容", size=8.5, color=RGBColor(0x55, 0x61, 0x6E), spc=160)
        oy = 2.02
        for pg, name in outline:
            tx(s, ox, oy, 0.55, 0.3, f"{pg:02d}", size=10, color=ORANGE, font=LAT, bold=True, spc=20)
            tx(s, ox + 0.62, oy - 0.03, 3.2, 0.34, name, size=12.5, color=RGBColor(0xC3, 0xCB, 0xD4))
            oy += 0.68
    else:
        hline(s, W - MR - 2.6, 5.9, 2.6, RGBColor(0x2A, 0x33, 0x3D), 0.75)
        tx(s, W - MR - 2.6, 6.04, 2.6, 0.3, "SECTION", size=8.5, color=RGBColor(0x4E, 0x5A, 0x67),
           font=LAT, align=PP_ALIGN.RIGHT, spc=200)
    tx(s, W - MR - 0.7, H - 0.50, 0.7, 0.24, f"{page:02d}", size=9.5, color=RGBColor(0x4E, 0x5A, 0x67),
       font=LAT, align=PP_ALIGN.RIGHT, spc=40)
    if note:
        notes(s, note)
    return s


def slide_quote(prs, text, by, page):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=WARM)
    rect(s, ML, 0.585, 0.30, 0.055, fill=ORANGE)
    tx(s, ML + 0.46, 0.505, 6.2, 0.24, "核心观念 · 这一页只讲一句话", size=10.5, color=ORANGE, bold=True, spc=170)
    tx(s, 8.30, 0.55, 3.6, 3.4, "“", size=300, color=RGBColor(0xE9, 0xE3, 0xD9), bold=True, font="Georgia",
       line_spacing=0.8)
    tx(s, ML, 2.24, 8.9, 2.6, text, size=44, color=INK, bold=True, line_spacing=1.36)
    hline(s, ML, 5.52, 1.4, ORANGE, 2.0)
    tx(s, ML, 5.74, 8.0, 0.5, by, size=14, color=INK_SOFT, line_spacing=1.5)
    tx(s, W - MR - 0.7, H - 0.50, 0.7, 0.24, f"{page:02d}", size=9.5, color=MUTE, font=LAT,
       align=PP_ALIGN.RIGHT, spc=40)
    return s


def slide_closing(prs, kicker, title, items, foot, page):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    rect(s, 0, 0, W, H, fill=CODE_BG)
    tx(s, ML, 0.62, 6.0, 0.24, "LESSON 01 · 小结", size=9, color=RGBColor(0x54, 0x60, 0x6D), spc=120)
    rect(s, ML, 1.36, 0.72, 0.06, fill=ORANGE)
    tx(s, ML, 1.60, 8.0, 0.3, kicker, size=11, color=ORANGE, bold=True, spc=130)
    tx(s, ML, 1.98, 9.6, 0.8, title, size=40, color=RGBColor(0xFA, 0xFA, 0xF8), bold=True)
    y = 3.30
    for i, it in enumerate(items, 1):
        tx(s, ML, y, 0.6, 0.5, f"0{i}", size=15, color=RGBColor(0x6B, 0x78, 0x86), bold=True, font=LAT)
        tx(s, ML + 0.62, y - 0.03, 10.6, 0.7, it, size=16.5, color=RGBColor(0xD8, 0xDE, 0xE5), line_spacing=1.45)
        y += 0.78
    hline(s, ML, 5.98, CW, RGBColor(0x28, 0x31, 0x3B), 0.75)
    tx(s, ML, 6.16, 10.9, 0.8, foot, size=13, color=RGBColor(0x8E, 0x9B, 0xA9), line_spacing=1.55)
    tx(s, W - MR - 0.7, H - 0.50, 0.7, 0.24, f"{page:02d}", size=9.5, color=RGBColor(0x4E, 0x5A, 0x67),
       font=LAT, align=PP_ALIGN.RIGHT, spc=40)
    return s


# ---------------------------------------------------------------- 内容组件
def list_rows(slide, x, y, w, items, row_h=0.92, marker="num", size=16.5,
              desc_size=12.5, sep=True, gap_color=MUTE):
    """编号/短横线行列表。items = [(主句, 补充说明 or ''), ...]"""
    cy = y
    for i, it in enumerate(items, 1):
        main, sub = (it if isinstance(it, tuple) else (it, ""))
        if marker == "num":
            tx(slide, x, cy + 0.02, 0.55, 0.3, f"0{i}", size=11.5, color=ORANGE, bold=True, font=LAT, spc=40)
            tx_x = x + 0.58
        elif marker == "dash":
            rect(slide, x, cy + 0.18, 0.22, 0.045, fill=ORANGE)
            tx_x = x + 0.42
        else:
            tx_x = x
        tx(slide, tx_x, cy - 0.02, w - (tx_x - x), 0.42, main, size=size, color=INK, line_spacing=1.4)
        if sub:
            tx(slide, tx_x, cy + 0.40, w - (tx_x - x), 0.34, sub, size=desc_size, color=MUTE, line_spacing=1.3)
        if sep and i < len(items):
            hline(slide, x, cy + row_h - 0.16, w, LINE, 0.75)
        cy += row_h
    return cy


def badge(slide, x, y, text, color=ORANGE, bg=None, size=9.5, pad=0.16):
    w = pad * 2 + len(text) * size * 0.0138
    if bg is None:
        rect(slide, x, y, w, 0.28, fill=None, line=color, lw=0.75, radius=0.14)
        tx(slide, x, y - 0.005, w, 0.28, text, size=size, color=color, bold=True,
           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spc=40)
    else:
        rect(slide, x, y, w, 0.28, fill=bg, radius=0.14)
        tx(slide, x, y - 0.005, w, 0.28, text, size=size, color=color, bold=True,
           align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, spc=40)
    return w


def card(slide, x, y, w, h, name, star, tag, desc, accent=ORANGE):
    rect(slide, x, y, w, h, fill=PAPER, line=LINE, lw=0.75, radius=0.08)
    rect(slide, x, y, w, 0.05, fill=accent)
    tx(slide, x + 0.24, y + 0.26, w - 0.5, 0.34, name, size=15, color=INK, bold=True, font=MONO)
    tx(slide, x + 0.24, y + 0.62, w - 0.5, 0.26, tag, size=9.5, color=MUTE, spc=70)
    tx(slide, x + w - 1.02, y + 0.24, 0.78, 0.3, star, size=12.5, color=accent, bold=True,
       font=LAT, align=PP_ALIGN.RIGHT)
    tx(slide, x + 0.24, y + 1.02, w - 0.48, h - 1.2, desc, size=11.5, color=INK_SOFT, line_spacing=1.5)


def code_panel(slide, x, y, w, h, lines, title="PowerShell", size=11.6, lh=1.52, fit=False):
    if fit:
        h = 0.52 + sum(l[1].get("h", 0.265) if isinstance(l, tuple) else 0.265 for l in lines) + 0.20
    rect(slide, x, y, w, h, fill=CODE_BG, radius=0.10)
    rect(slide, x, y, w, 0.36, fill=CODE_BG_2, radius=0.10)
    rect(slide, x, y + 0.28, w, 0.08, fill=CODE_BG_2)
    tx(slide, x + 0.28, y + 0.02, 3.0, 0.32, title, size=8.5, color=CODE_CM, font=MONO,
       anchor=MSO_ANCHOR.MIDDLE, spc=60)
    tx(slide, x + w - 1.2, y + 0.02, 0.9, 0.32, "▮ ▮ ▮".replace("▮", "•"), size=8, color=RGBColor(0x33, 0x3D, 0x48),
       align=PP_ALIGN.RIGHT, anchor=MSO_ANCHOR.MIDDLE)
    body = []
    for ln in lines:
        t = ln if isinstance(ln, tuple) else (ln, {})
        body.append((t[0], t[1] if len(t) > 1 else {}))
    yy = y + 0.52
    for text, ov in body:
        color = ov.get("color", CODE_TX)
        bold = ov.get("bold", False)
        tx(slide, x + 0.30, yy, w - 0.55, 0.26, text, size=ov.get("size", size), color=color,
           font=MONO, bold=bold, line_spacing=lh)
        yy += ov.get("h", 0.265)
    return y + h


def code_panel_src(slide, x, y, w, h, src, title="Windows PowerShell", size=11.2, fit=False):
    """源码字符串版：以 # 开头为注释（灰），$ 开头为命令行（橙），其余为输出。"""
    lines = []
    for raw in src.strip("\n").split("\n"):
        t = raw.rstrip()
        if not t.strip():
            lines.append(("", {"h": 0.14}))
        elif t.lstrip().startswith("#"):
            lines.append((t, {"color": CODE_CM}))
        elif t.lstrip().startswith("$"):
            lines.append((t, {"color": ORANGE, "bold": True}))
        else:
            lines.append((t, {"color": CODE_TX}))
    return code_panel(slide, x, y, w, h, lines, title=title, size=size, fit=fit)


def table_heads(slide, x, y, w, heads, widths, size=11, color=MUTE):
    cx = x
    for hd, cw in zip(heads, widths):
        tx(slide, cx, y, cw - 0.15, 0.3, hd, size=size, color=color, bold=True, spc=40)
        cx += cw
    hline(slide, x, y + 0.34, w, INK, 1.0)
    return y + 0.44


def kv_stat(slide, x, y, value, label, color=INK, size=30):
    tx(slide, x, y, 1.8, 0.6, value, size=size, color=color, bold=True, font=LAT, line_spacing=1.0)
    tx(slide, x, y + 0.58, 2.0, 0.3, label, size=10, color=MUTE, spc=40)
