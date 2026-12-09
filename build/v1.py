# -*- coding: utf-8 -*-
"""语音问答全链路 · P1–P17"""
import os
from PIL import Image
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import theme as T
import theme2 as U
import parts2 as P

LAB = "AI 语音问答全链路 · 第 1 课时"
ASSETS = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets")
ASSETS2 = os.path.join(os.path.dirname(os.path.abspath(__file__)), "assets2")


def _img(path):
    with Image.open(path) as im:
        return im.size[0] / im.size[1]


def build(prs):
    # ------------------------------------------------------------ 01 封面
    s = U.cover(
        prs,
        "一个听得懂你说话、还会指出处的班级助教",
        "一条语音的\n四秒旅程",
        "麦克风 → 语音识别 → 检索资料 → 大模型回答。\n四段路、四个开源项目，今天全部在你自己的电脑上跑起来。",
        [("4 段", "链路拆开看"), ("0 行", "要写的代码"), ("全离线", "不联网也能用")],
        shot=os.path.join(ASSETS2, "ui_banner.png"),
    )
    T.notes(s, """【开场 30 秒，先给结果】直接演示网页版：点麦克风，问一句“我们班周几上人工智能课”，让它当场答出来，并指给你看出处在哪。

然后说：“刚才那 4 秒里发生了什么？我们把它拆成四段，一段一段装回自己电脑上。”

【纪律】今天不写代码，只敲三条命令、看四个输出、调五个旋钮。""")

    # ------------------------------------------------------------ 02 全景
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, None, "全景 · 一条链路五个零件", LAB, 2, chip_override=(0, "课程地图"))
    U.title_block(s, "先看它跑一遍：一句话怎么变成答案",
                  "链路一共五段，其中四段今天要在你的电脑上跑起来。端到端约 1.5 秒，全程不联网。")
    P.pipeline(s, U.ML, 2.58, U.CW, h=1.55, times=["0.0 s", "0.7 s", "0.75 s", "1.5 s", "异步"])

    stats = [("1.5 s", "说完到出答案", "识别 + 检索 + 生成"),
             ("0 次", "联网请求", "模型、向量、资料都在本地"),
             ("2 处", "会明确说“不知道”", "检索分数低 / 答案没有依据")]
    for i, (v, k, d) in enumerate(stats):
        bx = U.ML + i * 3.90
        U.tx(s, bx, 4.62, 3.5, 0.52, v, size=26, color=U.BLUE, bold=True, font=U.LAT)
        U.tx(s, bx, 5.14, 3.55, 0.26, k, size=10.5, color=U.INK, bold=True)
        U.tx(s, bx, 5.42, 3.55, 0.26, d, size=8.5, color=U.MUTE)
    U.tip_band(s, U.ML, 6.04, U.CW, "下面每一页只讲一段：它吃什么、吐什么、在哪一步最可能出错、哪个旋钮能救它。",
               color=U.BLUE, bg=U.BLUE_T)
    T.notes(s, """【目的】先建立“系统”视角，别一上来就讲模型。

指着图说：麦克风把声音变成数字，识别把数字变成文字，检索把文字变成资料片段，大模型把片段变成回答，播报再把文字变回声音。

【提问】“这五步里，哪一步最可能出错？”——先收几个答案，不评价，后面每段都会回答一次。""")

    # ------------------------------------------------------------ 03 今天做四件事
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 0, "课程目标", LAB, 3, chip_override=(0, "课程目标"))
    U.title_block(s, "今天你只做四件事", "不要求会写代码，要求会“看现象、找原因”。")
    U.rows(s, U.ML, 2.46, 7.4, [
        ("<b>跑通</b>：三条命令，让它在你的电脑上回答第一个问题", "建索引 → 文字提问 → 语音提问"),
        ("<b>看穿</b>：每一段的输入、输出和耗时", "它吃进去什么、吐出来什么，一眼能对上"),
        ("<b>调参</b>：五个旋钮，改一个就能看出差别", "断句、门限、模型、阈值、温度"),
        ("<b>验收</b>：问到资料外的问题，它必须说“没有”", "这才叫能用，而不是能聊"),
    ], row_h=0.94, size=15.5)

    U.kv_panel(s, 9.05, 2.44, 3.38, 3.72, "今天的交付物")
    delivers = [("①", "一个班级助教", "能答课表、成绩、社团这类问题"),
                ("②", "一份验收记录", "答对 1 个 / 拒答 1 个 / 错因 1 条"),
                ("③", "一句自己的话", "“它为什么会说不知道”")]
    yy = 2.82
    for num, name, desc in delivers:
        U.tx(s, 9.28, yy, 0.3, 0.26, num, size=10, color=U.BLUE, bold=True)
        U.tx(s, 9.58, yy - 0.02, 2.7, 0.28, name, size=10.5, color=U.INK, bold=True)
        U.tx(s, 9.58, yy + 0.28, 2.72, 0.42, desc, size=8.4, color=U.MUTE, line_spacing=1.35)
        yy += 0.98
    U.tx(s, 9.30, 5.78, 2.9, 0.3, "不用交代码，交证据。", size=8.5, color=U.MUTE)
    T.notes(s, """【为什么要“看穿”】非计算机专业学生的最大障碍不是操作，是不知道自己在操作什么。

把“输入 → 输出”讲清楚，后面所有参数才有意义。

【交付物】明确告诉他们：不交代码，交证据。压力立刻小一半。""")

    # ------------------------------------------------------------ 04 技术栈
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 0, "技术栈", LAB, 4, chip_override=(0, "技术栈"))
    U.title_block(s, "四个开源项目，一条链路", "全部免费、可商用（注意各自许可证），全部能离线跑。")
    U.kv_table(s, U.ML, 2.40, U.CW,
               ["环节", "项目", "它负责什么", "体积", "许可证"],
               [["01 录音", "sounddevice", "把麦克风的声音读进内存", "~2 MB", "MIT"],
                ["02 识别", "whisper.cpp + ggml-base", "声音转文字（中文）", "142 MB", "MIT"],
                ["03 检索", "bge-small-zh-v1.5", "把每段资料变成 512 个数字", "约 100 MB", "MIT"],
                ["04 回答", "Qwen3-0.6B（Ollama）", "看着资料组织一句回答", "610 MB", "Apache-2.0"],
                ["05 播报", "Windows SAPI", "把回答读出来（可选）", "系统自带", "—"]],
               widths=[1.55, 4.05, 3.35, 1.35, 1.23], row_h=0.62, size=10.0, zebra=True)
    U.tx(s, U.ML, 6.14, U.CW, 0.3, "把五个零件串起来的是 labs\\voice_rag.py —— 约 670 行，今天只读其中 30 行。",
         size=10, color=U.MUTE)
    T.notes(s, """【不要念表格】只强调三件事：全部开源、全部离线、最贵的是 610 MB 的大模型。

【提问】“为什么不用最大的模型？”——引出后面“参数量 vs 速度”的取舍；本课只用 0.6B，因为要让它在普通机房跑起来。

【许可证】ultralytics 之外，这几个都比较宽松；商用前仍要各自确认。""")

    # ------------------------------------------------------------ 05 章节 输入
    U.section(prs, 1, "输入", "它先要听见你：一秒钟 16000 个数字，怎么切出一句话。", "第一段 · 麦克风与断句", 5,
              deco=(U.WAVE, 1.25, 0.13),
              stages_seen=(1,),
              note="""【换挡】停 10 秒，只说一句：“先解决第一件事——它怎么听见你。”

这一段的数学只有三个数：16000、30 毫秒、0.75 秒。""")

    # ------------------------------------------------------------ 06 声音是数字
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 1, "语音输入", LAB, 6)
    U.title_block(s, "麦克风里进来的是什么",
                  "不是声音，是一串数字：每秒 16000 个点，每个点一个 -32768 到 32767 之间的整数。")
    U.rows(s, U.ML, 2.46, 5.6, [
        ("<b>16 kHz</b>：每秒采样 16000 次 —— whisper 的硬要求", ""),
        ("<b>30 ms 一帧</b>：每次只看 480 个数字", "够判断“有没有人在说话”，不够听清内容"),
        ("<b>单声道 16 位</b>：一分钟约 1.9 MB", "所以传输、保存都不是问题，问题在“怎么切句”"),
        ("所以“听”这件事，本质还是<b>在数字序列里找规律</b>", ""),
    ], row_h=0.90, size=14.5, sub_size=10.5)

    wy = 2.62
    U.kv_panel(s, 6.85, wy, 5.6, 2.25)
    ratio = _img(os.path.join(ASSETS, "wave.png"))
    ww = 5.05
    s.shapes.add_picture(os.path.join(ASSETS, "wave.png"), Inches(7.12), Inches(wy + 0.26),
                         width=Inches(ww), height=Inches(ww / ratio))
    U.tx(s, 7.12, wy + 1.72, 1.2, 0.24, "0 秒", size=8, color=U.MUTE, font=U.MONO)
    U.tx(s, 7.12 + ww - 0.7, wy + 1.72, 0.7, 0.24, "0.1 秒", size=8, color=U.MUTE, font=U.MONO,
         align=PP_ALIGN.RIGHT)
    U.tx(s, 7.12, wy + 1.96, 5.0, 0.24, "每一小段 = 30 ms = 480 个数字", size=8.5, color=U.BLUE, bold=True)

    U.tx(s, 6.85, 5.16, 5.5, 0.7, "识别模型只认 16 kHz 单声道。麦克风给的不是，就先重采样 —— 这一步错了，后面全错。",
         size=9.5, color=U.INK_SOFT, line_spacing=1.45)
    T.notes(s, """【类比】声音像一条很长的收据，每 30 毫秒撕一小张，每张 480 个数字。

【必讲】16 kHz 是硬要求。课件里 `open_mic()` 会先试 16k，不支持就按设备默认采样率录、再重采样 —— 这是真实的工程细节。

【提问】“如果录音是 44.1 kHz 会怎样？”——不重采样直接喂，识别结果会乱；这正是很多“自己搭的 Demo 不准”的原因。""")

    # ------------------------------------------------------------ 07 VAD
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 1, "语音输入", LAB, 7)
    U.title_block(s, "它怎么知道你在说话",
                  "不用听懂内容，只看“响不响”：能量过线、连续三帧、静音 0.75 秒收尾。")
    U.rows(s, U.ML, 2.44, 5.15, [
        ("<b>① 量能量</b>：每 30 ms 算一次音量", "先静默 0.6 秒测噪声：阈值 = max(4 × 环境噪声, 0.010)"),
        ("<b>② 起句</b>：连续 3 帧超过阈值才算开口", "防空调、咳嗽这类单帧尖峰"),
        ("<b>③ 断句</b>：说完停顿 0.75 秒，整句送去识别", "单句最长 12 秒，超了强制切"),
        ("<b>④ 丢废句</b>：短于 0.5 秒、整句能量太低 → 不送", "避免把噪声当问题"),
    ], row_h=0.94, size=14, sub_size=10)

    vy = 2.50
    U.kv_panel(s, 6.55, vy, 5.9, 2.34)
    h = P.vad_figure(s, 6.70, vy + 0.18, 5.6)
    U.tx(s, 6.70, vy + 0.22 + h, 5.6, 0.24, "蓝线 = 每帧音量　橙虚线 = 阈值　浅蓝区 = 被识别成“一句话”",
         size=7.8, color=U.MUTE)
    U.tx(s, 6.55, 4.98, 5.85, 0.6, "这套规则叫 VAD（语音活动检测）。它一个字的语义都不懂，只做减法：",
         size=9.5, color=U.INK_SOFT, line_spacing=1.4)
    U.tx(s, 6.55, 5.34, 5.85, 0.6, "声音够大 → 有话说；安静够久 → 说完了。就这么两件事。",
         size=9.5, color=U.BLUE_D, line_spacing=1.4)
    T.notes(s, """【重点】VAD 是“只看音量”的土办法，但足够课堂用，而且每一行都能讲清楚。

指着图讲三段：左边静音 → 中间说话（三次起伏）→ 右边静音；两条竖虚线之间就是“一句话”。

【坑】最右边那一小段起伏低于阈值，会被丢掉 —— 这正好说明“门限太高会吞字”。""")

    # ------------------------------------------------------------ 08 五个旋钮
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 1, "语音输入", LAB, 8)
    U.title_block(s, "五个旋钮，先认识再动手", "参数不用背，知道“教室吵的时候该动哪个”就够了。")
    U.kv_table(s, U.ML, 2.42, U.CW,
               ["旋钮", "默认", "它决定什么", "什么时候动它"],
               [["断句 SIL_END", "0.75 s", "说完多久算一句结束", "教室吵、总被切碎 → 调到 1.0"],
                ["单句上限", "12 s", "一句话最长录多久", "想讲长问题 → 调到 20"],
                ["最短句", "0.5 s", "太短的不当一句话", "总是误触发 → 调到 0.8"],
                ["帧长 BLK", "30 ms", "每次看多长的声音", "不建议改；越小越灵敏也越费"],
                ["门限 --thr", "自动", "多响才算说话（自动 = 4×噪声）", "空调响 → 0.015；离麦远 → 0.005"]],
               widths=[2.55, 1.15, 3.55, 4.28], row_h=0.66, size=9.8, zebra=True, head_size=8.2)
    U.tip_band(s, U.ML, 6.02, U.CW,
               "记法：<b>0.75 秒断开、12 秒掐断、0.5 秒丢掉、30 毫秒一格、门限跟着噪声走</b>。",
               color=U.BLUE, bg=U.BLUE_T, size=10.5)
    T.notes(s, """【只讲两个】断句和门限。其余三个知道存在即可。

【现场演示】把 `--thr` 从 0.005 改到 0.02，让学生看“门限太高，说话它不理你”。这比讲十个参数都有用。

【口径】这些默认值都能在 `speech_demo.py` 顶部找到，学生改得动、看得懂。""")

    # ------------------------------------------------------------ 09 实操①
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 1, "实操 ①", LAB, 9)
    U.title_block(s, "动手：让它听见你", "一条命令，说完一句停一下；屏幕上会先出“待定”，再“落定”。", lead_size=14)
    T.code_panel_src(s, U.ML, 2.38, 6.30, 2.08, """
# 麦克风实时转写（说完一句，停顿一下）
python labs\\speech_demo.py --mic

# 多个麦克风先看编号，再指定
python labs\\speech_demo.py --list-devices
python labs\\speech_demo.py --mic --device 1
""", title="Windows PowerShell", size=9.2, fit=True)

    U.tx(s, U.ML, 4.62, 6.2, 0.26, "盯住这三件事", size=8.5, color=U.MUTE, spc=100)
    obs = [("“已确定｜待定”的分界会往前推", "落定的字不再回跳 —— 流式识别的真实状态"),
           ("每 1.2 秒重解一次，越长越慢", "这就是“为什么不等 3 秒再出字”的答案"),
           ("静音 0.75 秒定格，超 12 秒强切", "否则会一直等，或者一句话永远说不完")]
    yy = 4.92
    for i, (a, b) in enumerate(obs, 1):
        U.tx(s, U.ML, yy, 0.34, 0.28, f"0{i}", size=9, color=U.BLUE, bold=True, font=U.LAT)
        U.tx(s, U.ML + 0.38, yy - 0.04, 5.85, 0.28, a, size=10.5, color=U.INK, bold=True)
        U.tx(s, U.ML + 0.38, yy + 0.25, 5.85, 0.26, b, size=8.2, color=U.MUTE)
        yy += 0.68

    U.kv_panel(s, 7.45, 2.38, 4.98, 4.02, "你可能看到的怪东西")
    items = [("空气里冒出一行（字幕：J Chong）", "whisper 在静音上的“脑补”，已被过滤"),
             ("“星期几”识别成“心期几”", "同音错字，下一页专门讲"),
             ("一直不结束", "太吵，一直判定你在说话 → 调高 --thr"),
             ("第一句总被切掉一个字", "起句前只保留 90 ms 预热")]
    yy = 2.76
    for i, (a, b) in enumerate(items, 1):
        U.rect(s, 7.68, yy + 0.10, 0.05, 0.22, fill=U.ORANGE if i == 1 else U.LINE)
        U.tx(s, 7.82, yy, 4.4, 0.28, a, size=9.2, color=U.INK)
        U.tx(s, 7.82, yy + 0.26, 4.4, 0.26, "→ " + b, size=8.2, color=U.MUTE)
        yy += 0.86
    U.hline(s, 7.68, 6.04, 4.5, U.LINE, 0.75)
    U.tx(s, 7.68, 6.12, 4.5, 0.3, "过滤规则：括号句、字幕残留、纯标点 —— 全丢。", size=8, color=U.BLUE, bold=True)
    T.notes(s, """【学生最容易慌】“它怎么自己冒出一行字？”——这就是 whisper 在静音上的幻觉，工程上叫 junk，代码里 `_is_junk()` 已经在挡。

【动作】让一个学生说一句带数字的话（“我们班有 42 个人”），看数字识别得准不准。

【时间】这一步 6 分钟，必须让每个人都开口说一次。""")


    # ------------------------------------------------------------ 10 三个坑
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 1, "语音输入", LAB, 10)
    U.title_block(s, "三个坑：噪声、幻觉、回环", "这三个坑每个都会让你以为“程序坏了”，其实都有明确原因。")
    cards = [
        ("噪声", "阈值被环境抬太高", "空调、风扇、几十个人呼吸，噪声底噪变高，门限跟着升高，轻声说话就进不来。", "戴麦说话 / 调 --thr 0.008", U.ORANGE),
        ("静音幻觉", "它在噪声上“脑补”", "whisper 对静音会吐出“字幕”“感谢观看”这类训练数据里的残留。", "三道闸：能量、括号、词表过滤", U.BLUE),
        ("回环", "喇叭的声音被自己听回去", "开启语音播报后，麦克风又收到自己的回答，于是自问自答、无限循环。", "播报时停录音 / 回声检测 0.5", U.GREEN),
    ]
    for i, (name, sub, desc, fix, col) in enumerate(cards):
        bx = U.ML + i * 3.90
        U.rect(s, bx, 2.44, 3.62, 2.95, fill=U.PAPER, line=U.LINE, lw=0.75, radius=0.06)
        U.rect(s, bx, 2.44, 3.62, 0.05, fill=col)
        U.tx(s, bx + 0.26, 2.66, 3.1, 0.34, name, size=15, color=col, bold=True)
        U.tx(s, bx + 0.26, 3.02, 3.1, 0.26, sub, size=8.5, color=U.MUTE, spc=30)
        U.tx(s, bx + 0.26, 3.38, 3.12, 1.2, desc, size=9.5, color=U.INK_SOFT, line_spacing=1.5)
        U.hline(s, bx + 0.26, 4.66, 3.1, U.LINE, 0.75)
        U.tx(s, bx + 0.26, 4.76, 3.1, 0.5, "对策：" + fix, size=8.5, color=U.INK, line_spacing=1.35)
    U.tx(s, U.ML, 5.66, U.CW, 0.3, "网页版为什么没有回环：它设计成“一问一答”，播报期间完全不录音。",
         size=9.5, color=U.MUTE)
    T.notes(s, """【重点讲回环】因为这就是学生一开语音播报就会遇到的现象，而且看起来像灵异事件。

【一句话】“你的麦克风很诚实，喇叭说什么它就听什么。”——终端版靠“回声检测”绕过去，网页版直接停录音。

【噪声】让学生把手放桌上摩擦、开风扇，看门限提示变高；再调 --thr 试试。""")

    # ------------------------------------------------------------ 11 章节 识别
    U.section(prs, 2, "语音识别", "从声音到文字：为什么它会把“星期几”听成“心期几”。", "第二段 · whisper.cpp", 11,
              deco=(U.SPEC, 1.35, 0.30),
              stages_seen=(1, 2),
              note="""【换挡】“听见了，还得听懂。”这一段是全课最“黑盒”的部分，但结论很简单：小模型 + 中文 = 会错，而且错得有规律。""")

    # ------------------------------------------------------------ 12 whisper.cpp
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 2, "语音识别", LAB, 12)
    U.title_block(s, "whisper.cpp：把大模型塞进一台没有显卡的电脑",
                  "OpenAI 训练了 Whisper，社区用 C++ 重写了一遍，才有了“机房也能跑”这件事。")
    U.rows(s, U.ML, 2.46, 6.0, [
        ("<b>C++ 重写</b>：不装 PyTorch、不装 CUDA，一个 exe 就能跑", ""),
        ("<b>ggml 量化</b>：把权重压成 4/8 位整数，142 MB 装下 base 模型", ""),
        ("<b>CPU 友好</b>：普通机房 4 线程，约 7 倍实时", "说 3 秒的话，约 0.4 秒出字"),
        ("<b>中文可用</b>：base 够日常；要更准换 small（466 MB，慢 3 倍）", ""),
    ], row_h=0.92, size=14, sub_size=10)

    # 它看到的是声谱图
    U.rect(s, 7.15, 2.42, 5.28, 2.62, fill=U.DARK, radius=0.08)
    spec = os.path.join(ASSETS2, "spectro_dark.png")
    sz = _img(spec)
    iw = 5.16
    s.shapes.add_picture(spec, Inches(7.21), Inches(2.50), width=Inches(iw), height=Inches(iw / sz))
    U.tx(s, 7.28, 4.10, 5.05, 0.24, "它“看”到的不是声音，是这张图", size=8.8, color=U.PAPER, bold=True)
    U.tx(s, 7.28, 4.38, 5.05, 0.6, "横轴时间，纵轴频率，越亮能量越强 —— 识别网络在图上找模式。",
         size=8.2, color=U.RGBColor(0x9D, 0xA9, 0xB7), line_spacing=1.4)
    U.tx(s, 7.15, 5.22, 5.3, 0.7, "原版要装 PyTorch（约 1.5 GB 依赖）；whisper.cpp 把一个 142 MB 的文件解压即用。",
         size=9, color=U.INK_SOFT, line_spacing=1.45)
    T.notes(s, """【讲法】不要讲模型结构。只讲“为什么机房能跑”：C++、量化、不用 GPU。

【类比】同一首歌，无损和 128k mp3；whisper.cpp 就是把无损压小，塞进旧电脑。

【数据】7 倍实时是本机实测（3 段中文示例），不是官网宣传值。""")

    # ------------------------------------------------------------ 13 模型大小
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 2, "语音识别", LAB, 13)
    U.title_block(s, "选大模型还是小模型：一份实测对照", "同一段话，三个模型各跑一遍，差别肉眼可见。")
    U.kv_table(s, U.ML, 2.42, U.CW,
               ["模型", "体积", "速度", "中文表现", "课堂用途"],
               [["ggml-tiny", "75 MB", "约 15× 实时", "错字多、常丢标点、专有名词必错", "演示“小模型的代价”"],
                ["ggml-base", "142 MB", "约 7× 实时", "日常可用，数字/人名仍会错", "课堂默认，够用"],
                ["ggml-small", "466 MB", "约 2× 实时", "中文明显更准，长句更稳", "正式场合 / 对比实验"]],
               widths=[2.0, 1.3, 2.0, 4.2, 2.0], row_h=0.78, size=9.8, zebra=True)
    U.tip_band(s, U.ML, 5.86, U.CW,
               "结论：<b>base 是“够用”和“够快”的平衡点</b>；tiny 不是用来上课的，是用来讲“为什么不能只图快”。",
               color=U.BLUE, bg=U.BLUE_T, size=10.5)
    T.notes(s, """【演示】同一段 8 秒录音，先 base 再 tiny，把两次结果并排写在黑板上。

【预期】tiny 会把“科创楼 302”识别成“科创楼三百零二”或干脆丢掉数字。

【结论】模型不是越大越好，是“在你的机器上跑得动”的前提下越大越好。""")

    # ------------------------------------------------------------ 14 三个坑
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 2, "语音识别", LAB, 14)
    U.title_block(s, "中文识别的三个坑，以及一个解药",
                  "它不“理解”中文，它按声音找最像的字 —— 所以错得有规律。")
    U.rows(s, U.ML, 2.44, 6.2, [
        ("<b>同音字</b>：班 / 般、星期 / 心期、课 / 客", "实测：不带提示词会把“我们班星期几”听成“我们般心期几”"),
        ("<b>数字与人名</b>：302、42、张山 / 张三", "数字最容易被读成汉字或直接丢掉"),
        ("<b>断句与标点</b>：一句话太长，标点全靠猜", "切句规则和识别质量直接相关"),
    ], row_h=1.02, size=14, sub_size=9.5)

    U.kv_panel(s, 7.05, 2.44, 5.38, 3.45, "解药：给识别器一份“词表”")
    T.code_panel_src(s, 7.28, 2.84, 4.92, 1.72, """
# 从知识库标题自动生成提示词
initial_prompt =
  "以下是普通话的句子。…
   相关主题：课程安排、成绩构成、
   社团活动、请假与考勤。"
""", title="voice_rag.py · build_asr_prompt()", size=7.6, fit=True)
    U.tx(s, 7.28, 5.02, 4.9, 0.8,
         "whisper 支持 initial_prompt：把“可能出现的词”提前告诉它，同音字错误显著减少。\n"
         "这个词表不是手写的，是从<b>知识库标题</b>里自动抽的。",
         size=8.5, color=U.INK_SOFT, line_spacing=1.4)
    T.notes(s, """【关键教学点】这是“知识库”和“识别”之间的一个真实耦合：你整理资料的方式，会反过来提高识别准确率。

【现场验证】先不带 --asr-prompt 问一句“我们班星期几上人工智能课”，再带提示词问一次，对比“心期几”。

【口径】这不是玄学，whisper 的 initial_prompt 就是给解码器的上下文。""")

    # ------------------------------------------------------------ 15 实操②
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 2, "实操 ②", LAB, 15)
    U.title_block(s, "动手：听写比赛，记录它错在哪", "三人一组：一人说、一人记、一人判。错的地方比对的地方更有价值。", lead_size=14)
    T.code_panel_src(s, U.ML, 2.36, 6.3, 2.05, """
# 用现成录音
python labs\\speech_demo.py --audio 学生录音.wav

# 换 tiny 对比（快 3 倍，错字更多）
python labs\\speech_demo.py --model models\\ggml-tiny.bin
""", title="Windows PowerShell", size=9.2)

    U.kv_panel(s, 7.05, 2.36, 5.38, 3.55, "记录表（抄到纸上）")
    heads = ["原句", "它识别成", "错在哪"]
    for i, hd in enumerate(heads):
        U.tx(s, 7.30 + i * 1.68, 2.74, 1.6, 0.24, hd, size=8, color=U.MUTE, spc=40)
    for i in range(4):
        yy = 3.06 + i * 0.68
        U.hline(s, 7.30, yy + 0.56, 4.85, U.LINE, 0.6)
    U.tx(s, 7.30, 3.10, 1.6, 0.26, "我们班周几上AI课", size=7.4, color=U.FAINT)
    U.tx(s, 8.98, 3.10, 1.6, 0.26, "我们般心期几…", size=7.4, color=U.FAINT)
    U.tx(s, 10.66, 3.10, 1.3, 0.26, "同音错字", size=7.4, color=U.FAINT)
    U.tx(s, 7.30, 5.98, 4.9, 0.3, "例：同音 / 数字 / 吞字 / 断句", size=8, color=U.FAINT)

    U.tip_band(s, U.ML, 5.95, 6.3,
               "比赛规则：谁的句子被识别错得最少，下一轮说更难的（带数字、人名、绕口令）。",
               color=U.ORANGE, bg=U.ORANGE_T, size=9.8)
    T.notes(s, """【为什么用比赛】非计算机专业学生对“准确率”没有概念，但对“赢了”很有概念。

【记录表】强制他们写“错在哪一类”，这是后面调优的依据。

【时间】8 分钟，至少两轮。""")

    # ------------------------------------------------------------ 16 代码三件事
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 2, "语音识别", LAB, 16)
    U.title_block(s, "看一眼代码：识别只做了三件事",
                  "不用会写，只要能对上“切句 → 转写 → 过滤”这三步。", lead_size=14)
    T.code_panel_src(s, U.ML, 2.36, 7.3, 3.30, """
def _decode_utt(model, samples, args, pcm_path):
    _write_pcm16(pcm_path, samples)          # ① 写成 16k wav

    params = {"language": "zh"}
    if args.prompt:
        params["initial_prompt"] = args.prompt   # ② 带上词表
    segs = model.transcribe(str(pcm_path), **params)

    keep = [s.text for s in segs if not _is_junk(s.text)]  # ③ 过滤
    return "".join(keep).strip()
""", title="labs/speech_demo.py · 节选", size=8.6, fit=True)

    U.tx(s, 8.45, 2.42, 3.9, 0.26, "三步，没有第四步", size=8.5, color=U.MUTE, spc=90)
    steps = [("① 落盘", "whisper.cpp 只吃文件，所以先写临时 wav"),
             ("② 转写", "语言固定 zh，带上词表 initial_prompt"),
             ("③ 过滤", "括号句、字幕残留、纯标点全部丢掉")]
    yy = 2.76
    for name, desc in steps:
        U.tx(s, 8.45, yy, 3.8, 0.28, name, size=10.5, color=U.BLUE, bold=True)
        U.tx(s, 8.45, yy + 0.28, 3.95, 0.5, desc, size=8.6, color=U.INK_SOFT, line_spacing=1.35)
        yy += 0.90

    U.tx(s, 8.45, 5.60, 3.95, 0.7, "整段代码 20 行，剩下的是录音、切句、命令行参数 —— 都不涉及算法。",
         size=8.6, color=U.MUTE, line_spacing=1.4)
    T.notes(s, """【目的】破除“AI 代码一定很难”的心理。

【讲法】逐行指三个注释，然后说：“这就是全部。你们暑假要做的，也是这种东西。”

【提问】“为什么先写文件，不直接内存转写？”——pywhispercpp 的接口就是文件；工程上很多“为什么这么写”都是接口限制。""")

    # ------------------------------------------------------------ 17 章节 检索
    U.section(prs, 3, "检索", "它会认字了，但还是不知道我们班的事 —— 把资料找出来给它。", "第三段 · 向量检索", 17,
              deco=(U.WAVE, 1.25, 0.13),
              stages_seen=(1, 2, 3),
              note="""【换挡】“认字了，但它还是一问三不知。”这一段是全课的“产品核心”：AI 应用拼的不是模型，是资料和检索。""")

    return 17
