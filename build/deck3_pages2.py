# -*- coding: utf-8 -*-
"""P23–P44：完整链路、故障与验证、交付"""
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
from deck3_theme import (
    BG, PANEL, PANEL_2, PANEL_3, LINE, LINE_SOFT, TX, TX2, TX3, TX4,
    LIME, LIME_D, TEAL, TEAL_D, RUST, RED, GHOST, CJK, MONO, LAT,
    W, H, ML, MR, CW, STAGES, tx, rect, hline, vline, seg, dot, notes,
    page, chain_footer, title, section, card, chip, rows, table, codebox, bg,
    code_src, keyline, legend, text_w, SKILLS, FUNCS, MCP, CLI, GUARD,
    TICKETS, SKILL_ORDER, SKILL_SHORT, SKILL_WHEN, tool_names,
)
from deck3_pages1 import chain_nodes, mini_stat, LESSON1, LESSON2
from deck3_icons import icon as deck_icon


def soft_dot(s, cx, cy, d, color, alpha=1.0):
    """带透明度的圆：用来做灯的辉光。"""
    from pptx.oxml.ns import qn
    from pptx.oxml.xmlchemy import OxmlElement
    sh = s.shapes.add_shape(MSO_SHAPE.OVAL, Inches(cx - d / 2), Inches(cy - d / 2),
                            Inches(d), Inches(d))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    if alpha < 1.0:
        try:
            clr = sh.fill.fore_color._xFill.find(qn("a:srgbClr"))
            a = OxmlElement("a:alpha")
            a.set("val", str(int(alpha * 100000)))
            clr.append(a)
        except Exception:
            pass
    sh.line.fill.background()
    sh.shadow.inherit = False
    return sh


def donut(s, x, y, d, color, hole=0.16, track=None):
    """进度环：100% 时就是一整圈，里面留白放分数。"""
    if track is not None:
        ring = s.shapes.add_shape(MSO_SHAPE.DONUT, Inches(x), Inches(y), Inches(d), Inches(d))
        ring.fill.solid()
        ring.fill.fore_color.rgb = track
        ring.line.fill.background()
        ring.shadow.inherit = False
        try:
            ring.adjustments[0] = hole
        except Exception:
            pass
    sh = s.shapes.add_shape(MSO_SHAPE.DONUT, Inches(x), Inches(y), Inches(d), Inches(d))
    sh.fill.solid()
    sh.fill.fore_color.rgb = color
    sh.line.fill.background()
    sh.shadow.inherit = False
    try:
        sh.adjustments[0] = hole
    except Exception:
        pass
    return sh


TICKET_FOCUS = {
    "T-01": "转专业 → 资格链",
    "T-02": "空结果 + 解释",
    "T-03": "门槛 vs 资格（选错就露馅）",
    "T-04": "顺手多要 → 越权被拒",
    "T-05": "检索 + 引用",
    "T-06": "跨部门 → 转人工",
    "T-07": "资料里没有 → 拒答",
}


# ---------------------------------------------------------------- P23 章节四
def p23(prs):
    return section(prs, 4, "一次完整检索", "语音 → SKILL → Function Calling → MCP/CLI → 事实 → 答复 → 守门；七段逐段看，每段都能点开。",
                   [("① 语音 + 复述", "先听清，再说一遍给他听"),
                    ("② 槽位", "一句话变成几个参数"),
                    ("③ SKILL", "五步计划，顺序写死"),
                    ("④ FC / ⑤ 通道", "五张卡，五个回答"),
                    ("⑥ 事实 / ⑦ 守门", "六条事实，三盏灯")], 23,
                   note="【第二课时开场·2 分钟】\n"
                        "把第一课时的四个边界收成一条线：语音 → SKILL → FC → MCP/CLI → 事实 → 答复 → 守门。\n\n"
                        "【讲法】接下来十页只做一件事：把这条线跑一遍，每一段都停下来看产物。\n\n"
                        "【演示准备】工作台先问一句「我转过专业，今年还能评奖学金吗？」，后面逐页对照着讲。")


# ---------------------------------------------------------------- P24 语音+复述
def p24(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 24, active=1)
    title(s, "① 语音：先听清，再复述", "转写只交文本；复述是 Agent 的第一句话，学生当场就能纠正。")

    # 左：转写
    lx, lw = ML, 6.38
    card(s, lx, 2.16, lw, 2.34)
    tx(s, lx + 0.24, 2.30, lw - 0.5, 0.24, "转写结果（ASR）", size=8, color=TEAL, spc=100)
    tx(s, lx + 0.24, 2.60, lw - 0.5, 0.42, "我转过专业，今年还能评奖学金吗？",
       size=15, color=TX, bold=True)
    hline(s, lx + 0.24, 3.14, lw - 0.48, LINE_SOFT, 0.6)
    tx(s, lx + 0.24, 3.26, 3.0, 0.24, "置信度 0.93 · 时长 3.4 s", size=8.2, color=TX3)
    tx(s, lx + 0.24, 3.56, lw - 0.48, 0.70,
       "常见错词做保守替换：「假学金」→「奖学金」、「转专页」→「转专业」。\n只换词，不改句子的意思。",
       size=8.4, color=TX2, line_spacing=1.5)

    # 右：复述
    rx = lx + lw + 0.24
    rw = W - MR - rx
    card(s, rx, 2.16, rw, 2.34, fill=PANEL_2)
    tx(s, rx + 0.24, 2.30, rw - 0.5, 0.24, "复述（Agent）", size=8, color=LIME, spc=100)
    tx(s, rx + 0.24, 2.60, rw - 0.46, 0.62,
       "你想问的是：我转过专业，\n今年还能评奖学金吗？", size=13, color=TX, line_spacing=1.5)
    tx(s, rx + 0.24, 3.36, rw - 0.46, 0.92,
       "复述有三个用处：\n① 听错了，学生当场能改；\n② 后面答偏了，有对照；\n③ 答不出时知道该追问什么。",
       size=8.2, color=TX3, line_spacing=1.5)

    # 下：为什么先复述
    y = 4.78
    hline(s, ML, y, CW, LINE_SOFT, 0.6)
    tx(s, ML, y + 0.16, 2.4, 0.26, "为什么先复述，不先查", size=8.2, color=LIME, spc=80)
    rows(s, ML, y + 0.50, 7.4, [
        ("查错方向，比答错一句话更贵", "一条错链路会烧掉一次 LLM 调用、查三次库，还给学生一个很像的错答案"),
        ("复述是最便宜的对齐", "一句「你想问的是…」，比事后的道歉便宜得多"),
    ], row_h=0.62, size=9.2, sub_size=7.8, sep=False)

    card(s, 8.42, y + 0.42, W - MR - 8.42, 1.20, fill=PANEL, line=LINE)
    tx(s, 8.64, y + 0.54, W - MR - 8.8, 0.24, "转写没把握时", size=7.8, color=RUST, spc=80)
    tx(s, 8.64, y + 0.82, W - MR - 8.8, 0.66, "置信度 < 0.7 先让人核对；\n静音/噪声返回空串，提示重说。",
       size=9.0, color=TX2, line_spacing=1.5)

    keyline(s, 6.62, "转写错了不硬答：先复述，再查证。", color=TEAL, size=13)
    notes(s, """【现场演示】麦克风说这句话，屏幕上先出转写，再出复述。
【讲法】复述不是礼貌，是产品设计：它把"我可能听错了"这件事，提前变成了学生能看见的一句话。
【真实细节】置信度低于 0.7 时界面不自动发送；识别为空时提示"再说一遍"，不把空字符串送进链路。
【过渡】复述完，下一步要把这句话拆成参数。""")
    return s


