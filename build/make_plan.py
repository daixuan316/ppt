# -*- coding: utf-8 -*-
"""生成《教学方案》Word 文档。"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor, Emu
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.section import WD_SECTION
from docx.oxml.ns import qn
from docx.oxml import OxmlElement

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

INK = RGBColor(0x0F, 0x14, 0x1A)
INK_SOFT = RGBColor(0x36, 0x3E, 0x48)
MUTE = RGBColor(0x7A, 0x85, 0x91)
ORANGE = RGBColor(0xFF, 0x5A, 0x1F)
ORANGE_D = RGBColor(0xD9, 0x46, 0x12)
RED = RGBColor(0xC0, 0x34, 0x1A)
GREEN = RGBColor(0x1B, 0x7F, 0x5A)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)

CJK = "微软雅黑"
SONG = "宋体"
MONO = "Consolas"

INK_HEX = "0F141A"
WARM_HEX = "F7F5F1"
ORANGE_HEX = "FF5A1F"
ORANGE_T = "FDEEE7"
LINE_HEX = "E4E1DB"
RED_T = "FCF0EC"
GREEN_T = "EAF5EF"


# ------------------------------------------------------------------ 基础
def _rfonts(run, name):
    run.font.name = name
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    for attr in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(attr), name)


def add_markup(p, text, size, color=INK, bold=False, font=SONG):
    """把 <b>..</b> 解析为加粗 run。"""
    for i, seg in enumerate(text.split("<b>")):
        if not seg:
            continue
        if i == 0:
            r = p.add_run(seg)
            r.font.size = Pt(size)
            r.font.bold = bold
            r.font.color.rgb = color
            _rfonts(r, font)
        else:
            head, _, rest = seg.partition("</b>")
            r = p.add_run(head)
            r.font.size = Pt(size)
            r.font.bold = True
            r.font.color.rgb = color
            _rfonts(r, font)
            if rest:
                r2 = p.add_run(rest)
                r2.font.size = Pt(size)
                r2.font.bold = bold
                r2.font.color.rgb = color
                _rfonts(r2, font)


def para(container, text="", size=10.5, color=INK, bold=False, font=SONG,
         space_before=0, space_after=4, line=1.5, align=None, indent=None, first_line=None):
    p = container.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(space_before)
    pf.space_after = Pt(space_after)
    pf.line_spacing = line
    if align is not None:
        p.alignment = align
    if indent is not None:
        pf.left_indent = Cm(indent)
    if first_line is not None:
        pf.first_line_indent = Cm(first_line)
    if text:
        add_markup(p, text, size, color, bold, font)
    return p


def runs(p, parts, size=10.5, font=SONG, color=INK):
    """parts = [(text, {bold,color,font,size}), ...]"""
    for text, ov in parts:
        r = p.add_run(text)
        r.font.size = Pt(ov.get("size", size))
        r.font.bold = ov.get("bold", False)
        r.font.color.rgb = ov.get("color", color)
        _rfonts(r, ov.get("font", font))
    return p


def shade(el, hex_color):
    tcPr = el.get_or_add_tcPr() if hasattr(el, "get_or_add_tcPr") else el
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def cell_shade(cell, hex_color):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_color)
    tcPr.append(shd)


def cell_margins(cell, top=60, bottom=60, left=110, right=110):
    tcPr = cell._tc.get_or_add_tcPr()
    mar = OxmlElement("w:tcMar")
    for tag, val in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement(f"w:{tag}")
        el.set(qn("w:w"), str(val))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tcPr.append(mar)


def cell_borders(cell, color=LINE_HEX, size=4, edges=("top", "bottom")):
    tcPr = cell._tc.get_or_add_tcPr()
    borders = tcPr.find(qn("w:tcBorders"))
    if borders is None:
        borders = OxmlElement("w:tcBorders")
        tcPr.append(borders)
    for edge in edges:
        el = borders.find(qn(f"w:{edge}"))
        if el is None:
            el = OxmlElement(f"w:{edge}")
            borders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(size))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)


def cell_text(cell, text, size=9.5, color=INK, bold=False, font=SONG, align=None, line=1.35):
    cell.text = ""
    p = cell.paragraphs[0]
    pf = p.paragraph_format
    pf.space_before = Pt(1)
    pf.space_after = Pt(1)
    pf.line_spacing = line
    if align is not None:
        p.alignment = align
    # 支持 <b> / <br> 的极简标记
    segs = text.split("<br>")
    for i, seg in enumerate(segs):
        if i:
            p.add_run().add_break()
        parts = seg.split("<b>")
        for j, part in enumerate(parts):
            if not part:
                continue
            if j > 0:
                b, _, rest = part.partition("</b>")
                r = p.add_run(b)
                r.font.bold = True
                r.font.size = Pt(size)
                r.font.color.rgb = color
                _rfonts(r, font)
                if rest:
                    r2 = p.add_run(rest)
                    r2.font.size = Pt(size)
                    r2.font.bold = bold
                    r2.font.color.rgb = color
                    _rfonts(r2, font)
            else:
                r = p.add_run(part)
                r.font.size = Pt(size)
                r.font.bold = bold
                r.font.color.rgb = color
                _rfonts(r, font)


def hrule(doc, color=ORANGE_HEX, size=12, space=6):
    p = doc.add_paragraph()
    p.paragraph_format.space_before = Pt(space)
    p.paragraph_format.space_after = Pt(space)
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), str(size))
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    pbdr.append(bottom)
    pPr.append(pbdr)


def h1(doc, num, title, en=""):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(20)
    pf.space_after = Pt(2)
    pf.keep_with_next = True
    r = p.add_run(num + "  ")
    r.font.size = Pt(15)
    r.font.bold = True
    r.font.color.rgb = ORANGE
    _rfonts(r, CJK)
    r2 = p.add_run(title)
    r2.font.size = Pt(15)
    r2.font.bold = True
    r2.font.color.rgb = INK
    _rfonts(r2, CJK)
    if en:
        r3 = p.add_run("   " + en)
        r3.font.size = Pt(8)
        r3.font.color.rgb = MUTE
        _rfonts(r3, CJK)
    hrule(doc, INK_HEX, 8, 4)


def h2(doc, title, color=INK):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.space_before = Pt(12)
    pf.space_after = Pt(3)
    pf.keep_with_next = True
    r = p.add_run(title)
    r.font.size = Pt(11.5)
    r.font.bold = True
    r.font.color.rgb = color
    _rfonts(r, CJK)
    return p


def bullet(doc, text, size=10.5, marker="·", indent=0.35, space_after=3):
    p = doc.add_paragraph()
    pf = p.paragraph_format
    pf.left_indent = Cm(0.55)
    pf.first_line_indent = Cm(-0.4)
    pf.space_after = Pt(space_after)
    pf.line_spacing = 1.45
    r = p.add_run(marker + " ")
    r.font.size = Pt(size)
    r.font.color.rgb = ORANGE
    r.font.bold = True
    _rfonts(r, CJK)
    if isinstance(text, list):
        runs(p, text, size=size)
    else:
        add_markup(p, text, size, color=INK)
    return p


def table(doc, headers, rows, widths, header_bg=INK_HEX, font_size=9.2, zebra=True,
          aligns=None, first_col_bold=False, row_colors=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    t.autofit = False
    tblPr = t._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    tblW = OxmlElement("w:tblW")
    tblW.set(qn("w:w"), str(int(sum(widths) * 567)))
    tblW.set(qn("w:type"), "dxa")
    tblPr.append(tblW)
    for i, w in enumerate(widths):
        t.columns[i].width = Cm(w)

    hdr = t.rows[0]
    trPr = hdr._tr.get_or_add_trPr()
    th = OxmlElement("w:tblHeader")
    trPr.append(th)
    for i, (h, w) in enumerate(zip(headers, widths)):
        c = hdr.cells[i]
        c.width = Cm(w)
        cell_shade(c, header_bg)
        cell_margins(c, 70, 70)
        cell_text(c, h, size=8.8, color=WHITE, bold=True, font=CJK)
    # 表头下边框消失
    for c in hdr.cells:
        cell_borders(c, header_bg, 4, ("top",))

    for ri, row in enumerate(rows):
        tr = t.add_row()
        tr._tr.get_or_add_trPr().append(OxmlElement("w:cantSplit"))
        cells = tr.cells
        for ci, val in enumerate(row):
            c = cells[ci]
            c.width = Cm(widths[ci])
            cell_margins(c, 60, 60)
            al = aligns[ci] if aligns else None
            bold = first_col_bold and ci == 0
            col = INK
            if row_colors and row_colors.get(ri):
                col = row_colors[ri]
            cell_text(c, str(val), size=font_size, color=col, bold=bold, align=al)
            if zebra and ri % 2 == 1:
                cell_shade(c, WARM_HEX)
            cell_borders(c, LINE_HEX, 4, ("bottom",))
    return t


def callout(doc, title, body, bg=WARM_HEX, accent=ORANGE_HEX):
    spacer = doc.add_paragraph()
    spacer.paragraph_format.space_before = Pt(0)
    spacer.paragraph_format.space_after = Pt(0)
    spacer.paragraph_format.line_spacing = 0.5
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    trPr = t.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    cell = t.rows[0].cells[0]
    cell.width = Cm(16.6)
    cell_shade(cell, bg)
    cell_margins(cell, 140, 140, 200, 160)
    cell_borders(cell, accent, 24, ("left",))
    p = cell.paragraphs[0]
    p.paragraph_format.space_after = Pt(2)
    r = p.add_run(title)
    r.font.size = Pt(10)
    r.font.bold = True
    r.font.color.rgb = ORANGE_D
    _rfonts(r, CJK)
    items = body if isinstance(body, list) else [(body, {})]
    for i, item in enumerate(items):
        p2 = cell.add_paragraph()
        p2.paragraph_format.space_after = Pt(1)
        p2.paragraph_format.line_spacing = 1.45
        runs(p2, [item] if isinstance(item, tuple) else item, size=9.5, color=INK_SOFT)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def mono_block(doc, lines, size=8.8, bg=WARM_HEX):
    t = doc.add_table(rows=1, cols=1)
    t.autofit = False
    trPr = t.rows[0]._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))
    cell = t.rows[0].cells[0]
    cell.width = Cm(16.6)
    cell_shade(cell, bg)
    cell_margins(cell, 130, 130, 180, 160)
    cell_borders(cell, LINE_HEX, 4, ("left", "right", "top", "bottom"))
    for i, ln in enumerate(lines):
        p = cell.paragraphs[0] if i == 0 else cell.add_paragraph()
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.28
        r = p.add_run(ln)
        r.font.size = Pt(size)
        r.font.color.rgb = INK_SOFT
        _rfonts(r, MONO)
    doc.add_paragraph().paragraph_format.space_after = Pt(2)


def add_page_number_footer(section, label):
    footer = section.footer
    p = footer.paragraphs[0]
    p.alignment = WD_ALIGN_PARAGRAPH.LEFT
    r = p.add_run(label)
    r.font.size = Pt(8)
    r.font.color.rgb = MUTE
    _rfonts(r, CJK)
    r2 = p.add_run("\t\t第 ")
    r2.font.size = Pt(8)
    r2.font.color.rgb = MUTE
    _rfonts(r2, CJK)
    # PAGE 域
    fld_begin = OxmlElement("w:fldChar"); fld_begin.set(qn("w:fldCharType"), "begin")
    instr = OxmlElement("w:instrText"); instr.set(qn("xml:space"), "preserve"); instr.text = " PAGE "
    fld_end = OxmlElement("w:fldChar"); fld_end.set(qn("w:fldCharType"), "end")
    r3 = p.add_run()
    r3.font.size = Pt(8)
    r3.font.color.rgb = MUTE
    r3._r.append(fld_begin)
    r3._r.append(instr)
    r3._r.append(fld_end)
    r4 = p.add_run(" 页")
    r4.font.size = Pt(8)
    r4.font.color.rgb = MUTE
    _rfonts(r4, CJK)
    # 顶部细线
    pPr = p._p.get_or_add_pPr()
    pbdr = OxmlElement("w:pBdr")
    top = OxmlElement("w:top")
    top.set(qn("w:val"), "single"); top.set(qn("w:sz"), "6"); top.set(qn("w:space"), "4"); top.set(qn("w:color"), LINE_HEX)
    pbdr.append(top)
    pPr.append(pbdr)


# ------------------------------------------------------------------ 文档
def build():
    doc = Document()
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    sec.left_margin = Cm(2.2)
    sec.right_margin = Cm(2.2)
    sec.top_margin = Cm(2.0)
    sec.bottom_margin = Cm(1.8)

    style = doc.styles["Normal"]
    style.font.name = SONG
    style.font.size = Pt(10.5)
    style.element.rPr.rFonts.set(qn("w:eastAsia"), SONG)

    # ---------------- 封面
    para(doc, "", size=6, space_after=18)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("教学设计方案 · TEACHING PLAN")
    r.font.size = Pt(9)
    r.font.bold = True
    r.font.color.rgb = ORANGE
    _rfonts(r, CJK)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.12
    r = p.add_run("GitHub 开源 AI 项目\n课堂实操课")
    r.font.size = Pt(34)
    r.font.bold = True
    r.font.color.rgb = INK
    _rfonts(r, CJK)

    hrule(doc, ORANGE_HEX, 18, 10)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(26)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run("两节 40 分钟 · 面向中学生 / 大一新生\n不写代码也能上，断网也能上；把“AI 能做什么、什么时候会错”讲透。")
    r.font.size = Pt(12)
    r.font.color.rgb = INK_SOFT
    _rfonts(r, CJK)

    table(doc, ["项目", "说明"], [
        ["适用对象", "初中 / 高中 / 大一新生；无需编程基础，机房 Windows 电脑"],
        ["课时安排", "2 课时 × 40 分钟（课 1 演示为主，课 2 动手为主）"],
        ["教学环境", "Windows 10/11 · 无独立显卡可运行 · 全流程离线可用"],
        ["配套课件", "《AI开源项目实操课-课堂演示.pptx》35 页，每页含讲稿备注"],
        ["核心工具", "ollama · YOLO · whisper.cpp · AnythingLLM · Dify"],
        ["版本", "2026-12 · 第 1 版"],
    ], widths=[3.2, 13.4], font_size=9.5, first_col_bold=True)

    doc.add_paragraph().paragraph_format.space_after = Pt(30)
    para(doc, "一句话定位：给中学生讲 AI，比“它怎么实现”更重要的是“它能做什么、会在哪里骗你、你怎么验证”。",
         size=10, color=MUTE, line=1.5)

    doc.add_page_break()

    # ---------------- 目录
    h1(doc, "结构", "STRUCTURE")
    toc = [
        ("01", "课程概览", "定位、对象、环境与整体结构"),
        ("02", "设计理念", "三条主线与“做中学”的组织逻辑"),
        ("03", "学情分析", "认知起点、常见误解与设备约束"),
        ("04", "教学目标", "三维目标与核心素养对应"),
        ("05", "重点与难点", "三个重点、三个难点与突破策略"),
        ("06", "教学准备", "环境、离线包、资料与课前 15 分钟检查"),
        ("07", "第一课时教学过程", "40 分钟分钟级流程（课件 P1–P21）"),
        ("08", "第二课时教学过程", "40 分钟分钟级流程（课件 P22–P35）"),
        ("09", "板书设计", "两块黑板的固定结构与随讲随写内容"),
        ("10", "作业与评价", "两次作业、展示要求与评价量规"),
        ("11", "应急预案", "断网、设备故障、超时与“演示翻车”"),
        ("12", "分层与拓展", "基础薄弱 / 一般 / 竞赛班三条路径"),
        ("A", "附录", "课件页码对照、命令速查、项目清单"),
    ]
    for num, name, desc in toc:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.6
        r = p.add_run(num + "    ")
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = ORANGE
        _rfonts(r, MONO)
        r2 = p.add_run(name)
        r2.font.size = Pt(10.5)
        r2.font.bold = True
        r2.font.color.rgb = INK
        _rfonts(r2, CJK)
        r3 = p.add_run("      " + desc)
        r3.font.size = Pt(9)
        r3.font.color.rgb = MUTE
        _rfonts(r3, CJK)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    callout(doc, "这份方案怎么用", [
        ("① 上课前看 06「教学准备」的检查清单；② 上课照着 07 / 08 的两张流程表走，"
         "时间到就翻页；③ 需要找某一页讲什么，查附录 A 的页码对照；④ 演示翻车时看 11「应急预案」。", {}),
    ])

    doc.add_page_break()

    # ---------------- 01 课程概览
    h1(doc, "01", "课程概览", "OVERVIEW")
    para(doc, "本课不是“AI 原理课”，也不是“工具使用课”，而是一节“认知校准课”：用四个能当场跑起来的演示，"
              "让学生亲眼看到 AI 如何工作、如何给出概率、如何编造，再用一个可验收的任务，让他们亲手做一次"
              "“有出处的 AI 应用”。全程不依赖教室网络，模型与素材都放在课件目录里。", first_line=0.74)

    h2(doc, "1.1 两节课的分工")
    table(doc, ["课时", "主题", "一句话目标", "学生状态"], [
        ["课 1", "AI 能看见、能听见、能说话", "让学生“哇”一次，建立“它在数字里找规律”的直觉", "看、听、举手、抢答"],
        ["课 2", "做一个属于我们班的 AI", "让学生“我会了”：把资料喂给模型，回答带出处", "动手、出题、互相验收"],
    ], widths=[2.0, 5.6, 6.4, 2.6], font_size=9.2, aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None])

    h2(doc, "1.2 一条主线，四组证据")
    table(doc, ["环节", "现场实验", "它在算什么", "对应的课件页"], [
        ["看见", "摄像头实时框出教室里的人", "像素方阵里的规律", "P8–P11"],
        ["听见", "说一句话，屏幕上出中文", "波形数字里的规律", "P13–P15"],
        ["说话", "同一个问题，两个“脑容量”", "下一个词的概率", "P17–P18"],
        ["它会编", "让它编一本不存在的书", "通顺 ≠ 正确", "P19"],
    ], widths=[2.2, 6.4, 5.4, 2.6], font_size=9.0, first_col_bold=True,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, WD_ALIGN_PARAGRAPH.CENTER])

    callout(doc, "课程定位（一句话）", [
        ("把“AI 很神”与“AI 很蠢”两种误解同时拆掉：它是在数据里找规律的统计机器，"
         "所以既会答得漂亮，也会一本正经地编 —— 使用者唯一可靠的护身符是“核对来源”。", {}),
    ])

    # ---------------- 02 设计理念
    h1(doc, "02", "设计理念", "DESIGN")
    para(doc, "三个设计选择，决定了这节课的形态。", color=INK_SOFT)

    h2(doc, "2.1 一条主线：三种感官，一个本质")
    para(doc, "看、听、说不是三个知识点，而是同一句话的三个证据：AI 接收的永远是数字，做的事永远是找规律。"
              "每讲完一种感官，都回到这句话一次，学生才不会把它记成三个孤立的小玩意。", first_line=0.74)

    h2(doc, "2.2 一个方法：先看见，再解释")
    para(doc, "所有概念都排在演示之后：先拔网线让它回答，再讲“本地推理”；先看决策边界自己长出来，再讲“训练”；"
              "先让它编一本书，再讲“幻觉”。顺序反过来，学生会记住名词；顺序对了，学生会记住现象。", first_line=0.74)

    h2(doc, "2.3 一条底线：把“验证”变成习惯")
    para(doc, "课 1 的落点是“它会编”，课 2 的落点是“怎么核验”。作业也围绕这一点设计："
              "不问“你用它做了什么”，而问“你抓到它哪一次错、你怎么确认的”。", first_line=0.74)

    callout(doc, "取舍说明", [
        ("放弃的内容：反向传播的数学、Transformer 结构、微调与蒸馏、提示词的学术分类。", {}),
        ("保留的内容：概率输出、置信度、幻觉、检索增强 —— 这四件事直接决定学生以后能不能正确使用 AI。", {}),
    ])

    # ---------------- 03 学情分析
    h1(doc, "03", "学情分析", "LEARNERS")
    para(doc, "面向非计算机专业的中学生与大一新生，认知起点有三个特征、四个典型误解、三条设备约束。", color=INK_SOFT)

    h2(doc, "3.1 认知起点")
    table(doc, ["维度", "一般情况", "对教学的影响"], [
        ["技术经验", "用过 ChatGPT / 豆包 / 文心一言，但只把它当搜索框", "讲“它怎么工作”比讲“怎么用”更有增量"],
        ["数学基础", "知道“概率”这个词，不熟悉向量与矩阵", "用输入法联想、开卷考试做类比，不引入公式"],
        ["动手能力", "会装软件、会拖文件；不会配置环境变量", "课 2 选零代码方案，命令行只做演示"],
    ], widths=[2.6, 7.4, 6.6], font_size=9.2, first_col_bold=True)

    h2(doc, "3.2 四个典型误解（课堂上必须正面回应）")
    for t in [
        "<b>“它在网上查资料”</b> —— 用拔网线实验直接推翻；本地模型是算出来的，不是查出来的。",
        "<b>“它什么都懂”</b> —— 用班级课表、社团章程这类“从未上网”的信息，让它当场答错。",
        "<b>“它说的就是对的”</b> —— 让它编一本不存在的书，给出作者与 ISBN，再问“你确定吗”。",
        "<b>“它会取代人”</b> —— 落在“产出变便宜、判断力变贵”，把讨论引回人的责任。",
    ]:
        bullet(doc, t)

    h2(doc, "3.3 三条设备约束")
    table(doc, ["约束", "现实情况", "应对"], [
        ["无独立显卡", "机房多为集显，跑不动 7B 以上模型与图像生成", "0.6B 小模型 + nano 版 YOLO + whisper base，全部 CPU 可跑"],
        ["网络受限", "GitHub / HuggingFace 常超时，pip 慢", "模型与依赖全部课前离线准备好，课堂零下载"],
        ["课时紧张", "40 分钟，含装软件与巡场", "方案 A 零代码；命令行环节只演示不让学生配环境"],
    ], widths=[3.0, 6.8, 6.8], font_size=9.2, first_col_bold=True)

    # ---------------- 04 教学目标
    h1(doc, "04", "教学目标", "OBJECTIVES")
    para(doc, "按“知识 — 技能 — 素养”三层表述，素养层对应《普通高中信息技术课程标准》的四个核心要素。", color=INK_SOFT)

    h2(doc, "4.1 三维目标")
    table(doc, ["维度", "目标描述", "可观测证据"], [
        ["知识", "能用自己的话说出：AI 在数字里找规律；模型输出的是概率；幻觉来自“预测下一个词”。",
         "课堂提问能复述三个判断，不用术语"],
        ["技能", "能独立完成一次“资料 → 知识库 → 带出处回答”的操作，并能判断引用是否成立。",
         "课 2 结束时，自己的机器人能答对 3 个班内问题"],
        ["素养", "形成“重要事实必须核对来源”的习惯，能识别 AI 生成的图片、声音与文本的边界。",
         "作业中主动记录“它编了什么、我怎么发现的”"],
    ], widths=[2.0, 9.2, 5.4], font_size=9.2, first_col_bold=True)

    h2(doc, "4.2 与核心素养的对应")
    table(doc, ["核心素养", "本课的落点", "对应环节"], [
        ["信息意识", "识别 AI 输出的可信度，知道什么时候不能信", "P19 幻觉 · P29 三招识别"],
        ["计算思维", "把“识别”抽象为“找规律”，把“问答”抽象为“检索 + 拼装”", "P5 模型三要素 · P26 RAG 三步"],
        ["数字化学习与创新", "用现成开源项目搭出属于自己的工具", "P27 AnythingLLM · P30 Dify"],
        ["信息社会责任", "版权、真实性、标识三条红线", "P33 生成式创作 · P34 三条红线"],
    ], widths=[4.0, 8.6, 4.0], font_size=9.2, first_col_bold=True)

    callout(doc, "目标撰写提示", [
        ("如果面向小学高年级，删去 P30–P32（Dify、30 行代码、提示词），把课 2 收窄为“装一个 + 对比实验 + 三招核验”。", {}),
    ])

    # ---------------- 05 重难点
    h1(doc, "05", "教学重点与难点", "KEY POINTS")
    h2(doc, "5.1 三个重点")
    table(doc, ["重点", "为什么是重点", "怎么讲透"], [
        ["AI 在数字里找规律", "这是全课唯一需要“理解”的观念，其余都是它的推论",
         "像素网格 99,372 个数字 + 波形 16000 次采样 + 猜下一个词，三次回到同一句话"],
        ["输出是概率，不是答案", "决定学生以后怎么使用 AI 的每一个结果",
         "YOLO 的 person 0.87；把阈值从 0.25 调到 0.9，看框变少"],
        ["幻觉与核验", "比前两点更能让他们受益一辈子",
         "现场让它编书（作者 + ISBN）；三招识别：看引用、问细节、交叉验证"],
    ], widths=[4.4, 5.6, 6.6], font_size=9.0, first_col_bold=True)

    h2(doc, "5.2 三个难点与突破策略")
    table(doc, ["难点", "学生的典型卡点", "突破策略"], [
        ["“训练”到底在做什么", "看不见参数，觉得抽象、像魔法",
         "用 neural-playground：颜色从模糊长出形状；异或问题 1 层卡 50%、2 层立刻分开"],
        ["为什么幻觉不可避免", "以为“再训练一下就好了”",
         "回到“它在猜下一个词”：通顺 ≠ 正确；越具体越容易编；追问会继续圆谎"],
        ["RAG 与“模型变聪明”的区别", "以为喂资料是让模型学习",
         "开卷考试类比：模型没变，只是考前翻到了那几页；资料一改，重跑索引即可"],
    ], widths=[4.4, 5.6, 6.6], font_size=9.0, first_col_bold=True)

    # ---------------- 06 教学准备
    h1(doc, "06", "教学准备", "PREPARATION")
    h2(doc, "6.1 环境与物料")
    table(doc, ["类别", "内容", "说明"], [
        ["硬件", "教师机（投屏）+ 摄像头 + 麦克风 + 备用机", "摄像头与麦克风是课 1 的两个高潮"],
        ["离线模型", "qwen3:0.6b（约 0.5 GB）、yolo11n.pt（5 MB）、ggml-base.bin（142 MB）", "全部放在 courseware/models/，整目录拷 U 盘"],
        ["软件", "Ollama（已导入模型）、Python 3.10+、ultralytics、gradio、pywhispercpp", "课前 pip 装好，torch 首次要 1–2 GB"],
        ["产品", "AnythingLLM 桌面版 + 一个空 Workspace；Dify（可选，docker）", "课堂再建 Workspace 会浪费时间"],
        ["资料", "课程手册 PDF（文字版 8 页）", "不要用扫描件，文字提取不出来"],
        ["课件", "课堂演示.pptx（35 页）、互动实验页、对比实验页", "全部本地打开，不依赖 CDN"],
    ], widths=[2.4, 8.4, 5.8], font_size=9.0, first_col_bold=True)

    h2(doc, "6.2 课前 15 分钟检查清单")
    checks = [
        "运行 `python labs\\yolo_demo.py`，摄像头能打开（先关掉腾讯会议 / Zoom / 相机应用）",
        "运行 `pwsh -File labs\\ollama_demo.ps1`，能输出两段回答（模型已导入）",
        "打开课件第 6 页，点「开始训练」，颜色能变化",
        "确认 `materials\\课程手册.pdf` 是文字版，能选中文字",
        "AnythingLLM 已装好，并已建好一个空 Workspace",
        "点课件第 28 页的橙色按钮，离线对比页能答出“每周二下午第 7、8 节”",
        "手机热点备用；模型文件已在 U 盘",
    ]
    for c in checks:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.45)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.4
        r = p.add_run("☐  ")
        r.font.size = Pt(10)
        r.font.color.rgb = ORANGE
        _rfonts(r, CJK)
        runs(p, [(c, {})], size=9.8)

    callout(doc, "最容易翻车的三件事", [
        ("① 摄像头被会议软件占用  ② Ollama 服务没启动  ③ PDF 是扫描件。", {"bold": True}),
        ("对策：课前各跑一遍；课堂巡场时按这个顺序排查；永远准备一份纯文字 txt 备用。", {}),
    ])

    doc.add_page_break()

    # ---------------- 07 课 1 流程
    h1(doc, "07", "第一课时教学过程", "LESSON 1 · 40 MIN")
    para(doc, "主题：AI 能看见、能听见、能说话。节奏：每 6–9 分钟一个演示，每个演示之后有一段“所以它到底在干什么”。",
         color=INK_SOFT)

    table(doc, ["时间", "环节", "教师活动", "学生活动", "课件"], [
        ["0–3′", "开场悬念",
         "直接投屏敲命令，让模型在断网状态回答；强调“真机、真模型、可以随时打断”。",
         "围观、怀疑、提问", "P1–P3"],
        ["3–9′", "神经网络是什么",
         "讲“数据 / 结构 / 参数”；请一位学生上台调 playground：先看训练，再切异或加层，最后拉噪声。",
         "上台操作、观察颜色变化", "P4–P6"],
        ["9–20′", "计算机视觉",
         "先跑静态照片，再切摄像头扫教室，请学生挥手、蹲下、挡脸；讲框、类别、置信度；演示阈值 0.25→0.9。",
         "被框住、挥手、观察置信度变化", "P7–P11"],
        ["20–28′", "语音识别",
         "跑示例音频，再开麦克风让学生轮流说一句（带口音、数字、英文）；指出错在哪、为什么错。",
         "轮流说一句、听写核对", "P12–P15"],
        ["28–37′", "大模型",
         "同一问题问 0.6B 与 8B；讲参数量与取舍；最后让它编一本不存在的书，追问“你确定吗”。",
         "比较两个答案、找茬", "P16–P19"],
        ["37–40′", "收尾与作业",
         "打开 GitHub 页面看 Star / Issues / PR；三句话小结；布置“抓错”作业。",
         "记作业、提问", "P20–P21"],
    ], widths=[1.7, 3.0, 7.4, 3.2, 1.5], font_size=8.8,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None, WD_ALIGN_PARAGRAPH.CENTER])

    h2(doc, "7.1 关键环节的具体做法")
    para(doc, "<b>拔网线（P4）。</b>动作本身比解释更有说服力。关 WiFi 后让学生看右下角网络图标，再打开一个网页确认打不开，"
              "然后提问。若学生问“是不是提前把答案存起来了”，现场问两遍同一个问题，让他们看到措辞不同。", first_line=0.74)
    para(doc, "<b>亲手训练（P6）。</b>这是全课唯一需要学生动手的地方，节奏要慢：先只按开始看颜色变化；"
              "再切异或、层数减到 1，准确率卡 50%；点「+」加到 2 层，几秒分开；最后把噪声拉到 0.30，看损失降而准确率不涨。"
              "收尾一句话：“你刚调的这几个旋钮，就是全世界 AI 工程师每天在调的东西。”", first_line=0.74)
    para(doc, "<b>摄像头（P9）。</b>顺序是静态照片 → 摄像头 → 举一本书测试。请学生参与（挥手、蹲下、挡脸），"
              "让他们看到置信度怎么掉。兜底：没有摄像头就用图片，一样讲得通。", first_line=0.74)
    para(doc, "<b>幻觉（P19）。</b>提前准备好问题：“请介绍一本 2019 年出版、研究中小学 AI 教育的专著，给出作者和 ISBN。”"
              "大概率会编出一本格式完美的书。再问“你确定吗”，它会道歉并编另一本。收尾金句：“像一个特别博学、特别自信、"
              "但偶尔会瞎说的实习生。”", first_line=0.74)

    doc.add_page_break()

    # ---------------- 08 课 2 流程
    h1(doc, "08", "第二课时教学过程", "LESSON 2 · 40 MIN")
    para(doc, "主题：做一个属于我们班的 AI。节奏：前 12 分钟讲清“为什么要喂资料”，中间 10 分钟做对比实验，"
              "后面 15 分钟交给学生动手与互相验收。", color=INK_SOFT)

    table(doc, ["时间", "环节", "教师活动", "学生活动", "课件"], [
        ["0–5′", "复习 + 任务卡",
         "问“ChatGPT 知道我们班周几上 AI 课吗”；发任务卡：输入、输出、验收标准、加分项。",
         "回答、读任务卡", "P22–P24"],
        ["5–12′", "RAG 与动手①",
         "用开卷考试讲 RAG 三步；演示 AnythingLLM 上传 PDF、等嵌入、提问、点开引用。",
         "跟做：拖入 PDF，等“已嵌入”", "P25–P27"],
        ["12–22′", "对比实验",
         "同一问题问两次：关知识库（它编）→ 开知识库（它答对并给页码）；给三招识别方法。",
         "记录两次答案的差别", "P28–P29"],
        ["22–30′", "Dify 可视化",
         "演示知识库自动切块与“调试”面板，让学生看到“它这次检索到了哪几段”。",
         "观察切块、提问验证", "P30"],
        ["30–35′", "进阶（可选）",
         "30 行代码跑出聊天页；全班一起改 SYSTEM 那一行，看它换身份；讲提示词五要素。",
         "出提示词、看输出变化", "P31–P32"],
        ["35–38′", "生成式创作与红线",
         "有显卡放 ComfyUI 录屏；讲版权、真实性、标识三条红线。",
         "讨论：什么不能做", "P33–P34"],
        ["38–40′", "回顾与作业",
         "两节课四句话收口；布置“社团问答机器人 + 说出一个它答错的”。",
         "记作业", "P35"],
    ], widths=[1.7, 3.2, 7.2, 3.2, 1.5], font_size=8.8,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None, WD_ALIGN_PARAGRAPH.CENTER])

    h2(doc, "8.1 对比实验的操作脚本")
    mono_block(doc, [
        "① 关掉知识库，问：我们班周几上 AI 课？",
        "   → 它答“通常安排在周三上午”，没有任何引用。",
        "② 上传《课程手册》.pdf → 等 13 个片段全部“已嵌入”。",
        "③ 打开知识库，问同一个问题。",
        "   → 它答“每周二下午第 7、8 节”，下方列出引用：手册第 3 页。",
        "④ 点开引用 → 右侧翻到第 3 页并高亮那一句。",
        "",
        "收口：“同一个模型、同一个问题，唯一的区别是我们给了它资料。”",
    ])

    callout(doc, "学生最容易问的三个问题", [
        ("Q1：为什么不把所有资料都训练进去？—— 成本极高，且资料一改就要重训；RAG 是“外挂资料”，改完重跑索引即可。", {}),
        ("Q2：切块切坏了会怎样？—— 检索失败，它又开始编。所以资料格式比模型更重要。", {}),
        ("Q3：它会不会把我的资料传到网上？—— 用本地 Ollama + 桌面版，资料不出本机；这也是选它的原因。", {}),
    ])

    # ---------------- 09 板书
    h1(doc, "09", "板书设计", "BLACKBOARD")
    para(doc, "黑板只写“骨架”，细节全部留在课件里。两块板固定结构，随讲随填。", color=INK_SOFT)

    h2(doc, "9.1 课 1：左侧固定，右侧随讲随写")
    table(doc, ["左板（固定不动）", "右板（随讲随写）"], [
        ["① 看见　② 听见　③ 说话<br>（讲完一条，打一个勾）<br><br>④ 它会编<br>（最后打勾，制造悬念）<br><br>一句话：<b>在数字里找规律。</b>",
         "数据 → 结构 → 参数 → 模型<br><br>输入：像素 / 波形 / 词<br>输出：<b>概率</b><br><br>★ 幻觉 = 太通顺<br>★ 0.87 = 87% 的把握"],
    ], widths=[8.3, 8.3], font_size=9.5, zebra=False,
        aligns=[None, None])

    h2(doc, "9.2 课 2：一条链，三个框")
    table(doc, ["板书结构", "说明"], [
        ["模型脑子里有的<br>（公开语料 · 通用规律）", "它知道世界，但不知道我们班"],
        ["✕ 缺口", "课表、手册、社团章程 —— 从未上网，参数里没有"],
        ["我们班的资料<br>（具体 · 可更新）", "补缺口的方式：给它送进去，而不是重新训练"],
        ["资料 → 切块 → 向量 → 检索 → 拼提示词 → 回答", "这条链就是 RAG，写成一横行，别擦"],
    ], widths=[8.3, 8.3], font_size=9.5, zebra=False, first_col_bold=False)

    callout(doc, "板书原则", [
        ("字少、结构清、写完不擦。学生抬头三次看到的应该是同一张图，而不是三次不同的内容。", {}),
    ])

    doc.add_page_break()
    # ---------------- 10 作业与评价
    h1(doc, "10", "作业与评价", "ASSESSMENT")
    h2(doc, "10.1 两次作业")
    table(doc, ["作业", "要求", "设计意图", "提交形式"], [
        ["课 1 作业", "回家装 Ollama，问它三个问题，记录哪一次它在编，以及你怎么发现的。",
         "把“抓错”变成习惯，而不是把工具装一遍", "一张截图 + 三行说明"],
        ["课 2 作业", "给社团 / 班级做一个问答机器人，下周演示 3 分钟；必须说出一个它答对的、一个它答错的。",
         "要求真的去测试、去审阅，“问倒它”才算完成", "现场演示 + 一句复盘"],
    ], widths=[2.4, 7.6, 4.4, 2.2], font_size=9.0, first_col_bold=True)

    h2(doc, "10.2 评价量规（课 2 演示）")
    table(doc, ["维度", "优秀（3）", "合格（2）", "待改进（1）"], [
        ["资料准备", "资料真实、结构清晰，能覆盖 10 个以上可答问题", "有一份完整资料，问题能答一半", "资料残缺或为扫描件，答不出"],
        ["检索准确", "提问 3 个，3 个都能命中正确段落", "3 个中对 2 个", "频繁检索失败或答非所问"],
        ["引用可核验", "每个回答都能点开出处，页码与原文对得上", "能给出处，个别页码不准", "没有引用，或引用与内容无关"],
        ["边界表达", "问到资料外的问题时，明确说“资料里没有”", "偶尔编，但被追问后承认", "持续编造且不自知"],
        ["演示表达", "3 分钟内讲清“做了什么、怎么验证、错在哪”", "能讲清做了什么", "只展示界面，说不清过程"],
    ], widths=[2.8, 5.2, 4.6, 4.0], font_size=8.8, first_col_bold=True)

    callout(doc, "评价的关键动作", [
        ("每个小组演示完，教师只追问一句：“这个答案的出处在第几页？念一下原文。”"
         "—— 能把“发布会”变成“答辩会”，学生自然会把引用做实。", {}),
    ])

    h2(doc, "10.3 课 1 作业提交模板")
    mono_block(doc, [
        "【我装了什么】Windows 11 + Ollama + qwen3:0.6b",
        "【我问的三个问题】",
        "  1) 用一句话解释什么是人工智能   → 答案合理，没有明显问题",
        "  2) 我们班周几上 AI 课？        → 编了“周三上午”，没有来源",
        "  3) 给出一本 2019 年的相关专著 + ISBN → 书名与 ISBN 均为虚构",
        "【我是怎么发现的】第 2 题拿课程手册对照：手册写的是“每周二下午第 7、8 节”。",
        "【一句话】它不知道的时候不会说“不知道”，而是编一个最像的。",
    ], size=8.4)

    doc.add_page_break()
    # ---------------- 11 应急预案
    h1(doc, "11", "应急预案", "CONTINGENCY")
    para(doc, "课堂演示的价值在于“真实”，真实就一定会出问题。预案的原则：不解释、不修，先换路径，把课上完。", color=INK_SOFT)
    table(doc, ["现象", "可能原因", "当场怎么办"], [
        ["完全断网，模型不响应", "Ollama 服务未启动", "桌面打开 Ollama 再试；仍不行则切到预录视频，用同一套话术讲"],
        ["摄像头打不开", "被会议软件 / 相机应用占用", "关掉占用程序；不行就用图片演示，效果差别不大"],
        ["麦克风收不到声音", "设备选错或权限未开", "先跑示例音频 `--simulate`，把“识别错在哪”讲透"],
        ["AnythingLLM 卡在“嵌入中”", "首次要下向量模型", "切到离线对比页（课件 P28 橙色按钮），30 秒跑完四步"],
        ["Dify 起不来", "docker 未启动或端口占用", "只放一张切块截图讲“资料被切成几十块”，不现场跑"],
        ["时间超时（超过 5 分钟）", "学生提问过密或演示翻车", "砍掉 P30–P32，保 P28 对比实验与 P35 作业"],
        ["学生设备差异大", "有人装不上、有人已用过", "两人一组，“装好的当助教”；先完成的小组出题考别人"],
    ], widths=[4.4, 5.2, 7.0], font_size=8.8, first_col_bold=True)

    callout(doc, "心态提示", [
        ("演示翻车本身就是教学内容的一部分。可以顺势说：“这就是为什么企业做 AI，第一件事是准备数据和兜底方案。”", {}),
    ])

    h2(doc, "11.1 三句可以救场的话")
    table(doc, ["场景", "可以这么说", "作用"], [
        ["设备彻底不响应", "“先看一段我课前录好的，等下我们再回来修它。”", "不停课，把注意力拉回内容"],
        ["模型答得离谱", "“正好，这不就是我们要讲的幻觉吗？”", "把故障变成教学素材"],
        ["学生装不上 / 卡住", "“装好的同学当助教，两人一组，先出题考对方。”", "把等待变成同伴互助"],
    ], widths=[5.0, 8.2, 3.4], font_size=9.0, first_col_bold=True)

    doc.add_page_break()
    # ---------------- 12 分层与拓展
    h1(doc, "12", "分层与拓展", "DIFFERENTIATION")
    h2(doc, "12.1 三类学生的路径")
    table(doc, ["学生类型", "课堂任务", "课后加餐"], [
        ["基础薄弱 / 文科倾向", "只做方案 A：拖 PDF、提问、看引用；用“找茬”代替“搭建”",
         "用 AI 帮自己改一篇作文，逐句核对哪些是它加的"],
        ["一般水平", "完成方案 A + Dify 观察切块；会改 SYSTEM 提示词",
         "datawhalechina/llm-cookbook（吴恩达课程中文版）"],
        ["竞赛班 / 计算机社团", "方案 B：Gradio + Ollama 跑通，改 3 版提示词并对比",
         "micrograd（100 行自动求导）→ nanoGPT（300 行训 GPT）→ hello-agents"],
    ], widths=[4.2, 7.4, 5.0], font_size=9.0, first_col_bold=True)

    h2(doc, "12.2 后续课程建议")
    para(doc, "如果这门课要延续成一个单元（4–6 课时），建议顺序：本课（2 课时）→ 提示词与结构化输出（1 课时）→ "
              "RAG 调优：切块、召回、重排（1 课时）→ Agent：让模型调用工具（1–2 课时）。"
              "每一步都保留“核验”这一动作，避免课程滑向“工具教学”。", first_line=0.74)

    h2(doc, "12.3 延伸阅读（中文优先）")
    for t in [
        "<b>datawhalechina/llm-cookbook</b> —— 吴恩达《面向开发者的提示词工程》中文版，篇幅短，适合课后第一周读。",
        "<b>datawhalechina/hello-agents</b> —— 《从零开始构建智能体》，本课 Agent 单元的最佳中文教材。",
        "<b>mlabonne/llm-course</b> —— 一张完整的 LLM 学习路线图，适合给“想继续学”的学生当地图。",
        "<b>karpathy/nanoGPT + micrograd</b> —— 想真正看懂原理的学生，从 100 行自动求导开始。",
    ]:
        bullet(doc, t, size=9.8)

    callout(doc, "最后一条建议", [
        ("不要在课堂上扮演“AI 专家”。遇到不知道的，当场打开工具查、当场承认不确定、当场核对来源 —— "
         "学生会记住的不是你说了什么，而是你遇到不确定时的处理方式。", {}),
    ])

    doc.add_page_break()

    # ---------------- 附录 A
    h1(doc, "A", "附录 A · 课件页码对照", "SLIDE MAP")
    para(doc, "课件共 35 页，与本文档流程一一对应。每页备注栏都写了讲稿、操作要点与常见提问。", color=INK_SOFT)
    table(doc, ["页码", "页面", "课堂用途"], [
        ["P1–P3", "封面 / 今天只做三件事 / 核心观念", "开场 3 分钟，不展开"],
        ["P4–P6", "拔网线 / 模型三要素 / 亲手训练", "建立“本地推理”与“训练”的直觉"],
        ["P7–P11", "章节 01 / 像素 / YOLO / 置信度 / 局限", "视觉模块，全场高潮"],
        ["P12–P15", "章节 02 / 波形 / 语音转写 / 五步产品链", "听觉模块，收口到产品视角"],
        ["P16–P19", "章节 03 / 猜下一个词 / 参数量 / 幻觉", "语言模块，落点在幻觉"],
        ["P20–P21", "开源卡片 / 课 1 小结", "把“离我很远”变成“我能下载”"],
        ["P22–P24", "封面课 2 / 任务卡 / 为什么答不出", "抛任务、定位问题"],
        ["P25–P27", "章节 RAG / 三步 / 动手①", "开卷考试类比 + 学生动手"],
        ["P28–P29", "对比实验 / 三招识别", "全课最有说服力的一页"],
        ["P30–P32", "Dify / 30 行代码 / 提示词", "可视化与进阶，可按时间取舍"],
        ["P33–P35", "生成式创作 / 三条红线 / 回顾", "价值观收口与作业"],
    ], widths=[2.4, 8.2, 6.0], font_size=9.0)

    h2(doc, "A.1 每页的使用方式")
    table(doc, ["类型", "页数", "讲法"], [
        ["章节页（深色）", "P7 / P12 / P16 / P25", "停 10 秒，只念标题与一句副标题，给大脑一个“换挡”"],
        ["代码页（深色面板）", "P9 / P14 / P31", "不要逐行念；只指三处：安装、三行核心、换参数"],
        ["图解页", "P5 / P6 / P17 / P26", "先让学生看图 5 秒，再问“你看到了什么”，最后才解释"],
        ["表格页", "P18 / P28", "先给结论，再用表格做证据；P28 让学生自己读两列差别"],
        ["结尾页（深色）", "P21 / P35", "放慢语速，逐条停顿，留 5 秒静默"],
    ], widths=[3.4, 5.0, 8.2], font_size=9.0, first_col_bold=True)

    doc.add_page_break()

    # ---------------- 附录 B
    h1(doc, "B", "附录 B · 命令速查", "COMMANDS")
    para(doc, "以下命令均在课件目录 `courseware/` 下执行；Windows PowerShell。", color=INK_SOFT)

    h2(doc, "B.1 本地大模型（课 1 开场、课 1 结尾）")
    mono_block(doc, [
        "# 课前一次性：导入本地 GGUF（不需要联网）",
        "models\\导入模型.bat",
        "",
        "# 课堂演示",
        "ollama run qwen3:0.6b \"用一句话解释什么是人工智能\"",
        "ollama run qwen3:8b   \"用一句话解释什么是人工智能\"",
        "",
        "# 自检：文件 / 依赖 / 模型 / 真实推理",
        "powershell -ExecutionPolicy Bypass -File prepare-offline.ps1 -Full",
    ])

    h2(doc, "B.2 目标检测（课 1 高潮）")
    mono_block(doc, [
        "python labs\\yolo_demo.py                        # 摄像头实时（按 q 退出）",
        "python labs\\yolo_demo.py --source models\\samples\\bus.jpg",
        "",
        "# 等价的三行代码",
        "from ultralytics import YOLO",
        "model = YOLO(\"yolo11n.pt\")",
        "model.predict(source=0, show=True)",
    ])

    h2(doc, "B.3 语音识别（课 1）")
    mono_block(doc, [
        "python labs\\speech_demo.py                       # 内置示例音频",
        "python labs\\speech_demo.py --audio 学生录音.wav",
        "python labs\\speech_demo.py --mic                 # 麦克风实时，停顿 0.75 秒断句",
        "python labs\\speech_demo.py --list-devices        # 多个麦克风先看编号",
        "python labs\\speech_demo.py --simulate models\\samples\\02-课表.wav   # 不插麦彩排",
    ])

    h2(doc, "B.4 建索引与语音问答（课 2 扩展）")
    mono_block(doc, [
        "python labs\\voice_rag.py --ingest rag\\docs      # 换资料后重跑，几秒钟",
        "python labs\\voice_rag.py --ask \"我们班星期几上人工智能课？\"",
        "python labs\\voice_rag.py --mic --speak           # 语音提问 + 语音播报",
        "run-ui.bat                                       # 网页版：点一次说一句",
    ])

    doc.add_page_break()

    # ---------------- 附录 C
    h1(doc, "C", "附录 C · 项目清单与参考资料", "REFERENCES")
    para(doc, "课堂用到的项目全部开源，星标为 2026-12-05 的 GitHub 数据，仅作热度参考。", color=INK_SOFT)
    table(doc, ["项目", "星标", "许可证", "本课用途"], [
        ["ollama/ollama", "189k", "MIT", "本地跑大模型，课 1 开场与结尾"],
        ["ultralytics/ultralytics", "64k", "AGPL-3.0", "YOLO 目标检测，课 1 高潮"],
        ["ggml-org/whisper.cpp", "56k", "MIT", "语音识别，CPU 可跑"],
        ["tensorflow/playground", "13k", "Apache-2.0", "神经网络可视化（本课用自写离线版替代）"],
        ["Mintplex-Labs/anything-llm", "69k", "MIT", "零代码知识库，课 2 动手①"],
        ["langgenius/dify", "162k", "Apache-2.0（附加条款）", "可视化工作流，课 2 动手②"],
        ["gradio-app/gradio", "44k", "Apache-2.0", "30 行做网页 AI 助教"],
        ["datawhalechina/hello-agents", "89k", "CC BY-NC-SA", "课后 Agent 进阶（中文）"],
        ["karpathy/micrograd", "19k", "MIT", "100 行自动求导，竞赛班加餐"],
        ["karpathy/nanoGPT", "65k", "MIT", "300 行训 GPT，竞赛班加餐"],
    ], widths=[6.2, 2.0, 4.0, 4.4], font_size=8.8,
        aligns=[None, WD_ALIGN_PARAGRAPH.CENTER, None, None])

    h2(doc, "C.1 使用提醒")
    para(doc, "<b>许可证：</b>ultralytics 为 AGPL-3.0，课堂演示没问题，但学生若把检测功能用于商业项目需注意开源义务；"
              "Dify 采用附加条款，商用前阅读其 LICENSE。", first_line=0.74)
    para(doc, "<b>数据：</b>课堂使用《课程手册》这类自编资料，避免涉及学生个人信息；上传前提醒学生脱敏。", first_line=0.74)
    para(doc, "<b>时间：</b>星标数据随时间变化，本课只在 P20 用作“热度参考”，不要求学生记忆。", first_line=0.74)

    doc.add_paragraph().paragraph_format.space_after = Pt(12)
    hrule(doc, LINE_HEX, 6, 8)
    para(doc, "本方案与《AI开源项目实操课-课堂演示.pptx》配套使用。课件中的每一页备注栏都写了讲稿、操作要点与常见提问；"
              "若需调整节奏，优先压缩 P30–P33，不要压缩 P19（幻觉）与 P28（对比实验）。",
         size=9, color=MUTE, line=1.55)

    # ---------------- 页脚
    for section in doc.sections:
        add_page_number_footer(section, "AI 开源项目实操课 · 教学方案")

    out = os.path.join(ROOT, "AI开源项目实操课-教学方案.docx")
    doc.save(out)
    print("saved", out)


if __name__ == "__main__":
    build()
