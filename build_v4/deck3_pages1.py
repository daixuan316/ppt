# -*- coding: utf-8 -*-
"""P01–P22：入口、SKILL、Function Calling、MCP/CLI、边界"""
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
from deck3_icons import icon, stage_icon, chain_with_icons, STAGE_COLOR

LESSON1 = "第一课时 · 2 × 40 MIN"
LESSON2 = "第二课时 · 2 × 40 MIN"


# ---------------------------------------------------------------- 组件
def chain_nodes(s, y, h=1.62, active=None, detail=None, w_total=None, x0=None):
    n = 7
    gap = 0.28
    w = ((w_total or CW) - gap * (n - 1)) / n
    x = x0 if x0 is not None else ML
    detail = detail or {
        "语音": "文本 + 置信度",
        "SKILL": "计划：几步、调什么",
        "Function Calling": "调用卡：名字 + 参数",
        "MCP / CLI": "通道：stdio / argv",
        "事实": "数据 + 原文块",
        "答复": "一句话结论",
        "守门": "三盏灯 + 结论",
    }
    for i, name in enumerate(STAGES, 1):
        on = (active == i)
        card(s, x, y, w, h, fill=(PANEL_3 if on else PANEL),
             line=(LIME if on else LINE), lw=(1.0 if on else 0.75),
             top=(LIME if on else LINE))
        tx(s, x + 0.14, y + 0.12, 0.5, 0.22, f"0{i}", size=7.6,
           color=(LIME if on else TX4), font=MONO, bold=True)
        size = 12.5 if len(name) <= 6 else 10.2
        tx(s, x + 0.13, y + 0.36, w - 0.24, 0.56, name, size=size, color=TX, bold=True,
           line_spacing=1.12)
        tx(s, x + 0.13, y + 1.02, w - 0.22, 0.52, detail.get(name, ""), size=7.6,
           color=TX3, line_spacing=1.32)
        if i < n:
            tx(s, x + w - 0.02, y + h / 2 - 0.20, 0.30, 0.40, "›", size=17,
               color=TX4, align=PP_ALIGN.CENTER)
        x += w + gap


def mini_stat(s, x, y, value, label, color=LIME, size=21, w=2.2):
    tx(s, x, y, w, 0.42, value, size=size, color=color, bold=True, font=LAT)
    tx(s, x, y + 0.40, w, 0.26, label, size=8.2, color=TX3, line_spacing=1.25)