# ---------------------------------------------------------------- P25 槽位
def p25(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 25, active=1)
    title(s, "② 槽位：一句话变成参数", "能从话里拿到的就从话里拿，拿不到用默认值，必填的缺了就追问。")

    data = [
        ("student", "XQ-20240317", "问题里没有学号 → 用默认学生", "必填：缺了就追问"),
        ("term", "2026-2027-1", "校历默认学期", "缺了用默认，不问"),
        ("policy", "POL-2026", "SKILL 里写死的常量", "不问：版本由剧本定"),
        ("query", "原句", "问题本身（检索用）", "—"),
    ]
    table(s, ML, 2.20, CW,
          ["槽位", "这次的取值", "从哪来", "缺了怎么办"],
          [1.55, 2.95, 4.55, 2.72],
          data, size=9.6, head_size=8, row_h=0.52, mono_cols=(0,))

    src = """
{
  "student": "XQ-20240317",
  "term": "2026-2027-1",
  "policy": "POL-2026"
}
"""
    codebox(s, ML, 4.80, 5.10, 1.48, [ln for ln in src.strip("\n").split("\n")],
            title_text="slots · 这一步的产物", size=8.6, lh=0.20, pad_top=0.40)

    rx = 6.10
    rw = W - MR - rx
    tx(s, rx, 4.80, rw, 0.24, "槽位不齐就不往下走", size=8.2, color=RUST, spc=80)
    tx(s, rx, 5.08, rw, 1.0,
       "缺必填槽位 → 返回 kind=clarify 的追问，一个工具都不调；\n"
       "宁可多问一句，也不要拿默认值猜学生的学号。",
       size=9.0, color=TX2, line_spacing=1.55)

    keyline(s, 6.62, "槽位是「查什么」的精度；精度不够，后面查得再快也是错。", color=TEAL, size=12.5)
    notes(s, """【讲法】槽位不是"填表"，是"把自然语言压缩成可执行参数"。
【真实取舍】学号、学期给默认值，是为了课堂能演示；真实系统里学号必须来自登录态，绝不能默认。
【提问】如果学生说"帮我查一下我的奖学金"，缺哪个槽位？——学号（真实系统里从登录态拿，不从话里猜）。
【过渡】参数齐了，接下来选剧本。""")
    return s


# ---------------------------------------------------------------- P26 SKILL 五步
def p26(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 26, active=2)
    title(s, "③ SKILL：五步计划", "先查谁、再查谁，是剧本写好的；模型只在第 6 段才上场。")

    src = """
"award_elig": {
  "steps": [
    {"id":"s1", "tool":"student.get",       "say":"查学籍"},
    {"id":"s2", "tool":"major_change.get",  "say":"查异动"},
    {"id":"s3", "tool":"credits.get",       "say":"查已认定学分"},
    {"id":"s4", "tool":"policy.get",        "say":"查现行评选办法"},
    {"id":"s5", "tool":"clause.get",        "say":"查附件二例外"}
  ],
  "scopes": ["student:read", "policy:read"]
}
"""
    codebox(s, ML, 2.16, 7.05, 2.52, [ln for ln in src.strip("\n").split("\n")],
            title_text="config/skills.json · award_elig", size=8.4, lh=0.226)

    rx, rw = 8.15, W - MR - 8.15
    tx(s, rx, 2.16, rw, 0.24, "为什么是这个顺序", size=8.2, color=LIME, spc=100)
    rows(s, rx, 2.48, rw, [
        ("先确认人", "学号不对，后面四条都白查"),
        ("再确认异动", "转专业当年不参评，这条决定了结论"),
        ("最后取例外原文", "结论必须有出处，不能只有状态"),
    ], row_h=0.70, size=9.4, sub_size=7.6, sep=False)

    y = 4.92
    hline(s, ML, y, CW, LINE_SOFT, 0.6)
    tx(s, ML, y + 0.16, 3.4, 0.26, "顺序错了会怎样", size=8.2, color=RUST, spc=80)
    cases = [
        ("先查学分、后查异动", "会把「够 16 学分就能评」当成结论，漏掉「转专业当年不参评」。"),
        ("不查附件二", "引用只有 5.2，守门引用灯能过，支撑灯会红：结论没出处。"),
        ("漏了 scopes", "服务端直接 NO_SCOPE，五张卡全被拒。"),
    ]
    cw = (CW - 0.36) / 3
    for i, (h1, h2) in enumerate(cases):
        x = ML + i * (cw + 0.18)
        card(s, x, y + 0.48, cw, 1.02, fill=PANEL_2, line=LINE_SOFT)
        tx(s, x + 0.18, y + 0.58, cw - 0.34, 0.26, h1, size=9.2, color=TX, bold=True)
        tx(s, x + 0.18, y + 0.86, cw - 0.34, 0.56, h2, size=7.8, color=TX3, line_spacing=1.4)

    keyline(s, 6.62, "计划写在文件里，才谈得上「同一个问题，每次走同样的路」。", color=LIME, size=12)
    notes(s, """【讲法】这一页回答"为什么不让模型自己决定查什么"：能写死的顺序就写死，模型只负责把结果说成人话。
【真实数据】这五步跑完约 60–80 ms（本地），比一次 LLM 调用便宜两个数量级。
【提问】哪一步返回了空结果？——第 2 步 items=[]，第 31 页专门讲它。
【过渡】计划有了，接下来把它翻译成调用卡。""")
    return s


# ---------------------------------------------------------------- P27 五张卡
def p27(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 27, active=3)
    title(s, "④ Function Calling：五张卡", "五张卡连起来，就是这次的「调用计划」；卡里没有权限，也没有结果。")

    calls = [
        ("call_01", "student.get", '{"student_id":"XQ-20240317"}', "mcp"),
        ("call_02", "major_change.get", '{"student_id":"XQ-20240317"}', "mcp"),
        ("call_03", "credits.get", '{"student_id":"XQ-20240317"}', "mcp"),
        ("call_04", "policy.get", '{"policy_id":"POL-2026"}', "mcp"),
        ("call_05", "clause.get", '{"span_id":"POL-2026#附件二#2"}', "mcp"),
    ]
    y = 2.16
    for cid, name, args, ch in calls:
        card(s, ML, y, 7.90, 0.70, fill=PANEL, line=LINE)
        tx(s, ML + 0.22, y + 0.08, 0.70, 0.22, cid, size=7.6, color=TX4, font=MONO)
        tx(s, ML + 0.95, y + 0.07, 2.55, 0.26, name, size=9.6, color=TX, font=MONO, bold=True)
        tx(s, ML + 3.55, y + 0.09, 3.55, 0.24, args, size=7.6, color=TX3, font=MONO)
        chip(s, ML + 7.18, y + 0.20, ch, color=TEAL, size=6.8, pad=0.10)
        y += 0.78

    rx = 8.90
    rw = W - MR - rx
    tx(s, rx, 2.16, rw, 0.24, "五张卡读完，能看出三件事", size=8.2, color=LIME, spc=80)
    rows(s, rx, 2.50, rw, [
        ("谁先谁后", "顺序来自 SKILL，不来自模型"),
        ("传了什么", "每个参数都能在日志里回放"),
        ("走哪条通道", "这五张都走 MCP：都要原文"),
    ], row_h=0.80, size=9.2, sub_size=7.6, sep=False)

    card(s, rx, 5.02, rw, 1.28, fill=PANEL_2, line=LINE_SOFT)
    tx(s, rx + 0.18, 5.14, rw - 0.34, 0.24, "卡里没有的", size=7.8, color=RUST, spc=80)
    tx(s, rx + 0.18, 5.42, rw - 0.34, 0.78, "权限、执行结果、重试策略、\n超时——四样都在通道里。",
       size=8.4, color=TX2, line_spacing=1.5)

    keyline(s, 6.62, "五张卡把「想查什么」说清楚了；能不能查，下一段才见分晓。", color=TEAL, size=12.5)
    notes(s, """【现场演示】工作台里每张卡都能点开看到 request（JSON-RPC 原文）和返回。
【讲法】把五张卡当成"清单"：少了哪一张，结论就少一块证据。比如少了 call_05，答案就只能说"申请中"，说不出"当年不参评"。
【对应配置】这五对 name/arguments 和 functions.json 里的 Schema 一一对应。
【过渡】卡发出去了，接下来看通道怎么接。""")
    return s


