# -*- coding: utf-8 -*-
"""风格试样 v2：深空青 + 暖白。"""
import sys
from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR, MSO_AUTO_SIZE
from pptx.enum.shapes import MSO_SHAPE, MSO_CONNECTOR
from pptx.oxml.ns import qn
from lxml import etree

FONT = "Microsoft YaHei"
MONO = "Consolas"
INK = RGBColor(0x07, 0x0C, 0x12)
PAPER = RGBColor(0xF6, 0xF3, 0xEC)
BLACK = RGBColor(0x0B, 0x0F, 0x14)
LIME = RGBColor(0xD8, 0xFF, 0x5F)
TEAL = RGBColor(0x35, 0xE0, 0xC8)
MUTED = RGBColor(0x9F, 0xB0, 0xB8)
GRAY = RGBColor(0x6E, 0x7A, 0x80)

prs = Presentation()
prs.slide_width = Emu(12192000)
prs.slide_height = Emu(6858000)
BLANK = prs.slide_layouts[6]


def set_font(r, name=FONT):
    r.font.name = name
    rPr = r._r.get_or_add_rPr()
    for tag in ("a:ea", "a:cs"):
        el = rPr.find(qn(tag))
        if el is None:
            el = etree.SubElement(rPr, qn(tag))
        el.set("typeface", name)


def text(s, x, y, w, h, lines, align=PP_ALIGN.LEFT, anchor=MSO_ANCHOR.TOP,
         spacing=1.0, font=FONT):
    box = s.shapes.add_textbox(Inches(x), Inches(y), Inches(w), Inches(h))
    tf = box.text_frame
    tf.word_wrap = True
    tf.auto_size = MSO_AUTO_SIZE.NONE
    tf.margin_left = 0; tf.margin_right = 0; tf.margin_top = 0; tf.margin_bottom = 0
    tf.vertical_anchor = anchor
    first = True
    for ln in lines:
        txt, size, color, bold = ln[0], ln[1], ln[2], ln[3]
        sa = ln[4] if len(ln) > 4 else 0
        p = tf.paragraphs[0] if first else tf.add_paragraph()
        first = False
        p.alignment = align
        p.space_after = Pt(sa)
        p.line_spacing = spacing
        r = p.add_run(); r.text = txt
        r.font.size = Pt(size); r.font.bold = bold; r.font.color.rgb = color
        set_font(r, font)
    return box


def alpha(shape, pct):
    try:
        solid = shape.fill._xPr.find(qn("a:solidFill"))
        srgb = solid.find(qn("a:srgbClr"))
        a = etree.SubElement(srgb, qn("a:alpha"))
        a.set("val", str(int(pct * 100000)))
    except Exception:
        pass


def rect(s, x, y, w, h, fill=None, line=None, lw=1.0, shape=MSO_SHAPE.RECTANGLE,
         radius=None, alpha_pct=None):
    sh = s.shapes.add_shape(shape, Inches(x), Inches(y), Inches(w), Inches(h))
    if radius is not None:
        sh.adjustments[0] = radius
    if fill is None:
        sh.fill.background()
    else:
        sh.fill.solid(); sh.fill.fore_color.rgb = fill
        if alpha_pct is not None:
            alpha(sh, alpha_pct)
    if line is None:
        sh.line.fill.background()
    else:
        sh.line.color.rgb = line; sh.line.width = Pt(lw)
    sh.shadow.inherit = False
    st = sh._element.find(qn("p:style"))
    if st is not None:
        sh._element.remove(st)
    return sh


def dark():
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = INK
    return s


def light():
    s = prs.slides.add_slide(BLANK)
    s.background.fill.solid(); s.background.fill.fore_color.rgb = PAPER
    return s


def rings(s, cx, cy, color, radii, pcts):
    for r, p in zip(radii, pcts):
        o = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - r), Inches(cy - r), Inches(r * 2), Inches(r * 2))
        o.fill.background()
        o.line.color.rgb = color
        o.line.width = Pt(0.7)
        o.shadow.inherit = False
        st = o._element.find(qn("p:style"))
        if st is not None:
            o._element.remove(st)
        try:
            ln = o.line._get_or_add_ln()
            solid = ln.find(qn("a:solidFill"))
            srgb = solid.find(qn("a:srgbClr"))
            a = etree.SubElement(srgb, qn("a:alpha"))
            a.set("val", str(int(p * 100000)))
        except Exception:
            pass


# ---------------- 01 cover ----------------
s = dark()
rings(s, 10.9, 2.35, TEAL, [1.55, 2.15, 2.75, 3.4], [0.42, 0.28, 0.16, 0.08])
rings(s, 11.7, 5.7, LIME, [0.8, 1.25], [0.35, 0.16])
text(s, 0.85, 0.78, 6.0, 0.3, [("星桥大学 · 学生服务台", 10.5, TEAL, True)])
text(s, 0.82, 1.62, 9.0, 2.3, [("AI 学生服务台", 64, RGBColor(0xF4, 0xF7, 0xF8), True)])
text(s, 0.85, 3.05, 7.8, 0.5, [("一句话进来，一条可核验的答复出去", 21, RGBColor(0xB9, 0xC6, 0xCC), False)])
rect(s, 0.85, 3.90, 1.35, 0.05, fill=LIME)
text(s, 0.85, 4.22, 7.6, 0.4, [("本地 Ollama　·　多 Agent 协作　·　知识图谱　·　答案守门", 12, RGBColor(0xD5, 0xDE, 0xE2), False)])
text(s, 0.85, 6.55, 7.0, 0.3, [("星桥大学 · 模拟资料", 9, MUTED, False)])
text(s, 12.0, 6.55, 0.9, 0.3, [("01", 9, TEAL, True)], align=PP_ALIGN.RIGHT)