# ---------------------------------------------------------------- P01 封面
def p01(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    mark = rect(s, ML, 0.565, 0.125, 0.125, fill=LIME)
    mark.rotation = 45
    tx(s, ML + 0.30, 0.55, 6.2, 0.24, "AI 学生服务台 · 离线课堂演示", size=8.5, color=TX3, spc=150)

    rect(s, ML, 1.30, 0.56, 0.055, fill=LIME)
    tx(s, ML, 1.48, 7.0, 0.28, "课堂实操 · 两次课 · 44 页", size=10, color=LIME, bold=True, spc=160)
    tx(s, ML, 1.90, 7.8, 2.1, "一句话进来\n一条<o>能核验</o>的答复出去", size=47, color=TX, bold=True,
       line_spacing=1.14)
    tx(s, ML, 4.30, 6.9, 1.0,
       "语音只负责转写。SKILL 管怎么做，Function Calling 管怎么表达调用，\nMCP / CLI 管怎么接和执行，守门管能不能发。",
       size=13, color=TX2, line_spacing=1.62)

    bx = ML
    for v, k in (("7", "段链路"), ("8", "条 SKILL"), ("9", "个工具"), ("35", "格验收")):
        vw = text_w(v, 15) + 0.22
        kw = text_w(k, 9.2) + 0.20
        pw = vw + kw + 0.26
        rect(s, bx, 6.02, pw, 0.46, fill=PANEL_2, line=LINE, lw=0.75, radius=0.23)
        tx(s, bx + 0.16, 6.02, vw, 0.46, v, size=15, color=LIME, bold=True, font=LAT,
           anchor=MSO_ANCHOR.MIDDLE)
        tx(s, bx + 0.16 + vw, 6.02, kw, 0.46, k, size=9.2, color=TX3,
           anchor=MSO_ANCHOR.MIDDLE)
        bx += pw + 0.14

    tx(s, 6.55, 6.12, 2.7, 0.26, "离线可跑 · 无需 API Key", size=8, color=TX4, spc=50)

    # 右侧：竖排七段（带图标，像一条真正的流水线）
    roles = {"语音": "只转写", "SKILL": "选流程", "Function Calling": "说调用",
             "MCP / CLI": "去执行", "事实": "是什么", "答复": "怎么说", "守门": "能不能发"}
    cx, cy, step = 9.46, 1.48, 0.66
    vline(s, cx + 0.21, cy + 0.21, step * 6, LINE, 1.0)
    for i, name in enumerate(STAGES, 1):
        yy = cy + step * (i - 1)
        hot = i in (2, 7)
        stage_icon(s, cx, yy, 0.42, name)
        if hot:
            rect(s, cx, yy, 0.42, 0.42, fill=None, line=STAGE_COLOR.get(name, LIME), lw=1.2,
                 radius=0.10)
        tx(s, cx + 0.60, yy - 0.02, 2.0, 0.26, name, size=10.5,
           color=(TX if hot else TX2), bold=hot)
        tx(s, cx + 0.60, yy + 0.24, 2.0, 0.22, roles[name], size=7.6, color=TX4)

    tx(s, cx + 0.60, cy + step * 7 - 0.02, 2.6, 0.26, "七段都能点开看", size=8, color=TX3)

    tx(s, W - MR - 2.4, H - 0.52, 2.4, 0.24, "2026 · 44 页", size=8, color=TX4, font=LAT,
       align=PP_ALIGN.RIGHT, spc=90)
    notes(s, """【开场·30 秒】
上一版课件讲的是"五个岗位、三盏灯"。这一版只换一件事：把"谁来做"换成"凭什么做"。
学生只需要记住四句话：SKILL 管怎么做，Function Calling 管怎么表达，MCP/CLI 管怎么接和执行，守门管能不能发。

【先给结论】今天不是教他们写一个更聪明的模型，是教他们把"聪明"关进四个边界里。

【现场提醒】整套东西离线可跑，不用 API Key；后面第 22、41 页会真的把服务跑起来。""")
    return s


# ---------------------------------------------------------------- P02 场景
def p02(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "00 / 入口", LESSON1, 2, active=1)
    title(s, "服务台的一天",
          "学生说一句话，屏幕给出一条带出处的答复；答不出的地方，也说清为什么答不出。")

    # 左侧：对话模拟
    lx, ly, lw = ML, 2.26, 6.55
    card(s, lx, ly, lw, 3.42)
    # 学生气泡
    rect(s, lx + 2.28, ly + 0.22, lw - 2.52, 0.80, fill=PANEL_3, line=LINE, radius=0.10)
    tx(s, lx + 2.46, ly + 0.32, 0.6, 0.22, "学生", size=7.6, color=TX4)
    tx(s, lx + 2.46, ly + 0.54, lw - 2.9, 0.42, "我转过专业，今年还能评奖学金吗？",
       size=12.5, color=TX)
    # 答复卡
    card(s, lx + 0.24, ly + 1.18, lw - 0.48, 2.06, fill=PANEL_2, line=LINE)
    tx(s, lx + 0.46, ly + 1.30, 2.4, 0.22, "SKILL · 奖学金资格", size=7.6, color=LIME, spc=40)
    tx(s, lx + 0.46, ly + 1.56, lw - 1.0, 0.62,
       "2026 学年不能评：转专业当年不参评。\n下一学年可以申请，还差 4 学分。",
       size=13.5, color=TX, bold=True, line_spacing=1.42)
    for i, c in enumerate(["STU-2291#L3", "POL-2026#5.2", "POL-2026#附件二#2"]):
        chip(s, lx + 0.46 + i * 1.62, ly + 2.30, c, color=TEAL, size=7.2, mono=True, pad=0.10)
    for i, (nm, ok) in enumerate((("引用", True), ("复算", True), ("支撑", True))):
        bx = lx + 0.46 + i * 1.02
        dot(s, bx + 0.05, ly + 2.80, 0.09, LIME if ok else RED)
        tx(s, bx + 0.16, ly + 2.70, 0.8, 0.24, nm, size=8, color=TX2)
    tx(s, lx + lw - 2.28, ly + 2.68, 1.40, 0.26, "守门 通过", size=7.8, color=LIME, bold=True,
       align=PP_ALIGN.RIGHT)
    tx(s, lx + 0.02, ly + 3.54, lw - 0.1, 0.24, "答复下面永远带着：出处、三盏灯、能不能发。",
       size=8.2, color=TX3)

    # 右侧：三段
    rx, rw = 7.62, 4.93
    blocks = [
        ("入口", "语音只把声音转成文字。", "听到「假学金」要纠正成「奖学金」，但不许顺手改写问题。", TEAL),
        ("门里", "复述、抽槽位、认意图，再选 SKILL。", "每一步都留下产物：一句话、几个参数、一条剧本。", LIME),
        ("出门", "守门三查：引用、复算、支撑。", "有一盏红就退回；跨部门就转人工；没原文就拒答。", RUST),
    ]
    y = 2.28
    for name, line1, line2, color in blocks:
        rect(s, rx, y, 0.045, 1.10, fill=color)
        tx(s, rx + 0.22, y + 0.02, 1.6, 0.24, name, size=8.5, color=color, bold=True, spc=120)
        tx(s, rx + 0.22, y + 0.28, rw - 0.3, 0.34, line1, size=11.5, color=TX, bold=True)
        tx(s, rx + 0.22, y + 0.66, rw - 0.3, 0.44, line2, size=8.6, color=TX3, line_spacing=1.35)
        y += 1.30

    keyline(s, 6.44, "先复述，再查证；先有原文，再开口。", color=LIME, size=14)
    notes(s, """【现场演示】这一页就是工作台首页：问一句、答一句，下面带出处和三盏灯。
【一句话概括】门口负责听清，门里负责查清，出门前负责核对。
【设问】如果学生问的是"图书馆能借几本书"，这条链路还成立吗？——成立，只是换一条 SKILL（第 7 页）。
【提醒学生】不要被"AI"三个字带走注意力：这条链路上，真正难的是第 5、6、7 段。""")
    return s


# ---------------------------------------------------------------- P03 七段
def p03(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "00 / 入口", LESSON1, 3, active=None)
    title(s, "一句话，经过七段",
          "语音只负责第一段。后面每一段都留下可核对的产物，出问题时能指出错在哪一段。")

    detail = {"语音": "文本 + 置信度", "SKILL": "计划：几步、调什么",
              "Function Calling": "调用卡：名字 + 参数", "MCP / CLI": "stdio / argv",
              "事实": "数据 + 原文块", "答复": "一句话结论", "守门": "三盏灯 + 结论"}
    chain_with_icons(s, ML, 2.12, CW, 1.92, detail=detail)

    # Agent 三件事
    y = 4.32
    card(s, ML, y, CW, 0.88, fill=PANEL_2)
    tx(s, ML + 0.24, y + 0.13, 2.6, 0.24, "Agent 在选 SKILL 之前", size=8, color=TEAL, bold=True, spc=100)
    tx(s, ML + 0.24, y + 0.42, 8.7, 0.36,
       "先复述（复述错了，学生当场能改），再抽槽位（学号、学期、事项），再认意图（这件事归哪条剧本）。",
       size=9.8, color=TX2)
    for i, (k, v) in enumerate((("复述", "你说的"), ("槽位", "要什么"), ("意图", "办什么"))):
        bx = ML + 9.28 + i * 0.80
        chip(s, bx, y + 0.44, k, color=TEAL, size=7.4, pad=0.09)

    # 三段对比
    y2 = 5.36
    cols = [
        ("模型参与的两段", "写调用卡、组织答复", "第 3、6 段", LIME),
        ("模型不参与的五段", "转写、选流程、执行、事实、守门", "第 1–2、4–5、7 段", TEAL),
        ("最容易出错的段", "空结果、越权、交接丢话", "第 4、5、7 段", RUST),
    ]
    cw2 = (CW - 0.36) / 3
    for i, (h1, h2, h3, color) in enumerate(cols):
        x = ML + i * (cw2 + 0.18)
        rect(s, x, y2, cw2, 1.10, fill=PANEL, line=LINE, radius=0.06)
        rect(s, x + 0.02, y2, 0.045, 1.06, fill=color)
        tx(s, x + 0.22, y2 + 0.13, cw2 - 0.36, 0.24, h1, size=8, color=color, bold=True, spc=80)
        tx(s, x + 0.22, y2 + 0.40, cw2 - 0.36, 0.30, h2, size=9.4, color=TX)
        tx(s, x + 0.22, y2 + 0.74, cw2 - 0.36, 0.26, h3, size=8.2, color=TX3)

    keyline(s, 6.72, "模型只在第 3、6 段；另外五段决定它能看到什么、能不能出门。",
            color=LIME, size=13.5)
    notes(s, """【板书】把七段写在黑板上，中间第 6 段用黄笔圈一下：模型只在这儿。
【讲法】"你以为是模型在回答，其实是前五段把答案的零件都摆好了，模型只负责把它们说成人话。"
【追问】第 4 段 MCP 和 CLI 有什么区别？——一个管标准连接，一个管本地命令（第 18 页）。
【埋点】第 7 段守门不是模型，是规则；规则写死在 guard.json 里。""")
    return s


# ---------------------------------------------------------------- P04 语音
def p04(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "00 / 入口", LESSON1, 4, active=1)
    title(s, "语音只负责转写",
          "门口的事，门口办完。转写可以纠正错字，但不能顺手改写学生的问题。")

    # 左：做什么
    lx, lw = ML, 5.72
    card(s, lx, 2.26, lw, 3.05)
    tx(s, lx + 0.26, 2.42, lw - 0.5, 0.24, "语音该做的事", size=8.5, color=TEAL, bold=True, spc=120)
    rows(s, lx + 0.26, 2.78, lw - 0.5, [
        ("把声音转成文字", "whisper.cpp，本地跑，不联网"),
        ("给一个置信度", "低于 0.7 先让人核对，不直接发送"),
        ("听不清就说听不清", "静音与噪声返回空串，交给界面提示重说"),
    ], row_h=0.78, size=11.2, sub_size=8.6, num_color=TEAL)

    # 右：不该做
    rx, rw = lx + lw + 0.30, CW - lw - 0.30
    card(s, rx, 2.26, rw, 3.05, fill=PANEL_2)
    tx(s, rx + 0.26, 2.42, rw - 0.5, 0.24, "语音不该做的事", size=8.5, color=RUST, bold=True, spc=120)
    rows(s, rx + 0.26, 2.78, rw - 0.5, [
        ("不改写问题", "「顺便帮我查一下」不能被悄悄删掉"),
        ("不选 SKILL", "选能力是 Agent 的事，不是 ASR 的事"),
        ("不做业务判断", "听成「转专员」也不许自己猜成「转专业」再答"),
        ("不决定查什么", "它只交出文本，不交出计划"),
    ], row_h=0.60, size=10.6, sub_size=8.2, num_color=RUST, sep=False)

    # 指标
    y = 5.52
    hline(s, ML, y, CW, LINE_SOFT, 0.6)
    mini_stat(s, ML, y + 0.16, "0.10", "端到端字错率（15 条实测）", color=TEAL, size=20, w=2.5)
    mini_stat(s, ML + 2.75, y + 0.16, "94 字", "识别词表（超了反而更差）", color=TEAL, size=20, w=2.6)
    mini_stat(s, ML + 5.55, y + 0.16, "20 s", "单次录音上限", color=TEAL, size=20, w=2.2)
    mini_stat(s, ML + 8.05, y + 0.16, "0.20", "置信度下限，低于就重说", color=TEAL, size=20, w=3.2)

    keyline(s, 6.56, "门口再漂亮，门里没有东西，学生还是拿不到答案。", color=TEAL, size=13.5)
    notes(s, """【实测数字】这些不是拍的：5 段干净录音人工退化出 35 条"真实麦克风条件"样本，改了三处（录音上限 8→20 秒、词表 304→94 字、预处理改按底噪剪），端到端 CER 从 0.1388 降到 0.1014。
【课堂提醒】不要让学生以为"语音准 = 系统好"。语音只决定输入质量，决定不了答案对错。
【一个坑】whisper 的提示词预算约 224 token，词表长了会从前面截断；所以词表要短。
【过渡】语音交出一个字符串，接下来 Agent 要先做三件事。""")
    return s


# ---------------------------------------------------------------- P05 分工
def p05(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "00 / 入口", LESSON1, 5, active=None, footer=False)

    tx(s, ML, 1.06, 6.4, 0.26, "这一页只讲一句话", size=9, color=LIME, bold=True, spc=220)
    tx(s, ML, 1.36, 8.6, 0.6, "一句话分工", size=30, color=TX, bold=True, spc=-10)

    items = [
        ("01", "SKILL", "管「怎么做」", "先问什么、再查什么、要带哪几条原文", LIME, "skill", "定"),
        ("02", "Function Calling", "管「怎么表达调用」", "调什么工具、传什么参数，写在调用卡上", TEAL, "call", "说"),
        ("03", "MCP / CLI", "管「怎么接和执行」", "标准连接与本地命令，只返回事实", RUST, "plug", "做"),
        ("04", "守门", "管「能不能发」", "引用、复算、支撑，三盏灯说了算", RED, "shield", "判"),
    ]
    y = 2.10
    for num, who, what, line, color, ic, verb in items:
        icon(s, ML, y + 0.04, 0.52, ic, color)
        tx(s, ML + 0.74, y + 0.14, 0.42, 0.22, num, size=8.6, color=color, font=MONO, bold=True)
        tx(s, ML + 0.74, y - 0.04, 3.0, 0.40, who, size=19, color=TX, bold=True,
           font=MONO if who != "守门" else CJK)
        tx(s, ML + 3.86, y + 0.00, 2.6, 0.38, what, size=14.5, color=color, bold=True)
        tx(s, ML + 6.40, y + 0.06, CW - 7.90, 0.34, line, size=9.2, color=TX3, line_spacing=1.35)
        tx(s, W - MR - 0.72, y - 0.10, 0.66, 0.62, verb, size=30, color=GHOST, bold=True,
           font=CJK, align=PP_ALIGN.CENTER)
        hline(s, ML, y + 0.70, CW, LINE_SOFT, 0.6)
        y += 0.92

    card(s, ML, 6.02, CW, 0.78, fill=PANEL_2, line=LINE_SOFT)
    tx(s, ML + 0.26, 6.16, CW - 0.5, 0.5,
       "四句话，四个边界。边界清楚，故障才查得清；边界的背面，就是这门课要练的手艺。",
       size=12, color=TX2)
    notes(s, """【核心观念·这一页要停 3 分钟】
一句一句念，每念一句停一下，问："这句话里，谁在做事？"
- SKILL 做事 = 定流程；Function Calling 做事 = 说清调用；MCP/CLI 做事 = 真的去取；守门做事 = 决定发不发。
【最容易混的两句】"Function Calling 和 MCP 有什么区别？"——一个说，一个做。说的人不负责执行，做的人不负责判断。
【板书】四个词竖着写，右边各写一个动词：定 / 说 / 做 / 判。""")
    return s


# ---------------------------------------------------------------- P06 章节一
def p06(prs):
    return section(prs, 1, "SKILL 管流程", "同一句话，可能归三条剧本。选错了，后面每一步都对也没用。",
                   [("八条剧本", "什么时候用、几步、要带哪几条原文"),
                    ("六个格", "触发、槽位、步骤、权限、空结果、引用"),
                    ("三种选错", "答错人 / 答错事 / 答不了"),
                    ("动手改一条", "加一步，跑工单，看五列")], 6,
                   note="【进入第一节·1 分钟】\n"
                        "先问一句：刚才那句话，该由谁决定「先查什么」？——是剧本，不是模型。\n\n"
                        "【本节目标】看完这四页，学生应该能：读出一条 SKILL 的六个格、说出三种选错、动手给一条 SKILL 加一步。\n\n"
                        "【提醒】「流程」这个词容易飘，落到文件上就是 skills.json 里的 steps。")


# ---------------------------------------------------------------- P07 八条
def p07(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "01 / SKILL", LESSON1, 7, active=2)
    title(s, "八条剧本，各管一件事",
          "学生的每句话，先要落到一条剧本上；落错了，后面全是白工。")

    data = []
    for i, sid in enumerate(SKILL_ORDER, 1):
        sk = SKILLS.get(sid) or {}
        steps = [s for s in (sk.get("steps") or []) if not s.get("optional")]
        cites = (sk.get("compose") or {}).get("citations")
        if cites == "$spans":
            cite = "按检索结果"
        elif cites:
            cite = f"{len(cites)} 条"
        else:
            cite = "不需要"
        data.append((f"{i:02d}", SKILL_SHORT[sid], sk.get("kicker", ""), SKILL_WHEN[sid],
                     f"{len(steps)} 步", cite))

    table(s, ML, 2.18, CW,
          ["", "SKILL", "一句话", "什么时候用", "计划", "必带原文"],
          [0.50, 1.72, 2.52, 3.55, 0.95, 1.30],
          data, size=9.4, head_size=8, row_h=0.44,
          colors={7: TX2})

    keyline(s, 6.30, "剧本不是提示词：提示词写在话里，剧本写在文件里，能被检查、能被工单验。",
            color=LIME, size=12.5)
    notes(s, """【看图】第 7 行 policy_rag 是兜底：前面七条都不认领，就走向量检索。
【关键】第 8 行 smalltalk 排在最前面，但它有一串"排除词"（转专业、学分、奖学金……），所以带事项的问题不会被它抢走。
【提问】"我转过专业，今年还能评奖学金吗"落在第几条？——第 1 条 award_elig（同时命中"转专业"和"奖学金"）。
【提醒】剧本顺序在 skills.json 的 order 里，改顺序就是改优先级。""")
    return s


# ---------------------------------------------------------------- P08 六个格
def p08(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "01 / SKILL", LESSON1, 8, active=2)
    title(s, "一条 SKILL，长这样", "六个格：少一个，跑起来就会在某个工单上露馅。")

    src = """
"award_elig": {
  "when":   {"all": [["奖学金","评奖"], ["转专业","转","专业"]],
             "none": ["国奖","助学金","困难"]},
  "slots":  [{"name":"student","required":true},
             {"name":"term","required":true}],
  "steps":  [{"id":"s1","tool":"student.get"},
             {"id":"s2","tool":"major_change.get"},
             {"id":"s3","tool":"credits.get"},
             {"id":"s4","tool":"policy.get"},
             {"id":"s5","tool":"clause.get"}],
  "scopes": ["student:read", "policy:read"],
  "calc":   {"shortfall": "s4.threshold - s3.total"},
  "empty":  {"when": {"step":"s2","path":"items_count","eq":0},
             "say": "列表为空不等于没有申请"},
  "compose":{"citations": ["STU-2291#L3","POL-2026#5.2",
                           "POL-2026#附件二#2"]}
}
"""
    codebox(s, ML, 2.10, 6.72, 4.14, [ln for ln in src.strip("\n").split("\n")],
            title_text="config/skills.json · 节选", size=9.0, lh=0.222)

    cells = [
        ("01", "触发", "when：命中哪些词才算这件事，排除词防抢答", LIME),
        ("02", "槽位", "slots：学号、学期；缺了必填就追问，不猜", TEAL),
        ("03", "步骤", "steps：先查谁、后查谁；顺序是流程，不是模型临场想", LIME),
        ("04", "权限", "scopes：这次调用带哪几把钥匙，多了也没有用", TEAL),
        ("05", "空结果", "empty：list 为空时怎么解释，写死，不靠临场发挥", RUST),
        ("06", "引用", "citations：这条答复必须带哪几段原文", LIME),
    ]
    rx = 7.78
    rw = W - MR - rx
    for i, (num, name, line, color) in enumerate(cells):
        cx = rx + (i % 2) * (rw / 2)
        cy = 2.10 + (i // 2) * 1.40
        card(s, cx, cy, rw / 2 - 0.12, 1.24, fill=PANEL, line=LINE)
        tx(s, cx + 0.18, cy + 0.14, 0.4, 0.22, num, size=7.6, color=color, font=MONO, bold=True)
        tx(s, cx + 0.18, cy + 0.38, rw / 2 - 0.5, 0.28, name, size=12.5, color=TX, bold=True)
        tx(s, cx + 0.18, cy + 0.70, rw / 2 - 0.46, 0.46, line, size=7.8, color=TX3,
           line_spacing=1.35)

    tx(s, ML, 6.42, CW, 0.3, "六个格都能被工具读、被工单验；写在提示词里的「要求」，验不了。",
       size=10, color=TX3)
    notes(s, """【讲法】把这一页当成"剧本的表格"：学生以后自己写 SKILL，就照这六个格填。
【重点】第 5 格 empty 和第 6 格 citations 是这两版课件加的东西：空结果要解释，引用要写死在剧本里，不能靠模型发挥。
【提问】calc 是什么？——差额不是模型算的，是剧本里写好的表达式，守门再用它复算一遍（第 30 页）。
【易错】scopes 只在执行时用；写在 SKILL 里，是为了让"这条剧本能碰哪些数据"一眼可见。""")
    return s


# ---------------------------------------------------------------- P09 选错
def p09(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "01 / SKILL", LESSON1, 9, active=2)
    title(s, "选错剧本的三种错法", "三种错，症状完全不同；先认症状，再改 when。")

    cases = [
        ("A", "答错人", "把「学分门槛」当成「奖学金资格」",
         "问：2026 版奖学金要多少学分？\n答成了转专业当年的资格结论。",
         "两条剧本都含「奖学金」「学分」；\nwhen 里没写排除词。", "加 none，把转专业从 award_rule 里排掉"),
        ("B", "答错事", "把「转专业进度」当成「转专业学分」",
         "问：申请到哪一步了？\n答成了学分怎么认定。",
         "两条剧本共用「转专业」；\n状态词没进 when。", "给 major_status 加状态词组"),
        ("C", "答不了", "该走检索，却走了确定性流程",
         "问：图书馆能借几本书？\n被 smalltalk 的「帮我查」抢走。",
         "smalltalk 排在前面，且没有排除词。", "给 smalltalk 加 domain 排除词"),
    ]
    cw = (CW - 0.36) / 3
    for i, (tag, name, sub, symptom, why, fix) in enumerate(cases):
        x = ML + i * (cw + 0.18)
        card(s, x, 2.16, cw, 3.70)
        tx(s, x + 0.24, 2.32, 0.4, 0.24, tag, size=10, color=RUST, font=MONO, bold=True)
        tx(s, x + 0.24, 2.60, cw - 0.44, 0.32, name, size=16, color=TX, bold=True)
        tx(s, x + 0.24, 2.94, cw - 0.44, 0.30, sub, size=8.4, color=TX3, line_spacing=1.3)
        hline(s, x + 0.24, 3.32, cw - 0.48, LINE_SOFT, 0.6)
        tx(s, x + 0.24, 3.44, cw - 0.44, 0.22, "症状", size=7.6, color=TX4, spc=80)
        tx(s, x + 0.24, 3.64, cw - 0.44, 0.72, symptom, size=8.6, color=TX2, line_spacing=1.45)
        tx(s, x + 0.24, 4.40, cw - 0.44, 0.22, "原因", size=7.6, color=TX4, spc=80)
        tx(s, x + 0.24, 4.60, cw - 0.44, 0.62, why, size=8.6, color=TX2, line_spacing=1.45)
        tx(s, x + 0.24, 5.30, cw - 0.44, 0.22, "改法", size=7.6, color=LIME, spc=80)
        tx(s, x + 0.24, 5.50, cw - 0.44, 0.30, fix, size=8.6, color=LIME, line_spacing=1.35)

    keyline(s, 6.20, "剧本选错，后面五段全对也没用：答案会非常漂亮地回答另一个问题。",
            color=RUST, size=13)
    notes(s, """【真实来源】A、C 两种错，是上一版真的踩过的坑：加了 38 份制度以后，"奖学金/学分"的确定性分支把"毕业学分、创新学分"截走了。
【讲法】三种错法的修法都指向同一个地方：when。不是改模型，是改剧本的触发条件。
【工单对应】第 35 页的 T-03 就是在守 A 这种错：问的是门槛和时间，不能答成资格。
【板书】when = 触发词 + 排除词 + 顺序。""")
    return s


# ---------------------------------------------------------------- P10 实操一
def p10(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "01 / SKILL", LESSON1, 10, active=2)
    title(s, "动手：给一条 SKILL 加一步", "只改一个文件：config/skills.json。加完立刻用同一张工单验。")

    src = """
# ① 打开 config/skills.json，找到 award_rule
"steps": [
  {"id":"s1","tool":"credits.get","args":{"student_id":"{student}"}},
  {"id":"s2","tool":"policy.get","args":{"policy_id":"POL-2026"}},
  {"id":"s3","tool":"clause.get","args":{"span_id":"POL-2026#时间"}},
  # ② 加这一步：走 CLI，跑本地校历脚本
  {"id":"s4","tool":"calendar.get","args":{"term":"{term}"}}
]

# ③ 结论里就能用上这一步的结果
"conclusion": "……按校历现在是第 {s4.week} 教学周，今年这批已经截止。"

# ④ 重启服务，跑同一张工单
$ runtime\\python\\python.exe labs\\ticket_runner.py --out out.json
> 工单 7/7 通过；五列格子 35/35
"""
    code_src(s, ML, 2.10, 7.30, 3.94, src, title_text="skills.json · 加一步", size=8.8, lh=0.226)

    rx = 8.32
    rw = W - MR - rx
    card(s, rx, 2.10, rw, 3.94, fill=PANEL_2)
    tx(s, rx + 0.22, 2.24, rw - 0.4, 0.24, "加一步之前，先想清三件事", size=8.2, color=LIME, spc=90)
    rows(s, rx + 0.22, 2.60, rw - 0.42, [
        ("参数从哪来", "槽位里有没有 term；没有就去加"),
        ("失败怎么办", "脚本超时/没输出，这步算失败还是跳过"),
        ("引用够不够", "新步骤要不要补一条原文"),
    ], row_h=0.86, size=9.4, sub_size=7.8)
    hline(s, rx + 0.22, 5.32, rw - 0.44, LINE_SOFT, 0.6)
    tx(s, rx + 0.22, 5.44, rw - 0.4, 0.46, "改完不要只跑一次：工单表会告诉你，\n有没有把别的 SKILL 挤坏。",
       size=8.4, color=TX3, line_spacing=1.4)

    keyline(s, 6.34, "剧本能改，才叫流程；只能写一次，那叫提示词。", color=LIME, size=13)
    notes(s, """【动手 8 分钟】让每组真的去改这一行，然后跑 ticket_runner。改对的标志：T-03 的结论里出现"第 15 教学周"，五列仍是 35/35。
【常见翻车】① 忘了给 award_rule 加 term 槽位 → 参数校验直接红；② 加了步骤没补 citations → 引用灯还是绿，但结论里多了没出处的数字 → 复算灯红。
【讲法】"加一步"是最小的流程改动，但它同时牵动槽位、参数、引用三处——这就是为什么流程要写成文件。""")
    return s


# ---------------------------------------------------------------- P11 章节二
def p11(prs):
    return section(prs, 2, "Function Calling 管表达", "它只把「要调什么、传什么」说清楚；执行和权限不归它管。",
                   [("一张调用卡", "名字 + 参数，两个人能看懂"),
                    ("参数挡在前面", "Schema 不过，调用根本发不出去"),
                    ("只说不做", "说的人不执行，做的人不判断"),
                    ("三种参数错", "缺参、类型错、多传参")], 11,
                   note="【进入第二节·1 分钟】\n"
                        "上一节决定「做什么」，这一节决定「怎么说」。说清楚的标准只有一条：别人拿着这张卡，能复现这次调用。\n\n"
                        "【一句话】Function Calling 是嘴，不是手。\n\n"
                        "【伏笔】第 13 页的 Schema 和第 14 页的「只说不做」，是这一节的两根柱子。")


# ---------------------------------------------------------------- P12 调用卡
def p12(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "02 / 调用", LESSON1, 12, active=3)
    title(s, "一张调用卡", "模型把这一步说成一张卡：调哪个工具，传哪些参数。")

    src = """
{
  "id": "call_02",
  "type": "function",
  "function": {
    "name": "major_change.get",
    "arguments": {
      "student_id": "XQ-20240317"
    }
  }
}
"""
    codebox(s, ML, 2.16, 6.30, 3.20, [ln for ln in src.strip("\n").split("\n")],
            title_text="一次调用的完整表达", size=9.6, lh=0.235)

    rx, rw = 7.42, W - MR - 7.42
    tx(s, rx, 2.16, rw, 0.26, "三个字段，三种责任", size=8.2, color=TX3, spc=100)
    fields = [
        ("id", "这次调用的编号", "日志里能回放：第 2 次调用出了什么问题", TEAL),
        ("name", "工具的完整名字", "带服务前缀，避免两个系统各有一个 get", LIME),
        ("arguments", "参数，按 Schema 填", "必填项、类型、格式，都在这里被校验", RUST),
    ]
    y = 2.52
    for k, what, why, color in fields:
        card(s, rx, y, rw, 0.86, fill=PANEL, line=LINE)
        tx(s, rx + 0.18, y + 0.14, 1.0, 0.24, k, size=10, color=color, font=MONO, bold=True)
        tx(s, rx + 1.12, y + 0.12, rw - 1.3, 0.26, what, size=10.4, color=TX)
        tx(s, rx + 1.12, y + 0.44, rw - 1.3, 0.30, why, size=8, color=TX3)
        y += 0.96

    card(s, ML, 5.60, CW, 0.78, fill=PANEL_2, line=LINE_SOFT)
    tx(s, ML + 0.26, 5.72, CW - 0.5, 0.54,
       "调用卡是「说的话」，不是「做的事」：卡里没有权限字段，也没有执行结果——那两样都在通道里。",
       size=11, color=TX2)

    keyline(s, 6.62, "能把调用说清楚，模型才算会「用工具」；说得清不等于做得成。", color=TEAL, size=12.5)
    notes(s, """【对照】这张卡和 OpenAI 的 function_call 结构一致，学生以后看任何框架都能对上。
【讲法】强调"卡里没有的东西"：没有权限、没有结果、没有重试策略。三样都没有，说明它只负责表达。
【提问】如果模型把 arguments 写成 {"student_id": ""}，会怎样？——第 13 页，Schema 直接挡回去。
【伏笔】第 27 页会看到五张卡连在一起长什么样。""")
    return s


# ---------------------------------------------------------------- P13 参数
def p13(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "02 / 调用", LESSON1, 13, active=3)
    title(s, "参数挡在前面", "Schema 不过，调用根本发不出去：不花一次网络请求，也不惊动任何数据。")

    data = [
        ("缺必填项", '{"student_id": ""}', "缺少必填参数 student_id", "回槽位，补学号或追问"),
        ("格式不对", '{"student_id": "20240317"}', "格式不对（要匹配 ^XQ-[0-9]{8}$）", "告诉模型学号长什么样"),
        ("枚举越界", '{"policy_id": "POL-26"}', "只能是 POL-2026 / POL-2025", "给枚举，不给自由发挥"),
        ("多传参数", '{"student_id": "XQ-20240317", "debug": true}',
         "多传了未声明的参数 debug", "additionalProperties: false"),
    ]
    table(s, ML, 2.20, CW,
          ["错法", "模型写出来的参数", "Schema 的回话", "怎么修"],
          [1.28, 3.55, 4.10, 2.75],
          data, size=9.4, head_size=8, row_h=0.52, mono_cols=(1,))

    lx, lw = ML, 6.30
    src = """
"credits.get": {
  "parameters": {
    "type": "object",
    "properties": {
      "student_id": {"type": "string",
                     "pattern": "^XQ-[0-9]{8}$"}
    },
    "required": ["student_id"], "additionalProperties": false
  }
}
"""
    codebox(s, lx, 4.80, lw, 1.58, [ln for ln in src.strip("\n").split("\n")],
            title_text="config/functions.json · 一个工具的入参", size=7.8, lh=0.118,
            pad_top=0.38)

    rx = 7.30
    rw = W - MR - rx
    tx(s, rx, 4.80, rw, 0.24, "校验放在 FC 这一层，好处有三个", size=8.2, color=LIME, spc=90)
    for i, line in enumerate(("参数不对，连通道都不用进",
                              "回话是「缺 student_id」，不是「调用失败」",
                              "每次调用都存了 parameters 原文")):
        yy = 5.16 + i * 0.44
        dot(s, rx + 0.04, yy + 0.11, 0.075, LIME)
        tx(s, rx + 0.20, yy - 0.01, rw - 0.24, 0.28, line, size=8.4, color=TX2)

    keyline(s, 6.58, "参数这一层只问「写得对不对」；有没有权限，是下一层的事。", color=TEAL, size=12)
    notes(s, """【现场演示】把 student_id 改成 "20240317"，看服务返回的 calls[0].valid=false 和 errors。
【讲法】这一层是"最便宜的拦截"：不查库、不联网、不发消息，几行正则就挡住了大多数错。
【边界】参数对，业务也可能错（比如查对了学号、查错了学期）——那要用工单验，Schema 管不了。
【过渡】下一句要讲清楚：FC 说完了就退场。""")
    return s


# ---------------------------------------------------------------- P14 只说不做
def p14(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "02 / 调用", LESSON1, 14, active=3)
    title(s, "FC 只说不做", "把「表达」和「执行」分开，越权才有地方拦、出错才查得清。")

    cols = [
        ("Function Calling", "说", LIME,
         ["写清工具名与参数", "按 Schema 自检", "把顺序摆出来", "不碰数据、不判权限"],
         "输出：一张（或多张）调用卡"),
        ("MCP / CLI", "做", TEAL,
         ["起进程 / 发 JSON-RPC", "检查 scopes 与白名单", "真的去读文件、查库", "把结果归一成同一形状"],
         "输出：事实 + 原文块"),
        ("守门", "判", RUST,
         ["引用能不能点开", "数字能不能复算", "空结果有没有解释", "结论能不能发"],
         "输出：三盏灯 + 一个结论"),
    ]
    cw = (CW - 0.40) / 3
    for i, (name, verb, color, items, out) in enumerate(cols):
        x = ML + i * (cw + 0.20)
        card(s, x, 2.20, cw, 3.60)
        rect(s, x + 0.02, 2.20, cw - 0.04, 0.05, fill=color)
        tx(s, x + 0.24, 2.38, cw - 0.44, 0.34, name, size=13.5, color=TX, bold=True,
           font=MONO if i < 2 else CJK)
        w = chip(s, x + 0.24, 2.78, verb, color=color, size=9, pad=0.16)
        y = 3.24
        for it in items:
            dot(s, x + 0.28, y + 0.11, 0.07, color)
            tx(s, x + 0.42, y - 0.02, cw - 0.66, 0.30, it, size=9.2, color=TX2)
            y += 0.40
        hline(s, x + 0.24, 5.24, cw - 0.46, LINE_SOFT, 0.6)
        tx(s, x + 0.24, 5.36, cw - 0.44, 0.32, out, size=8.2, color=color)

    keyline(s, 6.22, "说的人不执行，做的人不判断，判的人不改答案。", color=LIME, size=14)
    notes(s, """【一句话】FC 是"嘴"，MCP/CLI 是"手"，守门是"闸"。
【为什么必须分开】如果让 FC 顺便执行，那"越权"就只能靠模型的自觉；模型一被诱导，防线就没了。
【真实例子】第 32 页 T-04：模型发出了 aid.list 的调用卡，卡没问题，是通道拒绝的。
【板书】说 / 做 / 判 三个字，横着写。""")
    return s


# ---------------------------------------------------------------- P15 三种参数错
def p15(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "02 / 调用", LESSON1, 15, active=3)
    title(s, "三种参数错，三种改法", "前三种 Schema 能挡；第四种挡不住，得靠工单。")

    data = [
        ("缺参", "student_id 没传", "Schema / 必填", "槽位补齐，或追问"),
        ("类型错", "top_k 传了 \"3\"", "Schema / 类型", "让模型按类型写，别自己转"),
        ("多传参", "多带一个 debug", "Schema / 封闭对象", "additionalProperties: false"),
        ("业务错", "学号对、学期错", "Schema 挡不住", "工单验：参数齐全 + 出处对"),
    ]
    table(s, ML, 2.22, CW,
          ["错法", "例子", "谁发现", "怎么修"],
          [1.55, 4.05, 2.85, 3.30],
          data, size=10.2, head_size=8.2, row_h=0.60,
          colors={3: RUST})

    # 下半：三种错各自在日志里的样子
    logs = [
        ("缺参", "valid=false · errors=[\"缺少必填参数 student_id\"]", LIME),
        ("类型错", "valid=false · errors=[\"top_k 应该是整数\"]", TEAL),
        ("多传参", "valid=false · errors=[\"多传了未声明的参数 debug\"]", RUST),
    ]
    y = 5.02
    tx(s, ML, y, 4.6, 0.24, "这些错不会走到网络，日志里只留一行", size=8.2, color=TX3, spc=60)
    y += 0.34
    for name, line, color in logs:
        dot(s, ML + 0.04, y + 0.12, 0.08, color)
        tx(s, ML + 0.20, y, 0.9, 0.24, name, size=8.6, color=color, bold=True)
        tx(s, ML + 1.10, y - 0.01, CW - 1.2, 0.26, line, size=9.2, color=TX2, font=MONO)
        y += 0.34

    keyline(s, 6.62, "参数全对，答案也可能错；所以最后一列必须用工单验，不能只靠 Schema。",
            color=RUST, size=12)
    notes(s, """【讲法】前三种是"写错了"，第四种是"写对了但想错了"。
【课堂练习】让每组举一个"参数全对、业务错"的例子（比如查奖学金用了旧版 POL-2025）。
【对应工单】T-03 就是第四种：参数全对，但如果 SKILL 选成 award_elig，答案会答成资格而不是门槛。
【提醒】不要在 prompt 里反复强调"参数要填全"，把它交给 Schema——机器能查的，不要靠人记。""")
    return s


# ---------------------------------------------------------------- P16 实操二
def p16(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "02 / 调用", LESSON1, 16, active=3)
    title(s, "动手：写一张自己的调用卡", "先写卡，再补 Schema，最后看它被通道接住。")

    src = """
# ① 先写卡：查校历，学期从槽位来
{"id":"call_09","type":"function","function":{
   "name":"calendar.get",
   "arguments":{"term":"2026-2027-1"}}}

# ② 在 config/functions.json 里补一条工具声明
{"name":"calendar.get","channel":"cli",
 "parameters":{"type":"object",
   "properties":{"term":{"type":"string",
     "pattern":"^[0-9]{4}-[0-9]{4}-[12]$"}},
   "required":["term"],"additionalProperties":false}}

# ③ 真的发一次，看通道返回什么
$ curl -s -X POST http://127.0.0.1:8770/api/ask \\
    -H "Content-Type: application/json" \\
    -d "{\\"question\\":\\"2026 版奖学金什么时候申请？\\"}"
> "calls":[{"name":"calendar.get","channel":"cli","ok":true,"ms":118}]
"""
    code_src(s, ML, 2.06, 7.85, 4.24, src, title_text="三小步：卡 → 声明 → 调用", size=8.2, lh=0.212)

    rx = 8.86
    rw = W - MR - rx
    tx(s, rx, 2.06, rw, 0.24, "验收看三处", size=8.2, color=LIME, spc=100)
    checks = [
        ("卡能被读", "calls[i].valid = true"),
        ("通道能接", "channel = cli，不是 mcp"),
        ("结果能归一", "data.week 有值，spans 为空"),
    ]
    y = 2.40
    for name, line in checks:
        card(s, rx, y, rw, 0.80, fill=PANEL, line=LINE)
        tx(s, rx + 0.18, y + 0.12, rw - 0.34, 0.24, name, size=9.6, color=TX, bold=True)
        tx(s, rx + 0.18, y + 0.42, rw - 0.32, 0.26, line, size=8.0, color=TX3, font=MONO)
        y += 0.90

    tx(s, rx, 5.16, rw, 0.52, "CLI 的返回没有 spans：它只做定位，\n写进答复的引用仍要走 MCP。",
       size=8.0, color=RUST, line_spacing=1.4)

    keyline(s, 6.50, "先有卡，再有 Schema，最后才谈调用；顺序反了，就会一直在调 bug。", color=TEAL, size=12)
    notes(s, """【动手 10 分钟】这一页的目标是让学生亲手写出"一张能被通道接住的卡"。
【关键细节】CLI 返回没有 spans（原文块），所以 CLI 适合"查校历、跑脚本"，不适合"给引用"。这个差别在第 18 页会再讲一次。
【提示】Windows 上 curl 的双引号很容易出错，建议直接用工作台页面看 calls 字段，或者用 python -c 发请求。
【过渡】卡写好了，接下来要问：这张卡是怎么被"接住"的？""")
    return s


# ---------------------------------------------------------------- P17 章节三
def p17(prs):
    return section(prs, 3, "MCP 管连接，CLI 管执行", "两种通道，一种结果格式；越权在通道里拒绝，模型看不到它没权限的数据。",
                   [("两种通道", "MCP 标准连接 / CLI 本地命令"),
                    ("MCP 四动作", "发现、调用、结果、权限"),
                    ("CLI 三规矩", "白名单、不拼字符串、超时"),
                    ("边界表", "谁说、谁做、谁判、谁审")], 17,
                   note="【进入第三节·1 分钟】\n"
                        "卡写好了，谁来接？——两条路：MCP 接标准工具，CLI 跑本地命令。\n\n"
                        "【本节重点】不是背协议，是记住「越权在服务端拒绝」这一条：模型永远看不到它没权限的数据。\n\n"
                        "【课堂检验】让学生说出「拒绝」和「没查到」的区别。")


# ---------------------------------------------------------------- P18 两种通道
def p18(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "03 / 通道", LESSON2, 18, active=4)
    title(s, "两种通道，一种结果", "上层不该关心背后是数据库、HTTP 服务，还是一段本地脚本。")

    cols = [
        ("MCP", "标准连接 · 走协议", "plug", TEAL,
         [("用来做什么", "接标准工具服务：发现、调用、结果格式"),
          ("怎么被发现", "tools/list 返回工具名与 inputSchema"),
          ("调用长什么样", "JSON-RPC tools/call（name + arguments）"),
          ("谁判权限", "服务端按 scopes 拒绝：-32001 NO_SCOPE")]),
        ("CLI", "本地命令 · 走脚本", "terminal", RUST,
         [("用来做什么", "跑本地脚本：校历、原文定位、重建索引"),
          ("怎么被发现", "cli.json 白名单，一条一条列出来"),
          ("调用长什么样", "argv 列表：命令名与参数分开传"),
          ("谁判权限", "执行器按 agent_callable 与白名单拒绝")]),
    ]
    cw = (CW - 0.30) / 2
    for i, (name, sub, ic, color, rows_data) in enumerate(cols):
        x = ML + i * (cw + 0.30)
        card(s, x, 2.22, cw, 3.22, top=color)
        icon(s, x + 0.26, 2.40, 0.52, ic, color)
        tx(s, x + 0.96, 2.44, 2.2, 0.34, name, size=17, color=TX, bold=True, font=MONO)
        tx(s, x + 0.96, 2.78, cw - 1.2, 0.26, sub, size=8.4, color=color, bold=True, spc=40)
        yy = 3.18
        for lab, val in rows_data:
            tx(s, x + 0.26, yy, 1.35, 0.24, lab, size=7.4, color=TX4, spc=30)
            tx(s, x + 1.62, yy - 0.02, cw - 1.86, 0.44, val, size=8.6, color=TX2,
               line_spacing=1.4)
            hline(s, x + 0.26, yy + 0.48, cw - 0.52, LINE_SOFT, 0.5)
            yy += 0.56

    # 两张卡下面是同一条结果格式
    ry = 5.58
    card(s, ML, ry, CW, 0.74, fill=PANEL_2, line=LINE_SOFT)
    tx(s, ML + 0.26, ry + 0.10, 3.0, 0.24, "上层看到的同一种结果", size=7.6, color=TEAL, spc=60)
    bx = ML + 3.32
    for f in ("ok", "data", "spans", "empty", "error", "ms"):
        bx += chip(s, bx, ry + 0.22, f, color=TX2, size=7.4, mono=True, pad=0.11) + 0.10
    tx(s, ML + 8.60, ry + 0.22, CW - 8.8, 0.26,
       "不管背后是数据库还是脚本，字段都一样", size=8.0, color=TX3)

    keyline(s, 6.56, "形状一样，Agent 才不用为每个系统写一套解析；换数据源，只换通道。",
            color=TEAL, size=12.5)
    notes(s, """【讲法】这一页是"标准化"的全部理由：不是时髦，是为了让上层少写分支。
【对照产品】工作台里 calls[i].channel 只有 mcp 和 cli 两个值，界面按同一个模板渲染（第 28 页）。
【关键差别】MCP 的结果带 spans（原文块），CLI 的没有——所以"给引用"的事必须走 MCP。
【提问】如果明天要把学生系统换成学校真实的 API，要改哪里？——改 mcp.json 和 mcp_tools_server，上层不动。""")
    return s


# ---------------------------------------------------------------- P19 MCP 四动作
def p19(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "03 / 通道", LESSON2, 19, active=4)
    title(s, "MCP 的四个动作", "发现、调用、结果、权限——四件事都在服务端，客户端只负责说。")

    items = [
        ("发现", "tools/list", "服务端把工具名、说明、inputSchema 一次交出来；模型不需要提前知道有哪些系统。", LIME),
        ("调用", "tools/call", "name + arguments；参数校验在 FC 那层已经做过一次，这里再兜一次底。", TEAL),
        ("结果", "content + isError", "统一成 {data, spans, empty}；上层不用为每个系统写解析。", LIME),
        ("权限", "-32001 NO_SCOPE", "服务端按 scopes 拒绝；拒绝会留下拒绝记录，守门据此说明。", RUST),
    ]
    lw = 5.02
    y = 2.10
    for name, code, line, color in items:
        card(s, ML, y, lw, 0.90)
        tx(s, ML + 0.20, y + 0.12, 1.0, 0.24, name, size=9.8, color=color, bold=True)
        tx(s, ML + 1.02, y + 0.14, lw - 1.16, 0.22, code, size=7.4, color=TX3, font=MONO)
        tx(s, ML + 0.20, y + 0.44, lw - 0.38, 0.42, line, size=7.8, color=TX2, line_spacing=1.4)
        y += 0.96

    src = """
> initialize     握手，报协议版本
< {"capabilities":{"tools":{}}}

> tools/list
< {"tools":[{"name":"credits.get",
             "inputSchema":{...}}]}

> tools/call
  {"name":"aid.list",
   "arguments":{"term":"2026-2027-1"},
   "_meta":{"scopes":["student:read"]}}
< {"error":{"code":-32001,
           "message":"NO_SCOPE",
           "data":{"required_scope":"aid:list"}}}
"""
    codebox(s, 6.10, 2.10, W - MR - 6.10, 3.84, [ln for ln in src.strip("\n").split("\n")],
            title_text="一次越权调用：请求与拒绝", size=8.0, lh=0.196)

    card(s, ML, 6.06, CW, 0.44, fill=PANEL_2, line=LINE_SOFT)
    tx(s, ML + 0.22, 6.13, CW - 0.4, 0.30,
       "把「拒绝」做成一次正常的协议返回，上层才能解释：不是没查到，是没权限——模型永远看不到它没权限的那条数据。",
       size=8.6, color=TX2)

    keyline(s, 6.66, "越权在服务端拒绝：拒绝也是一种结果，不是异常。", color=RUST, size=12)
    notes(s, """【现场演示】终端里跑一次 tools/list，让学生看到工具清单是从服务端"发现"的，不是写死在界面里的。
【讲法】"拒绝"也是一种结果：MCP 用 JSON-RPC 的 error 返回，code -32001，带 required_scope。上层据此写"我没有这个权限"，而不是"没查到"。
【对应工单】T-04 的 calls 里会出现一条 denied=true 的 aid.list。
【安全边界】服务端先查 scopes 再执行；查不到权限就不碰数据——这一点比"事后过滤"可靠。""")
    return s


# ---------------------------------------------------------------- P20 CLI 三规矩
def p20(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "03 / 通道", LESSON2, 20, active=4)
    title(s, "CLI 的三条规矩", "本地命令是必要的，但它是「手」，必须戴手套。")

    rules = [
        ("白名单", "只跑 cli.json 里列出来的命令；名字对不上，直接拒（同一句话也不会被当成命令）。"),
        ("不拼字符串", "命令与参数分开传 argv；学生说「帮我查一下；rm -rf」，那也只是一个参数。"),
        ("超时与输出上限", "脚本卡住、刷屏，都不会拖死服务；超时返回 TIMEOUT，可重试。"),
    ]
    y = 2.18
    for i, (name, line) in enumerate(rules, 1):
        tx(s, ML, y + 0.04, 0.5, 0.28, f"0{i}", size=9, color=TEAL, font=MONO, bold=True)
        tx(s, ML + 0.46, y - 0.02, 2.0, 0.30, name, size=13.5, color=TX, bold=True)
        tx(s, ML + 0.46, y + 0.34, 5.3, 0.62, line, size=9.0, color=TX2, line_spacing=1.5)
        hline(s, ML, y + 1.02, 6.0, LINE_SOFT, 0.6)
        y += 1.30

    src = """
# 白名单：不在清单里，127 直接拒
cmd = self.commands.get(name)
if cmd is None:
    return fail("UNKNOWN_COMMAND")

# 不拼字符串：argv 列表，一个一个传
argv = [python, script] + script_args
for key, spec in schema.items():
    argv += ["--" + key, str(args[key])]

# 超时与输出上限
subprocess.run(argv, timeout=cmd["timeout"],
               capture_output=True)
"""
    codebox(s, 6.90, 2.18, W - MR - 6.90, 3.30, [ln for ln in src.strip("\n").split("\n")],
            title_text="labs/cli_runner.py · 节选", size=8.2, lh=0.226)

    card(s, 6.90, 5.62, W - MR - 6.90, 0.86, fill=PANEL_2, line=LINE_SOFT)
    tx(s, 7.12, 5.72, W - MR - 7.3, 0.66,
       "「参数里塞一条命令」这种攻击，在「不拼字符串」面前直接失效：\n它只会变成一个普通的字符串参数。",
       size=8.4, color=TX2, line_spacing=1.45)

    keyline(s, 6.62, "CLI 也只返回事实，不替 Agent 做判断：跑出什么就交什么。", color=TEAL, size=12)
    notes(s, """【类比】本地命令就像实验室里的电钻：有用，但要有护罩（白名单）、要戴手套（不拼字符串）、要有急停（超时）。
【真实例子】学生说"顺便帮我把电脑里的东西删了"——这句话会作为 question 参数传进来，不会变成 shell 命令。
【讲法】"不拼字符串"这条，是很多真实事故的分界线；课上只要记住这一条，就够用了。
【对应配置】cli.json 里 agent_callable=false 的命令（重建索引），Agent 碰不到，只给人工用。""")
    return s


# ---------------------------------------------------------------- P21 边界表
def p21(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "03 / 通道", LESSON2, 21, active=4)
    title(s, "边界表：谁说、谁做、谁判", "四行写完，故障才说得清是谁的；说不清，就只能靠猜。")

    data = [
        ("模型 / Function Calling", "组织语言、写调用卡", "不执行、不判权限", "参数不合法", "调用卡 + valid"),
        ("MCP 服务端", "发现工具、执行、归一结果", "不组织答案、不改参数", "NO_SCOPE / 无记录", "请求 + 结果原文"),
        ("CLI 执行器", "跑白名单命令、限时", "不拼 shell、不判业务", "TIMEOUT / 退出码", "argv + stdout"),
        ("守门", "查引用、复算、判支撑", "不改答案、不放水", "退回 / 转人工 / 拒答", "三盏灯 + 结论"),
    ]
    table(s, ML, 2.16, CW,
          ["谁", "能做什么", "不能做什么", "出错时", "日志里留什么"],
          [2.55, 3.25, 2.85, 2.05, 1.90],
          data, size=8.6, head_size=7.8, row_h=0.74)

    # 底部：一句话总结每条边界
    y = 5.66
    tx(s, ML, y, CW, 0.28, "边界的作用：出了问题，能立刻定位到「哪一层没做到」；而不是第一反应「模型又胡说」。",
       size=9.4, color=TX2)
    keyline(s, 6.44, "模型不是唯一的嫌疑人；在好的链路里，它甚至不是第一个被怀疑的。", color=LIME, size=12)
    notes(s, """【讲法】这一页是把第 14 页的"说/做/判"落成表格，多加了一列"日志"。
【提问】如果答复里数字对不上，先查哪一层？——守门（复算灯）→ 事实（工具返回）→ 调用卡（参数）→ SKILL（流程）。
【真实经验】多数"AI 胡说"的现场，最后追到的是：参数传错学期、SKILL 选错、原文没取到。真正"模型编"的比例没那么高。
【过渡】有了四个边界，就可以跑一遍完整链路了。""")
    return s


# ---------------------------------------------------------------- P22 实操三
def p22(prs):
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    page(s, "03 / 通道", LESSON2, 22, active=4)
    title(s, "动手：看工具是怎么被「发现」的", "不打开界面，只在终端里问一次：你这儿有哪些工具？")

    src = """
# ① 直接问一个服务：它有哪些工具
$ cd AI学生服务台-绿色版
$ runtime\\python\\python.exe labs\\mcp_tools_server.py --service academic --self-test
> {"service":"academic","tools":["student.get","major_change.get",
>   "credits.get","aid.list"]}

# ② 用一行 JSON-RPC 调一次（不经过界面）
$ echo {"jsonrpc":"2.0","id":1,"method":"tools/list","params":{}} ^
    | runtime\\python\\python.exe labs\\mcp_tools_server.py --service policy
> {"result":{"tools":[{"name":"policy.get",...},{"name":"clause.get",...}]}}

# ③ 在工作台里看同一份清单
$ GET http://127.0.0.1:8770/api/tools
> mcp: academic 4 个 / policy 3 个 / rag 1 个；cli: 3 条
"""
    code_src(s, ML, 2.10, 8.05, 4.06, src, title_text="终端 · 工具发现", size=8.0, lh=0.212)

    rx = 9.06
    rw = W - MR - rx
    card(s, rx, 2.10, rw, 3.72, fill=PANEL_2, line=LINE)
    tx(s, rx + 0.22, 2.24, rw - 0.4, 0.22, "这次演示的工具账", size=7.8, color=LIME, spc=90)
    stats = [("9", "个工具", "MCP 4 + CLI 3 + RAG 2", LIME, "call"),
             ("3", "个 MCP 服务", "academic / policy / rag", TEAL, "plug"),
             ("3", "条 CLI 命令", "校历、检索定位、重建索引", RUST, "terminal"),
             ("8", "条 SKILL", "每条只管一件事", TX, "skill")]
    yy = 2.56
    for i, (v, k, sub, c, ic) in enumerate(stats):
        if i:
            hline(s, rx + 0.22, yy - 0.08, rw - 0.44, LINE_SOFT, 0.5)
        tx(s, rx + 0.22, yy - 0.02, 0.62, 0.40, v, size=24, color=c, bold=True, font=LAT)
        tx(s, rx + 0.86, yy + 0.00, 1.85, 0.26, k, size=9.2, color=TX)
        tx(s, rx + 0.86, yy + 0.26, 1.95, 0.24, sub, size=7.2, color=TX3)
        icon(s, rx + rw - 0.54, yy + 0.04, 0.32, ic, c, chip=True)
        yy += 0.78

    tx(s, rx, 5.98, rw, 0.26, "清单由服务端返回，界面不写死。", size=7.6, color=TX4)

    keyline(s, 6.54, "工具不是写死在界面里的：界面问服务端要，服务端按协议答。", color=TEAL, size=12.5)
    notes(s, """【动手 6 分钟】让学生把三条命令都跑一遍，重点是第 ② 条：没有界面，只有一个 JSON-RPC 请求和响应。
【讲法】"发现"是 MCP 最容易被忽略、却最值钱的一条：换一个学校、换一套工具，Agent 不用改。
【常见问题】--self-test 会不会加载模型？不会，只列工具；加载模型要等到真的调 doc.search。
【收尾】第一课时到这里结束：入口、剧本、表达、通道四件事都齐了。第二课时跑完整链路，再验收。""")
    return s