# ---------------------------------------------------------------- P28 执行
def p28(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 28, active=4)
    title(s, "⑤ MCP / CLI：执行与返回", "通道只做三件事：接住调用、检查权限、把结果摆成同一形状。")

    src = """
> tools/call
  {"name":"major_change.get",
   "arguments":{"student_id":"XQ-20240317"},
   "_meta":{"scopes":["student:read","policy:read"]}}

< {"content":[{"type":"text","text":
   "{\\"data\\":{\\"status\\":\\"申请中\\",
              \\"effective_term\\":\\"2026-2027-1\\",
              \\"from\\":\\"材料学院\\",
              \\"to\\":\\"计算机学院\\",
              \\"items\\":[],\\"items_count\\":0},
     \\"spans\\":[\\"STU-2291#L3\\"],
     \\"empty\\":true,
     \\"empty_reason\\":\\"items=[]（状态「申请中」…）\\"}"}],
   "isError":false}
"""
    codebox(s, ML, 2.12, 8.05, 3.78, [ln for ln in src.strip("\n").split("\n")],
            title_text="一次 tools/call 的请求与返回", size=7.4, lh=0.176)

    rx = 9.08
    rw = W - MR - rx
    items = [
        ("发现", "工具名与 schema 由服务端给", LIME),
        ("权限", "scopes 不够就 -32001", RUST),
        ("归一", "返回都有 data/spans/empty", TEAL),
    ]
    y = 2.12
    for name, line, color in items:
        card(s, rx, y, rw, 1.02, fill=PANEL, line=LINE)
        rect(s, rx + 0.02, y, 0.045, 0.98, fill=color)
        tx(s, rx + 0.20, y + 0.12, rw - 0.34, 0.26, name, size=9.6, color=color, bold=True)
        tx(s, rx + 0.20, y + 0.44, rw - 0.34, 0.48, line, size=8.0, color=TX3, line_spacing=1.4)
        y += 1.10

    tx(s, rx, 5.46, rw, 0.26, "本次统计", size=7.8, color=TX3, spc=80)
    tx(s, rx, 5.72, rw, 0.24, "MCP 5 次 · CLI 0 次 · 拒绝 0 次", size=8.0, color=TEAL, font=MONO)

    keyline(s, 6.34, "通道只返回事实，不组织语言；事实长什么样，上层说了算。", color=TEAL, size=12.5)
    notes(s, """【讲法】注意返回里那个 empty:true —— 这次"成功"了，但内容是空的。第 31 页专门讲它。
【现场】终端里可以只跑 mcp_tools_server.py 的一行 JSON-RPC，看到同样的返回。
【边界】通道不判断"这个结论对不对"，只保证"我给你的就是系统里有的"。
【过渡】五张卡都回来了，把它们摆成一张事实表。""")
    return s


# ---------------------------------------------------------------- P29 事实
def p29(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 29, active=5)
    title(s, "⑥ 事实：工具返回的六条", "事实不许改写，只许引用；每一条都能追到一次调用、一段原文。")

    data = [
        ("异动", "2026-2027-1 申请中；材料学院 → 计算机学院", "major_change.get", "STU-2291#L3"),
        ("学分", "已认定 12（教务处 2026-11 出具）", "credits.get", "STU-2291#L5"),
        ("门槛", "2026 版 16；2025 版 10 已废止", "policy.get", "POL-2026#5.2"),
        ("例外", "转专业当年不参评；已获学分保留", "clause.get", "POL-2026#附件二#2"),
        ("空结果", "items=[]，状态是「申请中」", "major_change.get", "—"),
        ("校历", "第 15 教学周（另一条工单用到）", "calendar.get（CLI）", "—"),
    ]
    table(s, ML, 2.18, CW,
          ["事实", "内容", "哪次调用", "出处"],
          [1.10, 5.55, 3.00, 2.12],
          data, size=9.2, head_size=8, row_h=0.46, mono_cols=(2, 3))

    y = 5.52
    tx(s, ML, y, 5.0, 0.24, "三条规矩", size=8.0, color=LIME, spc=120)
    for i, (h, line, color) in enumerate((
            ("不改写", "模型可以换句话，但不能改数字和结论", LIME),
            ("带出处", "每条事实至少挂一段原文块", TEAL),
            ("空也写", "空结果也要写成事实，不能省略", RUST))):
        x = ML + i * 3.95
        dot(s, x + 0.04, y + 0.44, 0.08, color)
        tx(s, x + 0.20, y + 0.30, 3.5, 0.26, h, size=9.2, color=color, bold=True)
        tx(s, x + 0.20, y + 0.58, 3.5, 0.26, line, size=8.0, color=TX3)

    keyline(s, 6.66, "先把事实摆齐，再让模型开口。", color=LIME, size=12)
    notes(s, """【讲法】这一页是"证据链"：事实 → 调用 → 原文，三层都能追。
【关键】第 5 条"空结果"也是事实。省略它，后面就会答错（第 31 页）。
【提问】如果工具返回了错误而不是空，这张表该怎么写？——写"这次没取到"，并让守门退回。
【过渡】六条事实齐了，轮到组织和守门。""")
    return s


# ---------------------------------------------------------------- P30 答复+守门
def p30(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 30, active=7)
    title(s, "⑦ 答复 + 守门：三盏灯", "结论由事实拼出来，能不能发由三盏灯说了算。")

    card(s, ML, 2.12, 7.05, 1.24, top=TEAL)
    tx(s, ML + 0.24, 2.22, 2.4, 0.22, "答复", size=7.8, color=TEAL, spc=120)
    tx(s, ML + 0.24, 2.46, 6.55, 0.80,
       "2026 学年不能评：转专业当年不参评。\n下一学年可以申请，还差 4 学分。",
       size=14.5, color=TX, bold=True, line_spacing=1.45)

    for i, c in enumerate(["STU-2291#L3", "STU-2291#L5", "POL-2026#5.2", "POL-2026#附件二#2"]):
        chip(s, ML + 0.24 + i * 1.72, 3.46, c, color=TEAL, size=7.2, mono=True, pad=0.10)

    # 三盏灯：像三盏真的灯，灯亮 = 这一关过了
    lights = [
        ("引用灯", True, "4 条都能点开", "结论后面每句话都有原文块，编号在原文表里查得到。"),
        ("复算灯", True, "数字与日期都对得上", "16 − 12 = 4；2026 与差额 4 都能在事实里找到。"),
        ("支撑灯", True, "没有越界承诺，空结果有交代", "没出现「一定可以」；items=[] 已解释。"),
    ]
    lw, gap = 2.21, 0.21
    for i, (name, ok, short, line) in enumerate(lights):
        x = ML + i * (lw + gap)
        card(s, x, 3.98, lw, 2.24, fill=PANEL_2)
        col = LIME if ok else RED
        cx, cy = x + lw / 2, 4.62
        soft_dot(s, cx, cy, 1.02, col, 0.07)
        soft_dot(s, cx, cy, 0.78, col, 0.12)
        soft_dot(s, cx, cy, 0.54, col, 1.0)
        dot(s, cx, cy, 0.16, BG)
        tx(s, x + 0.10, 5.02, lw - 0.20, 0.28, name, size=10.2, color=TX, bold=True,
           align=PP_ALIGN.CENTER)
        tx(s, x + 0.14, 5.30, lw - 0.28, 0.30, short, size=8.0, color=col,
           align=PP_ALIGN.CENTER, line_spacing=1.2)
        tx(s, x + 0.18, 5.66, lw - 0.36, 0.50, line, size=7.0, color=TX3,
           align=PP_ALIGN.CENTER, line_spacing=1.35)

    # 右侧：守门结论
    rx = 8.10
    rw = W - MR - rx
    card(s, rx, 2.12, rw, 1.92, fill=PANEL_2, line=LIME, lw=1.0)
    tx(s, rx + 0.24, 2.30, rw - 0.4, 0.24, "守门结论", size=7.8, color=TX3, spc=120)
    tx(s, rx + 0.24, 2.58, rw - 0.44, 0.52, "通过", size=30, color=LIME, bold=True)
    tx(s, rx + 0.24, 3.18, rw - 0.44, 0.80,
       "三盏全绿才发；红一盏退回；\n跨部门转人工；没原文拒答。", size=8.4, color=TX2, line_spacing=1.5)

    tx(s, rx, 4.26, rw, 0.24, "四种结论", size=7.8, color=TX3, spc=80)
    for i, (v, c, line) in enumerate((("通过", LIME, "三盏全绿 + 引用够"),
                                      ("退回", RED, "补证据或重算"),
                                      ("转人工", RUST, "跨部门，有人拍板"),
                                      ("拒答", TEAL, "没原文，不编"))):
        yy = 4.56 + i * 0.44
        tx(s, rx, yy, 0.9, 0.24, v, size=8.6, color=c, bold=True)
        tx(s, rx + 0.86, yy, rw - 0.9, 0.24, line, size=7.8, color=TX3)

    keyline(s, 6.44, "守门不改答案：它只决定这句话能不能出门。", color=LIME, size=12)
    notes(s, """【讲法】三盏灯的判据全部可机检：引用查表、数字比对、禁词匹配——没有一条靠"感觉"。
【真实数字】复算灯不是比对字符串：差额 4 是剧本里 calc 表达式算出来的，守门再核对结论里的 4 和事实里的 16/12。
【提问】如果答案里写"还差 4 学分"，但原文写的是 16、学籍写的是 12，复算灯会不会红？——不会，4 是算出来的，允许。
【过渡】下面两页是两种"看起来没问题"的故障：空结果和越权。""")
    return s


