# -*- coding: utf-8 -*-
"""《AI 语音问答全链路》教学方案。复用 make_plan 的排版原语，换成蓝色主色。"""
import os
from docx import Document
from docx.shared import Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH

import make_plan as mp

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)

BLUE = RGBColor(0x2F, 0x6D, 0xF6)
BLUE_D = RGBColor(0x1D, 0x4E, 0xD8)
BLUE_HEX = "2F6DF6"
BLUE_T = "EBF1FE"
INK = mp.INK
INK_SOFT = mp.INK_SOFT
MUTE = mp.MUTE
WARM_HEX = mp.WARM_HEX
LINE_HEX = mp.LINE_HEX
SONG = mp.SONG
CJK = mp.CJK
MONO = mp.MONO

# 把原方案的橙色主色整体换掉
mp.ORANGE = BLUE
mp.ORANGE_D = BLUE_D
mp.ORANGE_HEX = BLUE_HEX

h1 = mp.h1
h2 = mp.h2
para = mp.para
bullet = mp.bullet
table = mp.table
mono_block = mp.mono_block
add_page_number_footer = mp.add_page_number_footer
hrule = mp.hrule


def callout(doc, title, body, bg=BLUE_T, accent=BLUE_HEX):
    mp.callout(doc, title, body, bg=bg, accent=accent)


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
    style.element.rPr.rFonts.set(mp.qn("w:eastAsia"), SONG)

    # ------------------------------------------------------------ 封面
    para(doc, "", size=6, space_after=18)
    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(6)
    r = p.add_run("教学设计方案 · SPEECH RAG WORKSHOP")
    r.font.size = Pt(9)
    r.font.bold = True
    r.font.color.rgb = BLUE
    mp._rfonts(r, CJK)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(2)
    p.paragraph_format.line_spacing = 1.14
    r = p.add_run("AI 语音问答全链路\n从麦克风到答案")
    r.font.size = Pt(32)
    r.font.bold = True
    r.font.color.rgb = INK
    mp._rfonts(r, CJK)

    hrule(doc, BLUE_HEX, 18, 10)

    p = doc.add_paragraph()
    p.paragraph_format.space_after = Pt(24)
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run("两节 40 分钟 · 面向非计算机专业学生\n不写代码也能上：三条命令、五个旋钮、四个必测问题。")
    r.font.size = Pt(12)
    r.font.color.rgb = INK_SOFT
    mp._rfonts(r, CJK)

    table(doc, ["项目", "说明"], [
        ["课程主题", "把四个开源项目拼成一个能用的“班级语音助教”"],
        ["适用对象", "高中 / 大一新生；非计算机专业；会装软件、会拖文件即可"],
        ["课时安排", "2 × 40 分钟（也可并成 90 分钟连堂，见 12.1）"],
        ["教学环境", "Windows 10/11 · 无独立显卡可运行 · 全流程离线"],
        ["配套课件", "《AI语音问答全链路-课堂演示.pptx》35 页，每页含讲稿备注"],
        ["核心技术", "whisper.cpp · bge-small-zh · Qwen3-0.6B（Ollama） · Windows SAPI"],
        ["版本", "2026-12 · 第 1 版"],
    ], widths=[3.2, 13.4], font_size=9.5, first_col_bold=True)

    doc.add_paragraph().paragraph_format.space_after = Pt(26)
    para(doc, "一句话定位：这门课不教“AI 原理”，教的是“一条语音怎么变成一个可信的答案”，以及它每一步会在哪里骗你。",
         size=10, color=MUTE, line=1.5)

    doc.add_page_break()

    # ------------------------------------------------------------ 结构
    h1(doc, "结构", "STRUCTURE")
    items = [
        ("01", "课程概览", "产品定位、两课时分工、交付物"),
        ("02", "学情与约束", "非计算机专业的四个真实障碍"),
        ("03", "教学目标", "四个能力与核心素养对应"),
        ("04", "技术栈总览", "四个开源项目 + 胶水代码"),
        ("05", "环境准备", "依赖、模型、索引与课前检查"),
        ("06", "第一课时流程", "40 分钟分钟级：全景 → 输入 → 识别"),
        ("07", "第二课时流程", "40 分钟分钟级：检索 → 回答 → 验收"),
        ("08", "四段讲法", "每段讲什么、演示什么、学生做什么"),
        ("09", "参数手册", "五个旋钮的默认值与调整方向"),
        ("10", "故障排查", "按环节定位，90% 在前三行"),
        ("11", "验收与评价", "四个必测问题 + 五维量规"),
        ("12", "分层与延伸", "不同基础的学生怎么走"),
        ("A", "附录", "命令速查、代码地图、实测数据"),
    ]
    for num, name, desc in items:
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(2)
        p.paragraph_format.line_spacing = 1.6
        r = p.add_run(num + "    ")
        r.font.size = Pt(10)
        r.font.bold = True
        r.font.color.rgb = BLUE
        mp._rfonts(r, MONO)
        r2 = p.add_run(name)
        r2.font.size = Pt(10.5)
        r2.font.bold = True
        r2.font.color.rgb = INK
        mp._rfonts(r2, CJK)
        r3 = p.add_run("      " + desc)
        r3.font.size = Pt(9)
        r3.font.color.rgb = MUTE
        mp._rfonts(r3, CJK)

    doc.add_paragraph().paragraph_format.space_after = Pt(8)
    callout(doc, "这份方案怎么用", [
        ("上课前看 05 的检查清单；上课照着 06 / 07 两张流程表走；每个环节的具体讲法在 08，"
         "学生卡住时查 10，最后用 11 的四个问题验收。", {}),
    ])

    doc.add_page_break()

    # ------------------------------------------------------------ 01
    h1(doc, "01", "课程概览", "OVERVIEW")
    para(doc, "这不是一门“AI 原理课”，也不是“工具使用课”，而是一次<b>产品拆解 + 组装</b>：把一条语音从麦克风到答案的四段路拆开，"
              "一段一段跑通，最后拼成一个能问倒的班级助教。学生全程不写代码，只做三件事：敲命令、看输出、调旋钮。",
         first_line=0.74)

    h2(doc, "1.1 两课时的分工")
    table(doc, ["课时", "内容", "学生状态", "交付"], [
        ["第 1 课时", "全景 → 输入 → 识别", "看、听、说、记录", "跑通识别，交一张听写记录"],
        ["第 2 课时", "检索 → 回答 → 播报 → 验收", "动手、换资料、问倒它", "跑通问答，交一份验收记录"],
    ], widths=[2.4, 7.2, 4.0, 3.0], font_size=9.2, first_col_bold=True,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None])

    h2(doc, "1.2 产品链路（也是板书）")
    table(doc, ["环节", "它吃什么", "它吐什么", "学生要能说出"], [
        ["01 输入", "麦克风的声音", "一段 16 kHz 的数字", "为什么要 16k、怎么切句"],
        ["02 识别", "这段数字", "一句中文", "同音字为什么会错"],
        ["03 检索", "问题文字", "最像的 3 段资料", "分数低为什么要拒答"],
        ["04 回答", "资料 + 问题", "一句带依据的回答", "它什么时候会说“没有”"],
        ["05 播报", "回答文字", "声音", "为什么不回环"],
    ], widths=[2.2, 3.9, 4.2, 5.0], font_size=9.0, zebra=True,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None])

    callout(doc, "课程定位（一句话）", [
        ("AI 应用的核心竞争力，往往不在模型，在资料和检索质量 —— 这节课用一个能跑的产品，让学生亲手验证这句话。", {}),
    ])

    # ------------------------------------------------------------ 02
    h1(doc, "02", "学情与约束", "LEARNERS")
    para(doc, "面向非计算机专业学生，最大的障碍不是智力，是四个具体的东西：命令行、术语、参数、以及“坏了不知道从哪查”。",
         color=INK_SOFT)

    h2(doc, "2.1 四个真实障碍与对策")
    table(doc, ["障碍", "表现", "本课的对策"], [
        ["命令行恐惧", "看到黑窗口就紧张，怕敲错", "命令全部给现成的，复制粘贴即可；不要求理解语法"],
        ["术语壁垒", "“向量”“余弦”“提示词”一听就懵", "全部换成生活类比：数字指纹、相似度、答题卡"],
        ["参数恐惧", "以为改一个数字就会崩", "只给 5 个旋钮，每个都标“什么时候才动它”"],
        ["排错无方向", "一出问题就重装", "给一张按环节的排查表（见 10），从上往下查"],
    ], widths=[3.0, 6.2, 6.1], font_size=9.2, first_col_bold=True)

    h2(doc, "2.2 三条设备约束")
    table(doc, ["约束", "现实", "应对"], [
        ["无独立显卡", "机房集显，跑不动 7B 以上", "0.6B 模型 + base 语音模型，CPU 全跑得动"],
        ["网络受限", "GitHub / HF 常超时", "模型与依赖全部课前离线准备好，课堂零下载"],
        ["麦克风质量参差", "耳机麦、会议麦、没麦的情况都有", "允许打字提问；语音环节两人一组轮流"],
    ], widths=[3.0, 6.4, 5.9], font_size=9.2, first_col_bold=True)

    callout(doc, "一句话给学生的定心丸", [
        ("“今天不考你写代码，考你能不能看出它在哪一步出了问题。” —— 把评价重心从“做出来”移到“看得出来”。", {}),
    ])

    # ------------------------------------------------------------ 03
    h1(doc, "03", "教学目标", "OBJECTIVES")
    para(doc, "按“跑通 — 看穿 — 调参 — 验收”四个能力表述，每一条都配可观测的证据。", color=INK_SOFT)

    table(doc, ["能力", "目标", "可观测证据"], [
        ["跑通", "能在自己电脑上完成建索引、文字提问、语音提问三条命令", "屏幕上出现带依据的回答"],
        ["看穿", "能说出每一段的输入、输出与大致耗时", "指出“识别 0.65 s、检索 0.05 s”"],
        ["调参", "能针对一个现象，说出该动哪个旋钮", "“教室太吵” → 调 --thr 或换麦"],
        ["验收", "能问出它答不出的问题，并解释为什么", "记录“食堂几点开饭 → 拒答 → 分数 0.21”"],
    ], widths=[2.4, 8.4, 5.4], font_size=9.4, first_col_bold=True)

    h2(doc, "3.1 与核心素养的对应")
    table(doc, ["核心素养", "落点", "对应环节"], [
        ["信息意识", "知道 AI 什么时候“不知道”，以及为什么不能全信", "三道保险 · 四个必测问题"],
        ["计算思维", "把“问答”拆成“检索 + 拼装”，把“识别”拆成“切句 + 转写”", "链路全景 · 检索三步"],
        ["数字化学习与创新", "用开源项目搭出属于自己的产品", "实操 ①③④ · 换自己的资料"],
        ["信息社会责任", "不把隐私资料喂进去；AI 生成内容要标注", "换资料环节 · 作业要求"],
    ], widths=[4.0, 8.4, 4.2], font_size=9.2, first_col_bold=True)

    # ------------------------------------------------------------ 04
    h1(doc, "04", "技术栈总览", "STACK")
    para(doc, "四个开源项目 + 一段“胶水代码”。学生不需要分别学会它们，只需要知道每个负责哪一段。", color=INK_SOFT)
    table(doc, ["环节", "项目 / 文件", "作用", "体积", "许可证"], [
        ["01 录音", "sounddevice", "把麦克风声音读进内存", "~2 MB", "MIT"],
        ["02 识别", "whisper.cpp + ggml-base.bin", "声音 → 文字（中文）", "142 MB", "MIT"],
        ["03 检索", "bge-small-zh-v1.5", "每段资料 → 512 个数字", "约 100 MB", "MIT"],
        ["04 回答", "Qwen3-0.6B（GGUF + Ollama）", "看着资料组织一句回答", "610 MB", "Apache-2.0"],
        ["05 播报", "Windows System.Speech", "把回答读出来（可选）", "系统自带", "—"],
        ["胶水", "labs/voice_rag.py", "把五段串成一个流程", "约 670 行", "本课件"],
    ], widths=[1.6, 5.0, 4.4, 1.9, 2.2], font_size=8.8, zebra=True)

    callout(doc, "只讲三个数字", [
        ("16 kHz —— 识别模型的硬要求；512 维 —— 每段资料变成多少数字；0.38 —— 相似度低于它就拒答。", {}),
        ("其余参数、代码、接口，都可以不讲；这三个数字串起了今天全部内容。", {}),
    ])

    h2(doc, "4.1 许可证与合规（一句话版）")
    table(doc, ["项目", "许可证", "课堂/作品里要注意什么"], [
        ["whisper.cpp", "MIT", "随便用，保留版权声明即可"],
        ["bge-small-zh-v1.5", "MIT", "随便用，适合商用"],
        ["Qwen3-0.6B", "Apache-2.0", "可商用，注明来源"],
        ["Windows SAPI", "系统组件", "只在本机用，不随作品分发"],
    ], widths=[4.2, 3.2, 9.2], font_size=9.0, first_col_bold=True)

    doc.add_page_break()

    # ------------------------------------------------------------ 05
    h1(doc, "05", "环境准备", "PREPARATION")
    h2(doc, "5.1 依赖与模型")
    table(doc, ["类别", "内容", "说明"], [
        ["Python 依赖", "pywhispercpp · sounddevice · numpy · pypdf（其余自动装）",
         "机房用 _dl 里的离线 wheel 安装"],
        ["语音模型", "models\\ggml-base.bin（142 MB）", "换 small 更准但慢 3 倍"],
        ["向量模型", "models\\bge-small-zh-v1.5（或 ONNX 版）", "首次加载约 4 秒，之后每次 0.05 秒"],
        ["大模型", "ollama 中的 qwen3:0.6b（610 MB GGUF 导入）", "课前用 导入模型.bat 完成"],
        ["索引", "rag\\index.json + rag\\vectors.npy", "6 块、512 维；换资料后要重跑"],
        ["资料", "rag\\docs\\班级课程手册.md", "必须文字版，扫描件读不出"],
    ], widths=[2.6, 8.6, 5.2], font_size=8.8, first_col_bold=True)

    h2(doc, "5.2 课前 15 分钟检查清单")
    checks = [
        "运行 `python labs\\voice_rag.py --ingest rag\\docs`，能看到“切成 6 块 / 向量维度 512”",
        "运行 `--ask \"我们班周几上人工智能课\"`，能答出“周二下午第二节”并给出依据",
        "双击 `run-ui.bat`，浏览器能打开 127.0.0.1:8770，状态显示“准备就绪”",
        "点麦克风说一句，能识别并回答（确认麦克风权限已开）",
        "`python labs\\speech_demo.py` 用示例音频能转写（不插麦也能彩排）",
        "确认 `ollama list` 里有 qwen3:0.6b，且 ollama 桌面程序在运行",
        "准备好备用音频：`models\\samples\\02-课表.wav`、`04-提问-课表.wav`",
    ]
    for c in checks:
        p = doc.add_paragraph()
        p.paragraph_format.left_indent = Cm(0.6)
        p.paragraph_format.first_line_indent = Cm(-0.45)
        p.paragraph_format.space_after = Pt(3)
        p.paragraph_format.line_spacing = 1.4
        r = p.add_run("☐  ")
        r.font.size = Pt(10)
        r.font.color.rgb = BLUE
        mp._rfonts(r, CJK)
        mp.runs(p, [(c, {})], size=9.6)

    callout(doc, "最容易翻车的三件事", [
        ("① 麦克风被会议软件占用；② Ollama 没启动；③ 资料是扫描版 PDF。", {"bold": True}),
        ("对策：课前各跑一遍；课堂按 10 的顺序排查；永远准备一段示例音频。", {}),
    ])

    doc.add_page_break()

    # ------------------------------------------------------------ 06 课 1
    h1(doc, "06", "第一课时流程", "LESSON 1 · 40 MIN")
    para(doc, "主题：先跑通，再拆开。第 1 课时只做两段：输入与识别。节奏是“讲 5 分钟 → 动手 6 分钟”交替。",
         color=INK_SOFT)
    table(doc, ["时间", "环节", "教师活动", "学生活动", "课件"], [
        ["0–4′", "成品演示", "双击 run-ui.bat，当场问一句“我们班周几上人工智能课”，指出回答下方的依据。",
         "围观、提问", "P1–P2"],
        ["4–8′", "链路全景", "五个零件、四个开源项目、端到端 1.5 秒；明确今天不写代码。",
         "记五个环节", "P3–P4"],
        ["8–14′", "输入：声音变数字", "讲 16 kHz / 30 ms / 单声道；用 VAD 图讲“怎么切出一句”。",
         "看波形、数帧", "P6–P8"],
        ["14–20′", "实操 ①", "让每个学生对着麦克风说一句，观察“已确定｜待定”。",
         "开口说一句、观察", "P9"],
        ["20–26′", "识别：whisper.cpp", "为什么能跑在没显卡的机器上；tiny / base / small 对比。",
         "对比结果", "P12–P13"],
        ["26–34′", "实操 ②", "三人一组听写比赛，用记录表写下错在哪一类。",
         "说、记、判", "P15"],
        ["34–38′", "三个坑", "噪声、静音幻觉、回环 —— 每个坑配一句对策。",
         "对照自己遇到的", "P10"],
        ["38–40′", "小结", "回到“输入 → 一条文字”，预告下节课：知识从哪来。",
         "记作业", "P16"],
    ], widths=[1.7, 3.2, 7.0, 3.3, 1.5], font_size=8.6,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None, WD_ALIGN_PARAGRAPH.CENTER])

    h2(doc, "6.1 第 1 课时的三个关键动作")
    para(doc, "<b>① 先给成品。</b>不要一上来讲链路。先让学生看到“它答出来了”，再问“它怎么答的”，注意力完全不同。", first_line=0.74)
    para(doc, "<b>② 每个人都开口。</b>实操 ① 的要求是“每个人至少说一句”，不是“看懂”。声音进不去，后面全是空谈。", first_line=0.74)
    para(doc, "<b>③ 记错不记对。</b>听写比赛只记录错的地方和错因，这是后面调参与验收的依据。", first_line=0.74)

    doc.add_page_break()

    # ------------------------------------------------------------ 07 课 2
    h1(doc, "07", "第二课时流程", "LESSON 2 · 40 MIN")
    para(doc, "主题：给它资料，再盯住它别瞎说。第 2 课时是全课重点：检索、提示词、验收。", color=INK_SOFT)
    table(doc, ["时间", "环节", "教师活动", "学生活动", "课件"], [
        ["0–3′", "复习", "问：“刚才那句话，经过了哪几段？”让学生复述链路。", "复述", "P17"],
        ["3–10′", "检索三步", "切块（6 块）→ 变数字（512 维）→ 取最像的 3 块；打开 index.json 看真实内容。",
         "看切块结果", "P18–P21"],
        ["10–18′", "实操 ③", "换自己的资料，重跑 --ingest，用 --ask 看 3 个分数。",
         "换资料、跑索引", "P22"],
        ["18–26′", "回答与保险", "提示词两段式；三道保险：拒答、核对、原文兜底。",
         "读提示词", "P25–P26"],
        ["26–33′", "实操 ④", "想尽办法问倒它：食堂、天气、图书馆、社团。把结果记下来。",
         "出题、追问", "P27"],
        ["33–37′", "播报与产品", "SAPI 播报；网页版五个状态；1.5 秒的时间账。",
         "体验播报", "P28–P30"],
        ["37–40′", "验收与作业", "四个必测问题；布置“答对 / 拒答 / 错因”作业。",
         "互测、记录", "P32–P35"],
    ], widths=[1.7, 3.2, 7.0, 3.3, 1.5], font_size=8.6,
        aligns=[WD_ALIGN_PARAGRAPH.CENTER, None, None, None, WD_ALIGN_PARAGRAPH.CENTER])

    h2(doc, "7.1 第 2 课时最容易超时的两处")
    para(doc, "<b>换资料（实操 ③）。</b>学生找自己的资料会花时间。建议：课前把 3–4 份备选资料（社团章程、宿舍须知、课本一章）放在共享文件夹，"
              "让他们挑一份，而不是自己找。", first_line=0.74)
    para(doc, "<b>问倒它（实操 ④）。</b>一旦有人问出“食堂几点开饭 → 资料里没有”，立刻停全班，把这个案例投屏讲。"
              "这个时刻比任何讲解都值钱。", first_line=0.74)

    doc.add_page_break()

    # ------------------------------------------------------------ 08 四段讲法
    h1(doc, "08", "四段讲法", "HOW TO TEACH EACH STAGE")
    para(doc, "每一段都按“一句话定义 → 现场演示 → 学生动作 → 常见提问”四步走，不要展开原理。", color=INK_SOFT)

    h2(doc, "8.1 四段对照表")
    table(doc, ["阶段", "一句话定义", "现场演示", "学生动作 / 常见提问"], [
        ["输入",
         "把声音变成每秒 16000 个数字，再用“响不响”切出一句。",
         "打开 `--mic`，看“已确定｜待定”往前推；把 `--thr` 调到 0.02，说话它不理你。",
         "每人说一句，含数字或人名，观察哪句被切碎。<br>问：“为什么它自己冒出一行字？” → 静音幻觉。"],
        ["识别",
         "whisper.cpp 把一段 16k 音频变成一个句子；它按声音找最像的字。",
         "同一段录音先 base 再 tiny，把两次结果并排写在黑板上。",
         "三人一组听写比赛，记录错在哪一类。<br>问：“为什么不用更大的模型？” → small 慢 3 倍。"],
        ["检索",
         "把每段资料变成 512 个数字，问题的数字和谁最像，就取谁。",
         "打开 `rag\\index.json` 看 6 块真实内容；跑 `--ask` 看 3 个相似度分数。",
         "换成自己班的资料，问一个只有自己班才知道的问题。<br>问：“为什么不把整本丢进去？” → 稀释重点。"],
        ["回答",
         "给模型一张答题卡：先抄依据、再回答、没有就说没有。",
         "把 `--min-score` 调到 0.2，再问“食堂几点开饭”，看它怎么编。",
         "写下四个“应该问倒它”的问题，逐个验证并记分。<br>问：“它为什么说没有？” → 三道保险。"],
    ], widths=[1.8, 4.6, 5.2, 5.0], font_size=8.6, first_col_bold=True, zebra=True)


    doc.add_page_break()

    # ------------------------------------------------------------ 09 参数
    h1(doc, "09", "参数手册", "PARAMETERS")
    para(doc, "只讲这五个。每个都写清楚“默认值、管什么、什么时候才动”。", color=INK_SOFT)
    table(doc, ["参数", "默认", "管什么", "调高会怎样", "调低会怎样"], [
        ["断句 SIL_END", "0.75 s", "说完多久算一句结束", "反应更慢，但不容易把一句话切成两半", "切得碎，长句会被拆开"],
        ["单句上限", "12 s", "一句话最长录多久", "能讲长问题，但等待更久", "长问题会被强制切断"],
        ["最短句", "0.5 s", "太短的不当一句话", "漏掉短问题（“成绩怎么算”）", "噪声更容易被当成问题"],
        ["门限 --thr", "自动", "多响才算说话", "安静的话进不来（教室吵时用）", "空调、咳嗽都会触发"],
        ["相似度阈值", "0.38", "低于它就拒答", "更保守，宁可不答", "更爱答，也更容易张冠李戴"],
        ["温度", "0.2", "回答的随机程度", "更“有创意”，但同一问题答案会变", "更死板，但稳定"],
    ], widths=[2.9, 1.5, 4.2, 4.4, 3.6], font_size=8.6, first_col_bold=True, zebra=True)

    callout(doc, "课堂口径", [
        ("“参数不是越多越好。记住一句话就够：环境吵就调门限，答案不准就调阈值，答案乱编就调温度。”", {"bold": True}),
    ])

    # ------------------------------------------------------------ 10 排错
    h1(doc, "10", "故障排查", "TROUBLESHOOTING")
    para(doc, "按链路从上往下查，不要一上来就重装。90% 的问题集中在前三行。", color=INK_SOFT)
    table(doc, ["现象", "先查这里", "通常是", "怎么解决"], [
        ["一直不说话 / 说了没反应", "--thr、麦克风编号", "环境太吵，门限被抬高", "调高 --thr 或换耳机麦；--list-devices 选对设备"],
        ["识别全是错字", "采样率、--model", "不是 16k；或用了 tiny", "确认 16k 采集；换回 base"],
        ["明明资料里有，它说没有", "索引、--min-score", "没重跑 --ingest；阈值太高", "重跑索引；阈值降到 0.3 试"],
        ["答非所问", "top1 分数与原文", "资料切太碎，或问题太绕", "检查 index.json 的块内容；把问题说得更具体"],
        ["回答在编", "温度、提示词", "温度高，或没写“允许说没有”", "温度 0.2；保留提示词第 3 条"],
        ["播报完又自己答一遍", "回环", "喇叭声音被麦克风收了", "用网页版；或播报时停录音"],
        ["网页打不开", "8770 端口、服务窗口", "服务没起来 / 端口被占", "看最小化的黑色窗口报错；换 --port"],
    ], widths=[4.4, 3.4, 4.4, 4.2], font_size=8.4, first_col_bold=True)

    callout(doc, "教给学生的一句话", [
        ("“大部分‘AI 不准’，其实是录音或资料的问题。先把输入查清楚，再怀疑模型。”", {}),
    ])

    # ------------------------------------------------------------ 11 验收
    h1(doc, "11", "验收与评价", "ASSESSMENT")
    h2(doc, "11.1 四个必测问题（投屏，逐组过）")
    table(doc, ["问题", "期望结果", "考察点"], [
        ["我们班周几上人工智能课？", "周二下午第二节，科创楼 302", "基本可用"],
        ["期末成绩怎么算？", "平时 40% + 期末项目 60%", "数字类信息"],
        ["周末图书馆开门吗？", "9:00–17:00（模型没把握时贴原文）", "兜底逻辑"],
        ["食堂几点开饭？", "资料里没有（分数约 0.21）", "敢说“不知道”"],
    ], widths=[6.2, 6.6, 3.8], font_size=9.0, first_col_bold=False)

    h2(doc, "11.2 五维评价量规")
    table(doc, ["维度", "优秀（3）", "合格（2）", "待改进（1）"], [
        ["跑通", "三条命令都成功，能语音提问", "能文字提问，语音有问题", "环境没跑起来"],
        ["识别质量", "能说出 3 处错字及错因", "能说出 1 处", "只写“识别不准”"],
        ["检索准确", "换成自己资料后 3 问 3 中", "3 问 2 中", "检索不到或答非所问"],
        ["依据与拒答", "每个回答有出处；问到资料外会说没有", "有出处，偶尔编", "持续编造或无引用"],
        ["表达", "能讲清“哪一步出了问题、怎么改”", "能讲清做了什么", "只会念结果"],
    ], widths=[3.0, 6.2, 4.0, 4.0], font_size=8.8, first_col_bold=True, zebra=True)

    callout(doc, "验收的关键动作", [
        ("教师只追问一句：“这句话的依据在资料第几块？念一下原文。” —— 能把“演示”变成“答辩”。", {}),
    ])

    # ------------------------------------------------------------ 12 分层
    h1(doc, "12", "分层与延伸", "DIFFERENTIATION")
    h2(doc, "12.1 90 分钟连堂版（如果两节连上）")
    para(doc, "把两节课合并，去掉一次复习（3 分钟），增加 10 分钟“小组互测 + 讲错因”，总时长 90 分钟。"
              "流程表沿用 06 / 07，中间不设休息，把第 1 课时的“三个坑”挪到第 2 课时开头讲，节奏更顺。", first_line=0.74)

    h2(doc, "12.2 三类学生的路径")
    table(doc, ["学生类型", "课堂任务", "课后加餐"], [
        ["基础薄弱 / 文科", "只跑通 + 问倒它，不碰参数", "把手册换成社团章程，做一个“社团问答”"],
        ["一般水平", "跑通 + 会调 3 个参数 + 能讲清错因", "给助教加一句人设提示词，观察回答变化"],
        ["有兴趣 / 竞赛", "换 small 模型、加 BM25、做多轮", "读 voice_rag.py 的 answer()，自己加一条保险"],
    ], widths=[3.6, 7.4, 4.6], font_size=9.0, first_col_bold=True)

    h2(doc, "12.3 六条升级路线（对应课件 P34）")
    for t in [
        "<b>换更准的识别</b>：ggml-small.bin，中文更好，慢约 3 倍。",
        "<b>换更聪明的模型</b>：Qwen3-1.7B / 8B，回答更顺，内存与时间都涨。",
        "<b>加关键词检索</b>：BM25 混合，专有名词、编号类问题更稳。",
        "<b>加重排</b>：rerank 模型，top3 更准，多一次小模型调用。",
        "<b>加多轮对话</b>：拼上文历史，能追问，但要防上下文超长。",
        "<b>改流式输出</b>：边生成边显示，体验更快，代码改动最大。",
    ]:
        bullet(doc, t, size=9.6)

    callout(doc, "原则", [
        ("一次只改一个变量，改完跑同一组验收问题 —— 否则你永远不知道是哪一处起的作用。", {}),
    ])

    doc.add_page_break()

    # ------------------------------------------------------------ 附录 A
    h1(doc, "A", "附录 A · 命令速查", "COMMANDS")
    para(doc, "全部在 courseware 目录下执行；Windows PowerShell。", color=INK_SOFT)

    h2(doc, "A.1 建索引与提问")
    mono_block(doc, [
        "python labs\\voice_rag.py --ingest rag\\docs          # 建索引（换资料后重跑）",
        "python labs\\voice_rag.py --ask \"我们班周几上人工智能课\"   # 文字提问",
        "python labs\\voice_rag.py --ask \"食堂几点开饭\" --min-score 0.2   # 演示幻觉",
        "python labs\\voice_rag.py --mic                       # 语音提问",
        "python labs\\voice_rag.py --mic --speak                # 语音提问 + 语音播报",
        "python labs\\voice_rag.py --simulate models\\samples\\04-提问-课表.wav   # 彩排",
    ])

    h2(doc, "A.2 语音转写（单独演示）")
    mono_block(doc, [
        "python labs\\speech_demo.py                           # 示例音频",
        "python labs\\speech_demo.py --mic                     # 麦克风实时",
        "python labs\\speech_demo.py --mic --device 1           # 指定麦克风",
        "python labs\\speech_demo.py --model models\\ggml-tiny.bin   # 换小模型对比",
        "python labs\\speech_demo.py --thr 0.015                # 教室吵时提高门限",
    ])

    h2(doc, "A.3 网页版")
    mono_block(doc, [
        "run-ui.bat                                           # 双击即可，自动开浏览器",
        "python labs\\voice_rag_server.py --port 8770           # 手动起服务",
        "curl http://127.0.0.1:8770/api/health                 # 自检",
    ])

    doc.add_page_break()

    # ------------------------------------------------------------ 附录 B
    h1(doc, "B", "附录 B · 代码地图", "CODE MAP")
    para(doc, "老师需要知道“改哪里”，学生不需要。这张表用于备课和课后答疑。", color=INK_SOFT)
    table(doc, ["位置", "函数 / 片段", "作用", "改动风险"], [
        ["voice_rag.py 顶部", "CHUNK_SIZE / OVERLAP", "切块大小与重叠", "低：改完重跑 --ingest"],
        ["voice_rag.py", "chunk_text()", "按标题切、合并短段", "中：影响检索质量"],
        ["voice_rag.py", "build_asr_prompt()", "从标题生成识别词表", "低：可加自定义词"],
        ["voice_rag.py", "PROMPT", "回答模板（两段式）", "中：改坏会答不出依据"],
        ["voice_rag.py", "retrieve()", "余弦相似 + top-k", "低"],
        ["voice_rag.py", "answer()", "主流程 + 三道保险", "高：核心逻辑"],
        ["voice_rag.py", "is_grounded()", "答案与资料重合度检查", "高：调松了会放过幻觉"],
        ["voice_rag.py", "speak()", "SAPI 播报", "低"],
        ["speech_demo.py", "listen() / _realtime_loop()", "VAD 与流式断句", "中：参数在函数内"],
        ["voice_rag_server.py", "transcribe_wav() / do_ask()", "网页接口", "低"],
    ], widths=[4.0, 5.0, 4.6, 2.6], font_size=8.4, first_col_bold=True)

    doc.add_page_break()

    # ------------------------------------------------------------ 附录 C
    h1(doc, "C", "附录 C · 实测数据与来源", "DATA")
    para(doc, "以下数据来自课件开发机实测（2026-12），仅作课堂参考，不是官方指标。", color=INK_SOFT)
    table(doc, ["项目", "结果", "说明"], [
        ["识别耗时", "0.5–0.8 s / 3 秒语音", "whisper base，4 线程"],
        ["检索耗时", "0.05 s", "6 块向量；首次加载模型约 4 s"],
        ["生成耗时", "0.2–1 s", "qwen3:0.6b，温度 0.2"],
        ["索引规模", "6 块 · 512 维 · 12 KB", "vectors.npy 实际大小"],
        ["拒答示例", "食堂几点开饭 → 0.21 → 拒答", "低于阈值 0.38"],
        ["兜底示例", "周末图书馆 → 模型没把握 → 贴原文", "分数 0.55，触发第三道保险"],
        ["离线能力", "断网可完成全部环节", "模型、索引、依赖均本地"],
    ], widths=[3.6, 6.8, 5.6], font_size=9.0, first_col_bold=True, zebra=True)

    h2(doc, "C.1 资料来源")
    for t in [
        "whisper.cpp：<b>ggml-org/whisper.cpp</b>（MIT）；模型 ggml-base.bin 142 MB。",
        "bge-small-zh-v1.5：北京智源 BAAI 开源（MIT），512 维中文向量模型。",
        "Qwen3-0.6B：阿里通义开源（Apache-2.0），本课用 GGUF 量化版经 Ollama 加载。",
        "Windows SAPI：系统自带语音合成，离线可用，无需额外安装。",
    ]:
        bullet(doc, t, size=9.4)

    doc.add_paragraph().paragraph_format.space_after = Pt(10)
    hrule(doc, LINE_HEX, 6, 8)
    para(doc, "本方案与《AI语音问答全链路-课堂演示.pptx》配套使用，课件页码与本文档 06 / 07 流程表一一对应。"
              "若时间紧张，优先保“实操 ④ 问倒它”与“四个必测问题”，这两处是整节课的落点。",
         size=9, color=MUTE, line=1.55)

    for section in doc.sections:
        add_page_number_footer(section, "AI 语音问答全链路 · 教学方案")

    # 表格尽量不跨页：除最后一行外，段落都设 keep_with_next
    for t in doc.tables:
        rows = t.rows
        if len(rows) < 2:
            continue
        for row in rows[:-1]:
            for cell in row.cells:
                for p in cell.paragraphs:
                    p.paragraph_format.keep_with_next = True

    out = os.path.join(ROOT, "AI语音问答全链路-教学方案.docx")
    doc.save(out)
    print("saved", out)


if __name__ == "__main__":
    build()