# ---------------- 02 concept ----------------
s = light()
text(s, 0.85, 0.78, 3.0, 0.3, [("01 / 入口", 10, TEAL, True)])
text(s, 0.82, 1.40, 9.0, 1.2, [("一句话，经过五层", 42, BLACK, True)])
text(s, 0.85, 2.42, 7.8, 0.4, [("语音只是门口，系统在门里。", 15, GRAY, False)])
# thin connecting line
ln = s.shapes.add_connector(MSO_CONNECTOR.STRAIGHT, Inches(0.85), Inches(3.62), Inches(12.45), Inches(3.62))
ln.line.color.rgb = RGBColor(0xC9, 0xC3, 0xB6); ln.line.width = Pt(0.8)
steps = [("01", "听见", "本地 ASR 转文字"), ("02", "听懂", "抽槽位、认意图"),
         ("03", "查证", "工具 + 图谱"), ("04", "组织", "Ollama 生成"),
         ("05", "核对", "守门员三盏灯")]
for i, (n, name, desc) in enumerate(steps):
    x = 0.85 + i * 2.42
    rect(s, x, 3.49, 0.06, 0.26, fill=LIME)
    text(s, x, 3.92, 0.6, 0.3, [(n, 10, TEAL, True)])
    text(s, x, 4.28, 2.0, 0.4, [(name, 20, BLACK, True)])
    text(s, x, 4.80, 2.05, 0.8, [(desc, 11.5, GRAY, False)], spacing=1.25)
text(s, 0.85, 6.15, 11.8, 0.35, [("模型只在第 4 层；前三层决定它能看到什么。", 13, BLACK, True)])

# ---------------- 03 package ----------------
s = dark()
rings(s, 11.2, 1.9, TEAL, [1.4, 2.0, 2.6], [0.35, 0.2, 0.1])
text(s, 0.85, 0.78, 3.0, 0.3, [("06 / 交付", 10, TEAL, True)])
text(s, 0.82, 1.42, 8.5, 1.2, [("双击，就能用", 48, RGBColor(0xF4, 0xF7, 0xF8), True)])
text(s, 0.85, 2.45, 7.6, 0.4, [("便携 Python + 便携 Ollama + 模型，全在文件夹里。", 13.5, RGBColor(0xB9, 0xC6, 0xCC), False)])
rect(s, 0.85, 3.08, 6.3, 2.95, fill=RGBColor(0xFF, 0xFF, 0xFF), alpha_pct=0.045,
     line=RGBColor(0x2A, 0x3A, 0x42), lw=0.7)
text(s, 1.08, 3.24, 5.9, 2.65, [("AI学生服务台/", 10.5, LIME, True),
                                  ("├─ 启动.bat", 10.5, RGBColor(0xF4, 0xF7, 0xF8), False),
                                  ("├─ runtime/（python + ollama）", 10.5, RGBColor(0xF4, 0xF7, 0xF8), False),
                                  ("├─ models/（语音 + 向量 + qwen3）", 10.5, RGBColor(0xF4, 0xF7, 0xF8), False),
                                  ("├─ rag/（制度原文 + 索引）", 10.5, RGBColor(0xF4, 0xF7, 0xF8), False),
                                  ("├─ labs/（服务台 + agent）", 10.5, RGBColor(0xF4, 0xF7, 0xF8), False),
                                  ("└─ 使用说明.html", 10.5, RGBColor(0xF4, 0xF7, 0xF8), False)], spacing=1.55, font=MONO)
for i, (n, name, desc) in enumerate([("01", "双击 启动.bat", "不用装 Python"),
                                      ("02", "等它就绪", "模型在本地加载"),
                                      ("03", "开口问", "答案带出处")]):
    y = 3.12 + i * 1.0
    text(s, 7.60, y, 0.5, 0.3, [(n, 10, TEAL, True)])
    text(s, 8.15, y - 0.04, 4.3, 0.35, [(name, 15, RGBColor(0xF4, 0xF7, 0xF8), True)])
    text(s, 8.15, y + 0.36, 4.3, 0.3, [(desc, 11, RGBColor(0xB9, 0xC6, 0xCC), False)])
text(s, 0.85, 6.45, 11.8, 0.3, [("离线 · 免安装 · 不写 C 盘 · 不联网", 11, TEAL, True)])

out = sys.argv[1] if len(sys.argv) > 1 else "style_probe.pptx"
prs.save(out)
print("saved", out)