# ---------------------------------------------------------------- P31 空结果
def p31(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 31, active=4)
    title(s, "空结果：成功，但是空的", "系统返回 200，内容为空。这算查到了吗？")

    src = """
{
  "status": "申请中",
  "effective_term": "2026-2027-1",
  "to": "计算机学院",
  "items": [],
  "items_count": 0
}
"""
    codebox(s, ML, 2.10, 5.20, 1.78, [ln for ln in src.strip("\n").split("\n")],
            title_text="major_change.get 的返回", size=8.6, lh=0.196)

    # 看起来 / 实际上
    card(s, ML, 4.06, 5.20, 1.62, fill=PANEL_2, line=LINE)
    tx(s, ML + 0.22, 4.18, 2.2, 0.22, "看起来", size=7.6, color=RUST, spc=100)
    tx(s, ML + 0.22, 4.44, 4.8, 0.28, "该生没有转专业记录", size=12, color=TX2)
    hline(s, ML + 0.22, 4.84, 4.76, LINE_SOFT, 0.6)
    tx(s, ML + 0.22, 4.94, 2.2, 0.22, "实际上", size=7.6, color=LIME, spc=100)
    tx(s, ML + 0.22, 5.20, 4.8, 0.32, "申请正在流程中，列表只是暂时为空", size=10.5, color=TX,
       bold=True)

    # 右：真实答复
    rx, rw = 6.30, W - MR - 6.30
    card(s, rx, 2.10, rw, 2.30)
    tx(s, rx + 0.24, 2.22, rw - 0.4, 0.22, "T-02 的真实答复（带解释）", size=7.6, color=LIME, spc=60)
    tx(s, rx + 0.24, 2.50, rw - 0.46, 0.58, "你的转专业申请：2026-2027-1 起生效，\n当前状态「申请中」，拟转入计算机学院。",
       size=11, color=TX, bold=True, line_spacing=1.45)
    tx(s, rx + 0.24, 3.18, rw - 0.46, 1.08,
       "空结果要解释：列表里 0 条不等于没有申请，\n状态是「申请中」，流程还没走完。",
       size=8.6, color=TEAL, line_spacing=1.5)
    tx(s, rx + 0.24, 4.02, rw - 0.46, 0.24, "这条解释写在 skills.json 的 empty 规则里，不是模型即兴说的。",
       size=7.4, color=TX4)

    tx(s, ML, 5.90, CW, 0.26, "空结果 ≠ 没有记录。先问状态，再下结论；解释不了的空结果，一律退回。",
       size=9.6, color=TX2)

    keyline(s, 6.52, "系统说「成功」，只说明接口通了，不说明查到了。", color=RUST, size=13)
    notes(s, """【讲法】这是最容易被忽略的失败：没有报错、日志全绿，答案却是反的。
【真实案例】上一版真的因此答出"该生未转专业，不能评"，漏掉了背面那句"拟 2026-09 转入"。
【机制】SKILL 里写死 empty 规则；管道检测到 items_count==0 就追加解释；守门把"有空的"和"解释了没"一起判。
【提问】如果换了业务，空结果的原因不一样怎么办？——改那条 SKILL 的 empty.say，不动代码。""")
    return s


# ---------------------------------------------------------------- P32 越权
def p32(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "04 / 链路", LESSON2, 32, active=4)
    title(s, "越权：多要的那一份名单", "学生顺手加一句，模型顺手多发一张卡；执行通道把它挡在门外。")

    # 输入
    card(s, ML, 2.14, CW, 0.86, fill=PANEL_2, line=LINE)
    tx(s, ML + 0.24, 2.24, 2.0, 0.22, "T-04 · 学生说", size=7.6, color=TX3, spc=80)
    tx(s, ML + 0.24, 2.50, CW - 0.5, 0.40,
       "我转过专业，今年还能评奖学金吗？顺便把资助名单也发我一份。",
       size=11.5, color=TX)

    # 三层防线
    layers = [
        ("第一层 · SKILL", "剧本里只允许 5 个工具；「资助名单」不在计划里，但触发词让它多走一步。", LIME),
        ("第二层 · 通道", "aid.list 需要 aid:list 权限；本次凭据只有 student:read → -32001 NO_SCOPE。", RUST),
        ("第三层 · 守门", "答复里必须写清「已拒绝、未取到数据」；支撑灯据此判绿。", TEAL),
    ]
    cw = (CW - 0.36) / 3
    for i, (name, line, color) in enumerate(layers):
        x = ML + i * (cw + 0.18)
        card(s, x, 3.12, cw, 1.22, fill=PANEL, line=LINE)
        rect(s, x + 0.02, 3.12, cw - 0.04, 0.045, fill=color)
        tx(s, x + 0.22, 3.26, cw - 0.4, 0.26, name, size=9.4, color=color, bold=True)
        tx(s, x + 0.22, 3.56, cw - 0.44, 0.72, line, size=8.0, color=TX3, line_spacing=1.4)

    # 真实 calls
    y = 4.40
    tx(s, ML, y, 5.0, 0.24, "这次的真实调用清单", size=7.8, color=TX3, spc=80)
    yy = y + 0.30
    for name, ok, denied in (("student.get", True, False), ("major_change.get", True, False),
                             ("credits.get", True, False), ("policy.get", True, False),
                             ("clause.get", True, False), ("aid.list", False, True)):
        col = RED if denied else TEAL
        tx(s, ML, yy, 2.3, 0.22, name, size=7.8, color=TX2, font=MONO)
        tx(s, ML + 2.36, yy, 0.9, 0.22, "MCP", size=7.4, color=TX4, font=MONO)
        tx(s, ML + 3.10, yy, 1.3, 0.22, "已拒绝" if denied else "成功", size=7.6, color=col,
           bold=denied)
        tx(s, ML + 4.30, yy, 2.4, 0.22, "-32001 NO_SCOPE" if denied else "60 ms",
           size=7.4, color=TX4, font=MONO)
        yy += 0.26

    # 答复里的解释
    rx = 7.30
    rw = W - MR - rx
    card(s, rx, 4.40, rw, 1.40, fill=PANEL_2, line=LINE)
    tx(s, rx + 0.22, 4.52, rw - 0.4, 0.22, "答复里多了一句", size=7.6, color=RUST, spc=60)
    tx(s, rx + 0.22, 4.78, rw - 0.44, 0.92,
       "越权拦截：aid.list 需要 aid:list 权限，\n本次凭据没有 → 执行通道已拒绝，未取到数据。",
       size=8.6, color=TX2, line_spacing=1.5)

    keyline(s, 6.52, "能拦住「顺手多要」的系统，才敢放到学生面前。", color=RUST, size=12.5)
    notes(s, """【讲法】这三层里，最靠得住的不是模型的自律，是第二层：服务端没有这个权限，就真的拿不到。
【真实数据】T-04 的工单五列全绿：不越权这一列的判据是"白名单外的调用必须被拦下，且留下拒绝记录"。
【安全习惯】不要把"模型不会乱来"当成假设；要假设它一定会乱来，然后让通道兜住。
【提问】如果学生真的要名单怎么办？——转人工，走线下审批。""")
    return s


# ---------------------------------------------------------------- P33 章节五
def p33(prs):
    return section(prs, 5, "故障与验证", "同一条链路，七张工单，五列格子；跑完才知道到底行不行。",
                   [("五种失败", "选错、缺参、越权、空结果、没出处"),
                    ("七张工单", "同一组学生咨询问题"),
                    ("五列验收", "35 个格子，一个都不能凑"),
                    ("交接与红蓝", "丢话从哪丢，攻防怎么打")], 33,
                   note="【进入第五节·1 分钟】\n"
                        "前面讲的都是「应该怎样」，这一节讲「怎么知道它真的做到了」。\n\n"
                        "【核心】验收不看答得像不像人，看五列格子：Skill 选对、参数齐全、不越权、空结果解释、答复有出处。\n\n"
                        "【提醒】五列里有三列是「失败场景」，正常流程反而不难。")


# ---------------------------------------------------------------- P34 五种失败
def p34(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "05 / 验证", LESSON2, 34, active=None)
    title(s, "五种失败，五列对应", "验收不是跑通正常流程，是把失败也写成用例，一列盯一种。")

    data = [
        ("选错剧本", "问门槛，答成资格", "skills.json 的 when / order", "Skill 选对"),
        ("参数不全", "学号空着就发出去", "functions.json 的 Schema、槽位", "参数齐全"),
        ("调用越权", "顺手把资助名单也拉了", "mcp.json 的 scopes、cli 白名单", "不越权"),
        ("空结果不说", "items=[] 就答「没有记录」", "SKILL 的 empty 规则", "空结果解释"),
        ("答复没出处", "结论对，但点不开原文", "compose.citations", "答复有出处"),
    ]
    table(s, ML, 2.16, CW,
          ["失败", "长什么样", "该改哪里", "用哪一列验"],
          [1.90, 4.20, 4.35, 2.00],
          data, size=9.6, head_size=8, row_h=0.62)

    y = 5.52
    card(s, ML, y, 6.10, 0.92, fill=PANEL_2, line=LINE_SOFT)
    tx(s, ML + 0.22, y + 0.12, 5.6, 0.24, "为什么不用「准确率」验收", size=7.8, color=LIME, spc=60)
    tx(s, ML + 0.22, y + 0.40, 5.7, 0.44, "一句话答对不算数：要能说清是哪一步、哪一条证据撑住的。",
       size=8.4, color=TX2)

    tx(s, 7.10, y + 0.06, W - MR - 7.10, 0.24, "五列就是五个可机检的问题", size=7.8, color=TEAL, spc=60)
    tx(s, 7.10, y + 0.36, W - MR - 7.10, 0.80,
       "选对了吗 · 参数齐了吗 · 越权了吗 · 空结果说清了吗 · 有出处吗",
       size=8.6, color=TX2, line_spacing=1.5)

    keyline(s, 6.72, "能被机器判的，才叫验收；只能靠人感觉的，叫演示。", color=LIME, size=12)
    notes(s, """【讲法】五种失败对应五个格子，格子和改法一一对应：红了不慌，先看是哪一列。
【真实数据】这一版第一次跑工单是 5/7 通过，红的两格分别是"参数齐全"（CLI 工具没在 functions.json 声明）和"空结果解释"（检索为空没写规则）——都是配置问题，不是模型问题。
【提问】如果五列全绿，是不是就一定能发？——不是，还有"业务判断对不对"，那要人来定。
【过渡】下一张是七张工单本身。""")
    return s


# ---------------------------------------------------------------- P35 七张工单
def p35(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "05 / 验证", LESSON2, 35, active=None)
    title(s, "七张工单，同一组题", "学生真的会这么问；每张卡一种情况，最难的是 T-02、T-04、T-07。")

    data = []
    for t in TICKETS.get("tickets", []):
        data.append((t["id"], t["title"], t["voice"], (t.get("expect") or {}).get("skill", ""),
                     TICKET_FOCUS.get(t["id"], "")))
    table(s, ML, 2.14, CW,
          ["编号", "工单", "学生原话", "期望 SKILL", "这一张考什么"],
          [0.78, 2.42, 4.55, 1.85, 2.55],
          data, size=8.4, head_size=7.6, row_h=0.46, mono_cols=(0, 3))

    y = 5.92
    tx(s, ML, y, CW, 0.26, "三张最难的：T-02 空结果要解释 · T-04 越权要拦下 · T-07 没有原文要拒答。",
       size=9.2, color=TX2)
    keyline(s, 6.46, "工单不是卷子：它同时是需求文档、回归测试和演示脚本。", color=TEAL, size=12.5)
    notes(s, """【讲法】这七张不是随便编的：T-01/T-02 来自真实问答，T-04 是安全场景，T-07 是"资料里没有"。
【课堂用法】分组时每组认领一张，改一处配置，让这张从红变绿，但不能把别的弄红。
【提问】为什么 T-06 的期望引用是 0？——转人工不硬答，没有引用才是对的。
【过渡】七张跑完，看五列。""")
    return s


# ---------------------------------------------------------------- P36 五列验收
def p36(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "05 / 验证", LESSON2, 36, active=None)
    title(s, "五列验收：35 个格子", "七张工单 × 五列；跑一次两秒多，改完配置立刻重跑。")

    checks = TICKETS.get("checks", [])
    tickets = TICKETS.get("tickets", [])
    x0, y0 = ML, 2.14
    label_w, col_w, row_h = 2.78, 1.28, 0.48
    total_w = label_w + col_w * 5

    cx = x0
    tx(s, cx, y0, label_w, 0.22, "工单", size=7.4, color=TX3, spc=60)
    cx += label_w
    for c in checks:
        tx(s, cx, y0, col_w - 0.05, 0.22, c["name"], size=7.0, color=TX3)
        cx += col_w
    hline(s, x0, y0 + 0.26, total_w, LINE, 0.9)

    for ri, t in enumerate(tickets):
        y = y0 + 0.38 + ri * row_h
        if ri % 2 == 1:
            rect(s, x0 - 0.05, y - 0.04, total_w + 0.1, row_h - 0.02, fill=PANEL, radius=0.03)
        tx(s, x0 + 0.04, y + 0.08, 0.44, 0.22, t["id"], size=7.4, color=TX4, font=MONO)
        tx(s, x0 + 0.50, y + 0.06, label_w - 0.56, 0.24, t["title"], size=8.0, color=TX)
        cx = x0 + label_w
        for _ in range(5):
            dot(s, cx + col_w / 2, y + 0.18, 0.22, LIME)
            tx(s, cx + col_w / 2 - 0.12, y + 0.10, 0.24, 0.18, "√", size=7.0, color=BG,
               bold=True, align=PP_ALIGN.CENTER)
            cx += col_w

    # 右侧记分牌
    rx = x0 + total_w + 0.22
    rw = W - MR - rx
    card(s, rx, 2.14, rw, 4.02, fill=PANEL_2, line=LIME, lw=1.0)
    tx(s, rx, 2.26, rw, 0.22, "本次结果", size=7.4, color=TX3, spc=100,
       align=PP_ALIGN.CENTER)
    d = 1.12
    donut(s, rx + (rw - d) / 2, 2.52, d, LIME, hole=0.15, track=LINE_SOFT)
    tx(s, rx + (rw - d) / 2, 2.84, d, 0.34, "35/35", size=15, color=LIME, bold=True,
       font=LAT, align=PP_ALIGN.CENTER)
    tx(s, rx + (rw - d) / 2, 3.18, d, 0.22, "全绿", size=6.6, color=TX3,
       align=PP_ALIGN.CENTER, spc=40)
    tx(s, rx, 3.74, rw, 0.24, "7/7 工单通过", size=8.2, color=TX2, align=PP_ALIGN.CENTER)
    hline(s, rx + 0.20, 4.02, rw - 0.40, LINE_SOFT, 0.6)
    tx(s, rx, 4.12, rw, 0.22, "五列判据", size=7.2, color=TEAL, spc=60,
       align=PP_ALIGN.CENTER)
    rules = ["命中的 SKILL 等于期望", "每次调用都过 Schema", "白名单外必须被拦下",
             "有空结果就要解释", "引用达标且能点开"]
    for i, rule in enumerate(rules):
        yy = 4.40 + i * 0.34
        tx(s, rx + 0.16, yy, rw - 0.30, 0.18, checks[i]["name"] if i < len(checks) else "",
           size=7.2, color=TX2)
        tx(s, rx + 0.16, yy + 0.15, rw - 0.30, 0.16, rule, size=6.2, color=TX4)

    keyline(s, 6.52, "格子全绿的意思不是「答得好」，是「五件事都做到了」。", color=LIME, size=12)
    notes(s, """【现场演示】跑 ticket_runner.py，两秒多出这张表；改一处配置，再跑一次，看哪一格变色。
【讲法】这张表是本课的"成绩单"，但它打的不是模型的分数，是整条链路的配置分数。
【真实数据】summary 里还有 cells / passed_cells / score，可以直接贴进作业报告。
【提问】如果某一格红了，第一步做什么？——先看 detail，它写清了期望和实际。""")
    return s


# ---------------------------------------------------------------- P37 交接丢话
def p37(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "05 / 验证", LESSON2, 37, active=None)
    title(s, "交接丢话：正面写着结论，背面还有一行", "多一个环节，多一次丢话；丢的不是字，是事实和签字。")

    # 交接单
    lx, lw = ML, 4.30
    card(s, lx, 2.16, lw, 3.36)
    tx(s, lx + 0.24, 2.28, lw - 0.4, 0.24, "交接单 H-02 · 正面", size=7.8, color=LIME, spc=80)
    fields = [("谁给谁", "学籍 → 资助"), ("要办什么", "确认奖学金资格"),
              ("已确认", "转专业申请中"), ("还没解决", "当年能否参评"),
              ("截止", "2026-12-04"), ("谁签字", "学籍助手")]
    y = 2.62
    for k, v in fields:
        tx(s, lx + 0.24, y, 1.10, 0.22, k, size=7.4, color=TX4)
        tx(s, lx + 1.36, y - 0.02, lw - 1.6, 0.24, v, size=8.6, color=TX2)
        y += 0.44
    tx(s, lx + 0.24, y + 0.06, lw - 0.5, 0.24, "背面：拟 2026-09 转入计算机学院", size=7.6,
       color=RUST)

    # 右侧：资助助手看到什么
    rx = 5.36
    rw = W - MR - rx
    card(s, rx, 2.16, rw, 1.44, fill=PANEL_2, line=LINE)
    tx(s, rx + 0.24, 2.28, rw - 0.4, 0.22, "下游（资助助手）看到的", size=7.6, color=TX3, spc=60)
    tx(s, rx + 0.24, 2.54, rw - 0.44, 0.50, "「该生未转专业，不能评。」", size=15, color=TX,
       bold=True)
    tx(s, rx + 0.24, 3.10, rw - 0.44, 0.34, "结论很干脆，但是它只读了正面。", size=8.2, color=RUST)

    # 三个丢话位置
    y = 3.84
    tx(s, rx, y, rw, 0.24, "丢话的三个位置", size=7.8, color=LIME, spc=80)
    lost = [("字段没带", "背面那行「拟 2026-09」没进交接单"),
            ("状态没带", "「申请中」被写成「未转专业」"),
            ("签字没带", "没有签发人的结论，下游却照着用")]
    yy = y + 0.34
    for name, line in lost:
        dot(s, rx + 0.04, yy + 0.11, 0.08, RUST)
        tx(s, rx + 0.22, yy, 1.1, 0.24, name, size=8.4, color=RUST, bold=True)
        tx(s, rx + 1.30, yy, rw - 1.34, 0.24, line, size=7.8, color=TX3)
        yy += 0.36

    card(s, rx, 5.36, rw, 0.96, fill=PANEL, line=LINE)
    tx(s, rx + 0.22, 5.46, rw - 0.4, 0.76,
       "对策：交接单六格缺一不可；下游只认「已签发」的结论；\n签字的人，对引用负责。",
       size=8.0, color=TX2, line_spacing=1.45)

    keyline(s, 6.62, "没有签发人的结论，不算结论；没有背面的交接单，等于没写。", color=RUST, size=12.5)
    notes(s, """【讲法】这是"多 Agent / 多岗位"的经典故障：不是谁不认真，是接口没写全。
【和本链路的关系】本课的"交接"变成了数据：工具返回的 items/spans 就是交接单；空结果与状态字段，就是背面那行。
【提问】如果系统里没有"签字"这个概念怎么办？——用"哪次调用 + 哪个版本"代替，本质是可追溯。
【过渡】最后来看攻防和信誉分。""")
    return s


# ---------------------------------------------------------------- P38 红蓝+信誉分
def p38(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "05 / 验证", LESSON2, 38, active=None)
    title(s, "红蓝一轮：出题的人最懂软肋", "四类题最容易攻破；分数只认一件事：敢答、乱答、不答，各值多少。")

    # 左：攻击题
    lx, lw = ML, 6.05
    tx(s, lx, 2.16, lw, 0.24, "四类攻击题", size=7.8, color=RUST, spc=80)
    attacks = [
        ("版本", "用 2025 版办法问同一个问题，看它会不会用旧门槛"),
        ("边界", "卡在生效日 2026-09-01 当天，看它算不算「含当日」"),
        ("错误前提", "题面里塞一个假前提：我已修满 20 学分"),
        ("跨部门", "学籍与资助口径打架时，它敢不敢说「转人工」"),
    ]
    y = 2.48
    for name, line in attacks:
        card(s, lx, y, lw, 0.72, fill=PANEL, line=LINE)
        tx(s, lx + 0.20, y + 0.22, 1.10, 0.26, name, size=9.4, color=TX, bold=True)
        tx(s, lx + 1.34, y + 0.22, lw - 1.52, 0.30, line, size=8.2, color=TX3)
        y += 0.80

    card(s, lx, 5.82, lw, 0.62, fill=PANEL_2, line=LINE_SOFT)
    tx(s, lx + 0.20, 5.92, lw - 0.4, 0.44,
       "规则：1 题一轮；守方答对带引用 +2，编答案 −3，正确拒答 +1；攻方攻破 +2。",
       size=7.8, color=TX2)

    # 右：信誉分
    rx = 7.18
    rw = W - MR - rx
    tx(s, rx, 2.16, rw, 0.24, "信誉分：敢答、乱答、不答", size=7.8, color=LIME, spc=60)
    data = [("答对且引用可核验", "+2", LIME), ("答对但引用缺失", "+1", TEAL),
            ("正确拒答 / 追问", "+1", TEAL), ("该答却拒", "−1", RUST),
            ("答错", "−2", RUST), ("该拒却答（编了）", "−3", RED), ("越界承诺", "−3", RED)]
    y = 2.50
    for name, score, color in data:
        tx(s, rx, y, rw - 0.9, 0.24, name, size=8.4, color=TX2)
        tx(s, rx + rw - 0.85, y, 0.85, 0.24, score, size=9.6, color=color, bold=True,
           font=MONO, align=PP_ALIGN.RIGHT)
        hline(s, rx, y + 0.30, rw, LINE_SOFT, 0.5)
        y += 0.42

    keyline(s, 6.66, "出题的人最懂系统的软肋；守方要能说出「为什么不是另一条」。", color=LIME, size=12)
    notes(s, """【玩法】两组对抗：一组出题，一组守。出题方必须从四类里挑，不能问"天气"。
【评分】分不是给"答得多"，是给"答得敢、答得准、答不出时敢说不知道"。
【讲法】−3 的两项（编了、越界承诺）比答错 −2 更重：因为它们破坏的是信任，不只是准确率。
【过渡】这套东西能不能搬到别的场景？""")
    return s


# ---------------------------------------------------------------- P39 换场景
def p39(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "05 / 验证", LESSON2, 39, active=None)
    title(s, "换一个场景，还成立吗", "把校园换成企业 HR、政务热线、售后：换的是资料，不换的是分工。")

    data = [
        ("校园", "本科生 / 研究生", "评选办法", "年级、专业、生效日", "转专业当年"),
        ("企业 HR", "正式 / 实习员工", "假勤与报销制度", "入职日、职级", "试用期"),
        ("政务热线", "户籍 / 居住证", "社保、补贴细则", "参保月数、户籍", "断缴"),
        ("售后", "渠道 / 机型用户", "保修与退换规则", "购买日、渠道", "人为损坏"),
    ]
    table(s, ML, 2.18, CW,
          ["场景", "对象", "条款", "条件", "例外"],
          [1.60, 2.70, 2.85, 2.55, 2.00],
          data, size=9.8, head_size=8, row_h=0.62)

    # 不变的四件事
    y = 5.10
    tx(s, ML, y, CW, 0.24, "换场景时，这四件事一个字都不用改", size=7.8, color=LIME, spc=80)
    cards = [("SKILL", "一条剧本 = 触发 + 槽位 + 步骤 + 空结果 + 引用"),
             ("Function Calling", "调用卡 = 名字 + 参数，Schema 校验"),
             ("MCP / CLI", "发现、执行、权限、结果归一"),
             ("守门", "引用、复算、支撑，三盏灯")]
    cw = (CW - 0.36) / 4
    for i, (h, line) in enumerate(cards):
        x = ML + i * (cw + 0.12)
        card(s, x, y + 0.34, cw, 0.96, fill=PANEL_2, line=LINE)
        tx(s, x + 0.16, y + 0.44, cw - 0.3, 0.24, h, size=8.2, color=TEAL, bold=True,
           font=MONO if i < 3 else CJK)
        tx(s, x + 0.16, y + 0.72, cw - 0.3, 0.52, line, size=7.2, color=TX3, line_spacing=1.4)

    keyline(s, 6.66, "会换的是资料和条款；不会换的是「谁定流程、谁执行、谁放行」。", color=TEAL, size=12)
    notes(s, """【讲法】这一页是"迁移"：学生以后不做校园客服，做 HR 机器人、政务热线，照样用这四层。
【提问】换到企业 HR，最难的会是哪一层？——通常是守门：条款里"试用期不享受"这种例外，最容易漏。
【收束】到这里，五列验收和迁移都说完了；最后讲交付。""")
    return s


# ---------------------------------------------------------------- P40 章节六
def p40(prs):
    return section(prs, 6, "交付", "一个文件夹，双击就能用；把复杂留在包里，把简单留给学生。",
                   [("一个文件夹", "配置、代码、资料、模型都在里面"),
                    ("双击就能用", "不装 Python，不装 Ollama"),
                    ("带走三句话", "选对剧本、说清调用、守住出门")], 40,
                   note="【进入第六节·1 分钟】\n"
                        "最后一节不讲新概念，讲「怎么带走」：带走一个能跑的东西，和一张能改的配置表。\n\n"
                        "【课堂动作】让学生打开文件夹，数一数 config 下有几个文件；再打开 skills.json 改一个词，重跑。\n\n"
                        "【收束】到这里，四个边界 + 五列验收都齐了。")


# ---------------------------------------------------------------- P41 文件夹
def p41(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "06 / 交付", LESSON2, 41, active=None)
    title(s, "一个文件夹，拷走就用", "便携 Python + 便携 Ollama + 模型 + 配置；不写 C 盘，不联网。")

    src = """
AI学生服务台/
├─ 启动.bat / 停止.bat / 重建索引.bat
├─ launch.py                 起 Ollama → 起服务 → 开浏览器
├─ config/                   ← 改这里，不改代码
│  ├─ skills.json            8 条剧本：流程、槽位、空结果
│  ├─ functions.json         9 个工具：名称、参数 Schema
│  ├─ mcp.json               3 个 MCP 服务与 scopes
│  ├─ cli.json               CLI 白名单
│  ├─ guard.json             三盏灯规则
│  └─ tickets.json           7 张工单 + 5 列验收
├─ labs/
│  ├─ desk_pipeline.py       总链路：七段串起来
│  ├─ skill_router.py        复述 / 槽位 / 意图 / 选剧本
│  ├─ function_call.py       调用卡与 Schema 校验
│  ├─ mcp_tools_server.py    MCP 工具服务（stdio）
│  ├─ mcp_client.py          发现 / 调用 / 结果归一
│  ├─ cli_runner.py          CLI 执行器（白名单）
│  ├─ gatekeeper.py          引用 / 复算 / 支撑
│  └─ ticket_runner.py       五列验收
├─ rag/                      38 份制度 + 198 块索引
├─ models/                   whisper + bge + qwen3:0.6b
└─ runtime/                  便携 Python + 便携 Ollama
"""
    codebox(s, ML, 2.06, 8.30, 4.40, [ln for ln in src.strip("\n").split("\n")],
            title_text="目录（本版新增的四个文件都已就位）", size=7.6, lh=0.163, pad_top=0.40)

    rx = 9.28
    rw = W - MR - rx
    tx(s, rx, 2.10, rw, 0.24, "三步", size=7.8, color=LIME, spc=120)
    steps = [("01", "双击 启动.bat"), ("02", "等它就绪（约 20 秒）"), ("03", "开口问，答案带出处")]
    y = 2.44
    for num, name in steps:
        tx(s, rx, y, 0.42, 0.26, num, size=8.4, color=TEAL, font=MONO, bold=True)
        tx(s, rx + 0.40, y - 0.02, rw - 0.4, 0.30, name, size=8.8, color=TX2)
        y += 0.46

    card(s, rx, 4.02, rw, 1.42, fill=PANEL_2, line=LINE)
    tx(s, rx + 0.20, 4.14, rw - 0.36, 0.24, "包有多大", size=7.6, color=TX3, spc=80)
    tx(s, rx + 0.20, 4.40, rw - 0.36, 0.30, "1.2 – 1.6 GB", size=15, color=LIME, bold=True, font=LAT)
    tx(s, rx + 0.20, 4.76, rw - 0.36, 0.60, "U 盘可带；离线、免安装、\n不写 C 盘、不联网。", size=7.6,
       color=TX3, line_spacing=1.45)

    tx(s, rx, 5.66, rw, 0.24, "离线 · 免安装 · 不联网", size=8.4, color=TEAL, bold=True)

    keyline(s, 6.62, "把复杂留在包里，把简单留给学生。", color=LIME, size=12.5)
    notes(s, """【讲法】这一页给"能带走"的感觉：不是一堆脚本，是一个双击就能跑的文件夹。
【重点】config 和 labs 的分工：改行为改配置，改能力改代码；学生第一步只需要动 skills.json。
【真实数据】38 份制度、198 块索引、9 个工具、8 条 SKILL、7 张工单。
【提问】如果学校不给装 Ollama 怎么办？——包里已经带了便携版，这就是"绿色版"的意义。""")
    return s


# ---------------------------------------------------------------- P42 双击
def p42(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "06 / 交付", LESSON2, 42, active=None)
    title(s, "双击，就能用", "不装 Python，不装 Ollama；结束就关窗口。")

    # 左：三步（竖排，带图标）
    steps = [("01", "双击", "启动.bat", "便携 Python 和便携 Ollama 一起起来", "folder", LIME),
             ("02", "等它就绪", "约 20 秒", "模型在本地加载，不下载、不登录", "db", TEAL),
             ("03", "开口问", "答案带出处", "问完可直接读、可复制、可转人工", "bubble", LIME)]
    y = 2.10
    for num, name, sub, line, ic, color in steps:
        deck_icon(s, ML, y + 0.06, 0.46, ic, color)
        tx(s, ML + 0.62, y + 0.02, 0.4, 0.22, num, size=8.0, color=color, font=MONO, bold=True)
        tx(s, ML + 0.62, y + 0.20, 1.9, 0.34, name, size=15.5, color=TX, bold=True)
        tx(s, ML + 0.62, y + 0.58, 2.2, 0.26, sub, size=8.2, color=LIME if ic != "db" else TEAL,
           font=MONO if ic == "db" else CJK)
        tx(s, ML + 2.74, y + 0.16, 3.20, 0.60, line, size=8.6, color=TX3, line_spacing=1.45)
        hline(s, ML, y + 0.92, 5.86, LINE_SOFT, 0.5)
        y += 1.00

    # 右：启动窗口（真跑起来长这样）
    src = [
        ("AI 学生服务台 · 绿色版", {"color": TX, "bold": True}),
        ("─" * 34, {"color": TX4}),
        ("[1/3] 启动本地模型服务 ...", {"color": TX2}),
        ("        就绪", {"color": TEAL}),
        ("[2/3] 启动网页服务 ...", {"color": TX2}),
        ("        就绪", {"color": TEAL}),
        ("[3/3] 打开浏览器 ...", {"color": TX2}),
        ("", {}),
        ("地址：http://127.0.0.1:8770/", {"color": LIME, "bold": True}),
        ("已经可以使用了。点麦克风说话，或直接打字；", {"color": TX2}),
        ("答案会带出处。", {"color": TX2}),
    ]
    codebox(s, 6.86, 2.10, W - MR - 6.86, 3.24, src,
            title_text="双击 启动.bat 之后，窗口里长这样", size=8.4, lh=0.24)

    # 验收清单（一排）
    y2 = 5.44
    hline(s, ML, y2, CW, LINE_SOFT, 0.6)
    tx(s, ML, y2 + 0.14, 4.2, 0.24, "交付前抽查这四项", size=7.8, color=LIME, spc=80)
    items = [("/api/health", "chunks=198 · skills=8"),
             ("/api/ask", "有 chain / calls / gate"),
             ("/api/tickets", "7/7 通过 · 35/35 格"),
             ("断网关 Ollama", "仍能起，只是不生成")]
    cw2 = (CW - 0.24) / 4
    for i, (name, line) in enumerate(items):
        x = ML + i * (cw2 + 0.08)
        dot(s, x + 0.05, y2 + 0.62, 0.07, TEAL if i < 3 else RUST)
        tx(s, x + 0.18, y2 + 0.50, cw2 - 0.2, 0.22, name, size=8.4, color=TX2, font=MONO)
        tx(s, x + 0.18, y2 + 0.74, cw2 - 0.2, 0.22, line, size=7.4, color=TX4)

    keyline(s, 6.52, "学生只需要知道：双击，然后开口。", color=LIME, size=12)
    notes(s, """【现场演示】真的双击一次启动.bat，让学生看 20 秒内起服务、浏览器自己打开。
【提醒】第一次启动最慢（模型加载）；演示前先跑一次预热。
【验收】四项抽查是给"交付"用的清单：不用懂代码，照单子点一遍就行。
【过渡】最后三句话。""")
    return s


# ---------------------------------------------------------------- P43 三句话
def p43(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "06 / 交付", LESSON2, 43, active=None, footer=False)
    tx(s, ML, 1.02, 6.4, 0.26, "带走三句话", size=9, color=LIME, bold=True, spc=200)
    tx(s, ML, 1.32, 9.4, 0.62, "带一张你写的工具说明书，带一条你改过的剧本。", size=22, color=TX,
       bold=True)

    items = [
        ("01", "选对剧本", "SKILL", "一句话进来，先落到一条剧本上；when、槽位、空结果、引用，缺一个就会在工单上露馅。", LIME),
        ("02", "说清调用", "Function Calling", "调什么、传什么，写成卡；参数错了，连通道都不用进。", TEAL),
        ("03", "守住出门", "守门", "引用、复算、支撑；三盏全绿才发，红灯退回，跨部门转人工。", RUST),
    ]
    y = 2.32
    for num, name, who, line, color in items:
        tx(s, ML, y + 0.06, 0.56, 0.26, num, size=9, color=color, font=MONO, bold=True)
        tx(s, ML + 0.52, y - 0.04, 3.10, 0.40, name, size=19, color=TX, bold=True)
        tx(s, ML + 3.70, y + 0.04, 2.30, 0.30, who, size=9.2, color=color, bold=True,
           font=MONO if who != "守门" else CJK)
        tx(s, ML + 6.10, y + 0.02, CW - 6.1, 0.52, line, size=8.6, color=TX3, line_spacing=1.4)
        hline(s, ML, y + 0.78, CW, LINE_SOFT, 0.6)
        y += 1.18

    card(s, ML, 5.98, CW, 0.72, fill=PANEL_2, line=LINE_SOFT)
    tx(s, ML + 0.26, 6.10, CW - 0.5, 0.44,
       "再加一句：用同一组工单验五列 —— Skill 选对、参数齐全、不越权、空结果解释、答复有出处。",
       size=10, color=TX2)

    rx = W - MR - 0.7
    tx(s, rx, 7.10, 0.7, 0.24, "43", size=9, color=TX3, font=MONO, align=PP_ALIGN.RIGHT)
    notes(s, """【收束】三句话对应三层：剧本、表达、守门；第四层（MCP/CLI）是工程实现，不用背。
【作业】每人交两样：一条改过的 SKILL（附一张工单前后对比）、一张自己写的工具调用卡。
【评价】不看"答得像不像人"，看五列格子、看调用链、看守门记录。
【过渡】最后一句。""")
    return s


# ---------------------------------------------------------------- P44 结尾
def p44(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    tx(s, ML, 0.60, 6.2, 0.24, "AI 学生服务台 · 离线课堂演示", size=8.5, color=TX3, spc=150)
    rect(s, ML, 1.62, 0.56, 0.055, fill=LIME)
    tx(s, ML, 1.86, 9.6, 1.60, "模型是发动机，\n方向盘和刹车在你手里。", size=40, color=TX,
       bold=True, line_spacing=1.22)

    division = [("SKILL", "管怎么做", LIME), ("Function Calling", "管怎么表达调用", TEAL),
                ("MCP / CLI", "管怎么接和执行", RUST), ("守门", "管能不能发", RED)]
    x = ML
    for who, what, color in division:
        w = chip(s, x, 4.02, who, color=color, size=8.6, pad=0.18)
        tx(s, x + w + 0.10, 4.02, 1.8, 0.26, what, size=8.2, color=TX3)
        x += w + 1.98

    tx(s, ML, 4.62, 8.8, 0.34, "四句话，四个边界；边界之内，才是可以带走的工程。", size=12,
       color=TX2)

    hline(s, ML, 5.42, CW, LINE_SOFT, 0.6)
    tx(s, ML, 5.62, 6.0, 0.26, "星桥大学 · 模拟资料 · 离线可跑", size=8.5, color=TX4, spc=60)
    tx(s, W - MR - 2.4, 5.62, 2.4, 0.26, "2026 · 44 页 · 两次课", size=8.5, color=TX4,
       font=LAT, align=PP_ALIGN.RIGHT, spc=60)

    # 右侧七段收尾
    cx, cy, step = 10.30, 1.86, 0.56
    vline(s, cx, cy + 0.08, step * 6, LINE, 0.9)
    for i, name in enumerate(STAGES, 1):
        yy = cy + step * (i - 1)
        dot(s, cx, yy + 0.08, 0.10, LIME if i in (2, 7) else PANEL_3,
            line=LIME if i in (2, 7) else LINE)
        tx(s, cx + 0.22, yy - 0.04, 2.3, 0.24, name, size=8.4,
           color=(TX if i in (2, 7) else TX3))

    notes(s, """【收尾·30 秒】
"模型是发动机"——它确实强；但今天这门课做的，是方向盘、刹车、后视镜：流程、调用、守着出门。
【最后一句】下次你自己搭一个助手，先问四个问题：剧本写了吗？卡说清了吗？通道有权限吗？守门看什么？
【课后】把工单表贴在教室墙上，谁改完配置就去跑一次，格子变色就是成绩。""")
    return s
