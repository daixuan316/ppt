# -*- coding: utf-8 -*-
"""语音问答全链路 · P18–P35"""
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE
import theme as T
import theme2 as U
import parts2 as P

LAB = "AI 语音问答全链路 · 第 2 课时"


def build(prs):
    # ------------------------------------------------------------ 18 缺口
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 3, "检索", LAB, 18)
    U.title_block(s, "它会认字了，但还是不知道我们班的事",
                  "模型的“知识”停在训练那天；我们班的课表、手册、社团安排，从来没上过网。")
    U.rows(s, U.ML, 2.46, 6.0, [
        ("训练数据是公开语料，截止到某个时间点", ""),
        ("班级手册、内部通知、社团章程，它没见过", ""),
        ("你越追问，它越会“补细节”，编得越像真的", ""),
        ("<b>结论：知识不在模型里，就给它送进去</b>", ""),
    ], row_h=0.92, size=14, sub_size=10)

    gx, gy, gw = 7.15, 2.46, 5.28
    U.rect(s, gx, gy, gw, 1.55, fill=U.PAPER, line=U.LINE, lw=1.0, radius=0.07)
    U.tx(s, gx + 0.24, gy + 0.20, gw - 0.5, 0.24, "模型脑子里有的", size=8.5, color=U.MUTE, spc=80)
    U.tx(s, gx + 0.24, gy + 0.54, gw - 0.5, 0.8, "公开语料 · 百科 · 网页 · 书\n→ 关于“世界”的通用规律",
         size=10.5, color=U.INK_SOFT, line_spacing=1.45)
    U.tx(s, gx + gw / 2 - 0.5, gy + 1.62, 1.0, 0.26, "✕ 缺口", size=8.5, color=U.ORANGE, bold=True,
         align=PP_ALIGN.CENTER)
    U.rect(s, gx, gy + 1.94, gw, 1.55, fill=U.ORANGE_T, line=U.ORANGE, lw=0.9, radius=0.07)
    U.tx(s, gx + 0.24, gy + 2.14, gw - 0.5, 0.24, "模型脑子里没有的", size=8.5, color=U.ORANGE, spc=80)
    U.tx(s, gx + 0.24, gy + 2.48, gw - 0.5, 0.8, "我们班的课表 · 课程手册 · 社团章程\n→ 它只能猜，而猜就是编",
         size=10.5, color=U.INK_SOFT, line_spacing=1.45)
    T.notes(s, """【核心问题】不是“模型不够大”，是“资料不在里面”。

【类比】一个转学来的学霸，什么都会，就是不知道你们班的课表 —— 你会怪他笨吗？

【过渡】“那怎么办？把手册打印出来，考试的时候放在他桌上。”——这就是 RAG。""")

    # ------------------------------------------------------------ 19 建索引
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 3, "检索", LAB, 19)
    U.title_block(s, "第一步：把一份手册切成 6 块",
                  "整本丢给模型会稀释重点；切成“一个知识点一块”，检索才找得准。", lead_size=14)
    P.chunk_flow(s, U.ML, 2.32, 11.0)

    rules = [("按标题切", "遇到 ## 就断，一个知识点一块"),
             ("每块约 200 字", "太短没上下文，太长稀释语义"),
             ("重叠 40 字", "长段落切开时，边界的话不丢"),
             ("短段合并到 180", "避免“请假流程”只剩一句")] 
    for i, (name, desc) in enumerate(rules):
        bx = U.ML + (i % 2) * 5.75
        by = 5.62 + (i // 2) * 0.56
        U.tx(s, bx, by, 0.6, 0.26, f"0{i+1}", size=9, color=U.BLUE, bold=True, font=U.LAT)
        U.tx(s, bx + 0.42, by - 0.02, 1.7, 0.28, name, size=10, color=U.INK, bold=True)
        U.tx(s, bx + 2.05, by, 3.5, 0.28, desc, size=8.6, color=U.MUTE)
    T.notes(s, """【演示】打开 rag\\index.json，让他们看到 6 块的实际内容，其中第 2 块就是“课程安排”。

【为什么按标题切】中文短资料如果整段硬切，会把“课程安排”和“体育课”混进同一块，检索时就张冠李戴。

【参数】200 字、重叠 40 字都能在 voice_rag.py 顶部改。""")

    # ------------------------------------------------------------ 20 向量
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 3, "检索", LAB, 20)
    U.title_block(s, "第二步：把每块话变成 512 个数字",
                  "这一步用的不是大模型，是一个很小的“向量模型”：bge-small-zh-v1.5。")
    U.rows(s, U.ML, 2.44, 5.6, [
        ("一句话 → 一串数字，这叫 <b>向量</b>", ""),
        ("意思越近，两组数字越“像” —— 用余弦算相似度", ""),
        ("512 个数字，约 2 KB；6 块资料一共 12 KB", "vectors.npy 就这么大"),
        ("好处：找资料变成一次乘法，0.05 秒出结果", ""),
    ], row_h=0.92, size=14, sub_size=10)

    P.space(s, 6.85, 2.40, 5.55, 3.12)
    U.tx(s, 6.85, 5.62, 5.55, 0.6, "橙点 = 你的问题；实心蓝点 = 最像的 3 块；虚线圈 = 检索范围。",
         size=8.6, color=U.MUTE, line_spacing=1.35)
    T.notes(s, """【最重要的一句】“它不是理解意思，是把意思变成位置。”

【数字】512 维、float32、6 块 → vectors.npy 只有 12 KB。学生听到“向量数据库”会害怕，看到 12 KB 就放松了。

【提问】“为什么不用大模型算向量？”——大模型也能做，但慢且贵；这类小模型又快又够用。""")

    # ------------------------------------------------------------ 21 检索与拒答
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 3, "检索", LAB, 21)
    U.title_block(s, "第三步：取最像的 3 块，分数太低就直接拒答",
                  "检索代码只有 4 行：算相似度 → 排序 → 取前 3 → 和阈值比。")
    P.score_bars(s, U.ML, 2.50, 6.4, [
        ("课程安排", 0.68, "每周二下午第二节"),
        ("成绩构成", 0.41, "平时 40% + 期末 60%"),
        ("常用信息", 0.33, "图书馆 8:00–21:00"),
    ], highlight=0)
    U.hline(s, U.ML, 4.44, 6.2, U.ORANGE, 1.0)
    U.tx(s, U.ML, 4.52, 6.2, 0.26, "阈值 0.38 —— 低于它的块不会被送进模型", size=8.5, color=U.ORANGE)

    U.kv_panel(s, 7.45, 2.44, 4.98, 3.2, "两道闸，省两次钱")
    U.tx(s, 7.68, 2.78, 4.55, 2.6,
         "① <b>top-k = 3</b>：只把最像的 3 块拼进提示词\n　（拼太多反而干扰模型）\n\n"
         "② <b>min_score = 0.38</b>：最高分都不到 0.38，\n　直接回“资料里没有”，一次模型都不调\n\n"
         "　→ 又快，又不给它编的机会",
         size=9.4, color=U.INK_SOFT, line_spacing=1.5)
    U.tx(s, U.ML, 5.86, U.CW, 0.3, "实测：检索 0.05 秒；6 块资料的相似度分布大概在 0.2–0.7 之间。",
         size=8.6, color=U.MUTE)
    T.notes(s, """【演示】跑 --ask，把打印出来的 3 个分数念出来，再问：“如果阈值是 0.5，会发生什么？”

【答案】第二条、第三条都被拒掉，明明有答案也说没有 —— 阈值不是越高越好。

【产品视角】这两道闸决定了产品的“性格”：宁可少答，还是宁可胡说。""")

    # ------------------------------------------------------------ 22 实操③
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 3, "实操 ③", LAB, 22)
    U.title_block(s, "动手：看它是怎么找资料的", "两条命令：先建索引，再提问；输出里会打印它找到的 3 块。", lead_size=14)
    T.code_panel_src(s, U.ML, 2.36, 6.05, 2.06, """
# ① 建索引（换资料后重跑，几秒）
python labs\\voice_rag.py --ingest rag\\docs

# ② 文字提问，先不看语音
python labs\\voice_rag.py --ask "我们班周几上人工智能课"
""", title="Windows PowerShell", size=8.8, fit=True)

    U.tx(s, U.ML, 4.62, 6.0, 0.26, "输出里盯这四行", size=8.5, color=U.MUTE, spc=90)
    obs = [("切成 6 块", "资料变了，块数就会变"),
           ("向量维度 512", "和小模型对上了"),
           ("最高相似度 0.68", "分数就是“它有多确定”"),
           ("依据：第 2 块", "答案能对回原文")]
    for i, (a, b) in enumerate(obs):
        bx = U.ML + (i % 2) * 3.05
        by = 4.94 + (i // 2) * 0.74
        U.tx(s, bx, by, 2.9, 0.28, a, size=10, color=U.BLUE, bold=True)
        U.tx(s, bx, by + 0.27, 2.95, 0.28, b, size=8.2, color=U.MUTE)

    U.kv_panel(s, 7.30, 2.36, 5.13, 3.10, "换成你自己的资料")
    U.tx(s, 7.54, 2.86, 4.7, 2.4,
         "把 md / txt / pdf 丢进 rag\\docs\\，重跑索引即可。\n\n"
         "· 一份通知可以，一章课本也可以\n"
         "· 不要放带个人隐私的文件\n"
         "· 扫描版 PDF 读不出字，先用文字版",
         size=9.0, color=U.INK_SOFT, line_spacing=1.55)
    U.tx(s, 7.30, 5.66, 5.1, 0.4, "换完资料，第一件事是重新跑一遍这四个问题。", size=9, color=U.ORANGE, bold=True)
    U.tx(s, U.ML, 6.42, 6.2, 0.3, "然后每个人问一个“只有我们班才知道”的问题。", size=9, color=U.MUTE)

    T.notes(s, """【关键动作】让每个学生把自己班的资料放进去，重跑索引 —— 这一步之后，“这是老师的东西”就变成“这是我的东西”。

【巡场重点】PDF 是扫描件、资料里全是图片、文件编码不对（gbk 也能读，代码里试了三种编码）。

【时间】8 分钟。""")

    # ------------------------------------------------------------ 23 阈值
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 3, "检索", LAB, 23)
    U.title_block(s, "阈值是把双刃剑", "调高：宁可不说；调低：宁可胡说。产品性格就是这个数字决定的。")
    U.kv_table(s, U.ML, 2.42, U.CW,
               ["阈值", "会发生什么", "适合什么场景"],
               [["0.55", "很多明明有答案的问题被拒答", "考试、法律、医疗这类“说错代价高”的场景"],
                ["0.38（默认）", "常见问题能答，边缘问题会拒答", "课堂助教、班级问答"],
                ["0.20", "几乎什么都答 —— 包括资料里没有的", "闲聊、头脑风暴，但必须标“仅供参考”"]],
               widths=[2.0, 5.4, 4.1], row_h=0.82, size=9.8, zebra=True)
    U.tip_band(s, U.ML, 5.72, U.CW,
               "判断方法：拿 5 个“资料里确实有”的问题去问，拒答超过 2 个 → 阈值太高；答错超过 2 个 → 太低。",
               color=U.BLUE, bg=U.BLUE_T, size=10.2)
    U.tx(s, U.ML, 6.44, U.CW, 0.3, "阈值是 voice_rag.py 的 --min-score 参数，改完立刻生效。", size=8.6, color=U.MUTE)
    T.notes(s, """【活动】让全班一起决定：我们班这个助教，应该偏保守还是偏积极？

【延伸】这就是产品经理每天在做的事 —— 不是技术问题，是“错了谁承担”的问题。""")

    # ------------------------------------------------------------ 24 章节 回答
    U.section(prs, 4, "回答", "资料找到了，怎么让它“照着资料说”，而不是自由发挥。", "第四段 · 提示词与保险", 24,
              deco=(U.WAVE, 1.25, 0.13),
              stages_seen=(1, 2, 3, 4),
              note="""【换挡】“最后一段，也是最容易翻车的一段：有了资料，它照样可能不看资料。”

这一段的核心不是模型，是提示词和检查。""")

    # ------------------------------------------------------------ 25 提示词
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "回答", LAB, 25)
    U.title_block(s, "提示词是一张“答题卡”", "把要求写成三条规则：先抄依据、再回答、没有就说没有。", lead_size=14)
    T.code_panel_src(s, U.ML, 2.34, 7.35, 3.45, """
你是班级助教。下面是班级资料，请据此回答学生的问题。

要求：
1. 先从【资料】里原样摘出一句最相关的句子，
   写在“依据：”后面。
2. 再根据这句依据回答，写在“回答：”后面，
   不超过两句话，用口语化的中文。
3. 如果【资料】里完全没有相关内容，
   只输出一行：资料里没有相关说明

【资料】 [1] 本学期人工智能课安排在每周二下午第二节…
【问题】 我们班周几上人工智能课？
""", title="voice_rag.py · PROMPT", size=8.2, fit=True)

    U.tx(s, 8.55, 2.40, 3.8, 0.26, "三个设计", size=8.5, color=U.MUTE, spc=90)
    items = [("两段式输出", "先依据后回答，方便程序拆开、也方便你看"),
             ("限长度", "不超过两句话 —— 语音播报才不烦"),
             ("给退路", "明确允许它说“资料里没有”，它才敢说")]
    yy = 2.72
    for name, desc in items:
        U.tx(s, 8.55, yy, 3.8, 0.28, name, size=10, color=U.BLUE, bold=True)
        U.tx(s, 8.55, yy + 0.28, 3.9, 0.55, desc, size=8.4, color=U.INK_SOFT, line_spacing=1.35)
        yy += 0.94

    U.hline(s, 8.55, 5.62, 3.85, U.LINE, 0.75)
    U.tx(s, 8.55, 5.72, 3.9, 0.6, "温度 0.2 · top_p 0.9 · 加 /no_think\n—— 要稳定，不要创意。",
         size=8.2, color=U.MUTE, font=U.MONO, line_spacing=1.4)
    T.notes(s, """【讲法】把提示词当“答题卡”念一遍，学生立刻懂。

【关键】第三条是最反直觉的：你必须明确允许它说“不知道”，它才敢说。否则它一定编。

【参数】temperature 0.2 是为了稳定：同一个问题问两次，答案应该一样。""")

    # ------------------------------------------------------------ 26 三道保险
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "回答", LAB, 26)
    U.title_block(s, "三道保险：它想编，也编不出去",
                  "提示词是“请求”，下面三道是“检查”。小模型不可靠，靠检查兜住。")
    cards = [("① 检索拒答", "相似度 < 0.38", "根本不给模型机会 —— 最省钱、最可靠的一道", U.BLUE),
             ("② 依据核对", "答案和资料重合 < 22%", "答案里的数字必须都在资料里出现过，否则判为“编”", U.ORANGE),
             ("③ 原文兜底", "模型说没有，但分数 ≥ 0.5", "直接把资料原文贴出来，并注明“模型没把握”", U.GREEN)]
    for i, (name, cond, desc, col) in enumerate(cards):
        bx = U.ML + i * 3.90
        U.rect(s, bx, 2.44, 3.62, 2.62, fill=U.PAPER, line=U.LINE, lw=0.75, radius=0.06)
        U.tx(s, bx + 0.26, 2.64, 3.1, 0.3, name, size=13, color=col, bold=True)
        U.tx(s, bx + 0.26, 2.98, 3.1, 0.26, cond, size=8, color=U.MUTE, font=U.MONO)
        U.tx(s, bx + 0.26, 3.34, 3.12, 1.5, desc, size=9.2, color=U.INK_SOFT, line_spacing=1.5)

    U.tx(s, U.ML, 5.32, U.CW, 0.26, "一次提问的完整路径", size=8.5, color=U.MUTE, spc=90)
    steps = ["问题", "检索", "≥0.38?", "生成", "有依据?", "回答"]
    bx = U.ML
    for i, st in enumerate(steps):
        w = 1.42 if st not in ("≥0.38?", "有依据?") else 1.62
        fill = U.BLUE_T if st not in ("≥0.38?", "有依据?") else U.ORANGE_T
        col = U.BLUE_D if st not in ("≥0.38?", "有依据?") else U.ORANGE
        U.rect(s, bx, 5.62, w, 0.44, fill=fill, radius=0.22)
        U.tx(s, bx, 5.62, w, 0.44, st, size=9.2, color=col, bold=True, align=PP_ALIGN.CENTER,
             anchor=MSO_ANCHOR.MIDDLE)
        bx += w + 0.16
        if i < len(steps) - 1:
            U.tx(s, bx - 0.14, 5.66, 0.2, 0.3, "›", size=13, color=U.FAINT)
    U.tx(s, U.ML, 6.20, U.CW, 0.3, "任一道不过：输出“资料里没有相关说明”，不猜、不圆、不补。", size=9, color=U.MUTE)
    T.notes(s, """【重点】这三道和提示词是两回事：提示词靠模型自觉，检查靠代码强制。

【教学价值】这是“工程”和“调参”的区别 —— 也是学生第一次接触“防呆设计”。

【实测案例】问“食堂几点开饭”，检索 0.21，第一道就拦下；问“周末图书馆开门吗”，分数 0.55 但模型答不出，第三道把原文贴出来。""")

    # ------------------------------------------------------------ 27 实操④
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "实操 ④", LAB, 27)
    U.title_block(s, "动手：想尽办法问倒它", "能问倒它，说明这三道保险在工作；问不倒，才是麻烦。", lead_size=14)
    P.chat_card(s, U.ML, 2.36, 5.5, 3.62)

    U.tx(s, 6.75, 2.36, 5.6, 0.26, "四个“应该问倒它”的问题", size=8.5, color=U.MUTE, spc=90)
    qs = [("食堂几点开饭？", "→ 资料里没有（相似度 0.21）", U.ORANGE),
          ("明天天气怎么样？", "→ 资料里没有（和手册无关）", U.ORANGE),
          ("图书馆周末开门吗？", "→ 模型没把握，贴原文", U.BLUE),
          ("社团活动要预约吗？", "→ 要，提前预约算力机器", U.GREEN)]
    yy = 2.70
    for q, a, col in qs:
        U.rect(s, 6.75, yy + 0.06, 0.05, 0.34, fill=col)
        U.tx(s, 6.92, yy, 5.4, 0.28, q, size=10, color=U.INK, bold=True)
        U.tx(s, 6.92, yy + 0.27, 5.4, 0.26, a, size=8.4, color=col)
        yy += 0.72

    U.tip_band(s, U.ML, 6.20, 11.5, "加分玩法：把 --min-score 改成 0.2，再问一遍“食堂几点开饭”，看它怎么编。",
               color=U.ORANGE, bg=U.ORANGE_T, size=9.5)
    T.notes(s, """【最有效的一个动作】把阈值调低到 0.2，再问“食堂几点开饭”，它会给出一个很像的时间 —— 这就是幻觉的现场版。

【收口】“刚才那句话，是它编的。你们现在知道它为什么编、以及我们在哪一步拦住了它。”

【时间】8 分钟。""")

    # ------------------------------------------------------------ 28 播报与回声
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "回答", LAB, 28)
    U.title_block(s, "最后一公里：把答案读出来",
                  "用 Windows 自带的语音合成，不联网、不装包；难的是别让它听见自己。")
    U.rows(s, U.ML, 2.44, 5.7, [
        ("<b>System.Speech</b>：Windows 自带中文语音，一行 PowerShell 就能读", ""),
        ("<b>异步播报</b>：开个后台进程读，主程序继续用", ""),
        ("<b>播报期间不录音</b>：网页版直接停麦克风，从根上断掉回环", ""),
        ("<b>回声检测</b>：终端版对比“新问题”和“上一轮回答”的重合度", "重合 > 50% 就判为回声，丢弃"),
    ], row_h=0.94, size=13.5, sub_size=9.5)

    U.tx(s, 6.95, 2.44, 5.4, 0.26, "网页版的五个状态", size=8.5, color=U.MUTE, spc=90)
    states = [("准备就绪", U.RGBColor(0xB9, 0xC2, 0xCE)),
              ("正在听你说话", U.BLUE),
              ("正在识别", U.BLUE),
              ("正在查资料", U.ORANGE),
              ("正在回答", U.GREEN)]
    yy = 2.76
    for i, (name, col) in enumerate(states):
        d = 0.13
        U.rect(s, 7.0, yy + 0.06, d, d, fill=col, radius=d / 2)
        U.tx(s, 7.28, yy, 3.2, 0.28, name, size=10, color=U.INK)
        if i < len(states) - 1:
            U.seg(s, 7.065, yy + 0.22, 7.065, yy + 0.52, U.LINE, 1.0)
        yy += 0.52
    U.tx(s, 9.85, 2.76, 2.9, 2.2, "一次只做一件事：\n录音时不禁用别的按钮，\n但处理 / 播报时按钮全禁用。\n\n所以不会“抢答”。",
         size=8.6, color=U.MUTE, line_spacing=1.45)
    T.notes(s, """【为什么讲这个】学生自己回家做，一定会遇到“它自己跟自己说话”。

【口径】“这不是 AI 的问题，是音频回环问题 —— 硬件上的老问题。”

【演示】开着 --speak 连续问两句，让他们看到自问自答，再解释三道处理。""")

    # ------------------------------------------------------------ 29 时延
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "回答", LAB, 29)
    U.title_block(s, "1.5 秒花在哪：一次完整体验的时间账", "用户感受到的“快”，是四段耗时加起来的。")
    P.latency_rows(s, U.ML, 2.38, 10.9, [
        ("识别 · whisper base", "0.65 s", 0.65, U.BLUE, "3 秒的录音，0.4–0.8 秒出字"),
        ("检索 · 6 块向量", "0.05 s", 0.05, U.GREEN, "首次加载向量模型要 4 秒，之后可忽略"),
        ("生成 · 0.6B 模型", "0.80 s", 0.80, U.ORANGE, "回答越长越慢；换 8B 要 5 秒以上"),
        ("播报 · System.Speech", "异步", 0.0, U.RGBColor(0xC5, 0xCE, 0xDB), "后台朗读，不阻塞下一句"),
    ], row_h=0.86)
    U.hline(s, U.ML, 5.92, U.CW, U.LINE, 0.75)
    U.tx(s, U.ML, 6.02, 4.2, 0.3, "合计 ≈ 1.5 秒（不含播报）", size=10.5, color=U.INK, bold=True)
    U.tx(s, 4.9, 6.04, 7.6, 0.3, "优化顺序：先把识别和检索做稳，再考虑换更大的模型 —— 反过来通常更慢、更贵。",
         size=9, color=U.MUTE)
    T.notes(s, """【数据来源】本机实测，不是宣传值；录音 3 秒的一句话。

【提问】“想让回答更快，先动哪里？”——先动识别（tiny/更短句），最后才动模型。

【现实】产品里用户能忍受 2 秒内的等待；超过 3 秒就需要“正在查资料”这种状态提示。""")

    # ------------------------------------------------------------ 30 网页版
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "回答", LAB, 30)
    U.title_block(s, "把它变成“产品”：双击，点一下，说一句", "终端版像实验，网页版才像产品 —— 而它只需要一个 Python 文件。")
    U.tx(s, U.ML, 2.44, 5.6, 0.26, "三步启动", size=8.5, color=U.MUTE, spc=90)
    steps = [("双击 run-ui.bat", "后台起服务，11 秒后自动开浏览器"),
             ("点麦克风说一句", "说完停顿 1.1 秒自动结束，不用再点"),
             ("看答案和依据", "回答下面就是引用的原文"),
             ("也可以打字", "不想说话时，输入框一样能问")]
    yy = 2.76
    for i, (a, b) in enumerate(steps, 1):
        U.tx(s, U.ML, yy, 0.4, 0.28, f"0{i}", size=9, color=U.BLUE, bold=True, font=U.LAT)
        U.tx(s, U.ML + 0.42, yy - 0.02, 4.9, 0.28, a, size=10.5, color=U.INK, bold=True)
        U.tx(s, U.ML + 0.42, yy + 0.27, 4.95, 0.28, b, size=8.6, color=U.MUTE)
        yy += 0.66

    U.tx(s, U.ML, 5.52, 5.6, 0.26, "三个接口（看懂就能改）", size=8.5, color=U.MUTE, spc=90)
    U.rect(s, U.ML, 5.80, 5.55, 0.98, fill=U.WARM, radius=0.05)
    api_lines = ["POST /api/asr      音频 → 文字",
                 "POST /api/ask      问题 → 回答 + 引用",
                 "GET  /api/health   自检"]
    for i, ln in enumerate(api_lines):
        U.tx(s, U.ML + 0.24, 5.90 + i * 0.28, 5.2, 0.26, ln, size=7.8, color=U.INK_SOFT, font=U.MONO)

    # 真实界面截图（本机 mock 数据渲染）
    import os as _os
    from PIL import Image as _Im
    shot = _os.path.join(_os.path.dirname(_os.path.abspath(__file__)), "assets2", "ui_window.png")
    with _Im.open(shot) as _im:
        _r = _im.size[0] / _im.size[1]
    bx, by, bw = 6.45, 2.40, 5.96
    bh = bw / _r + 0.10
    U.rect(s, bx - 0.05, by - 0.05, bw + 0.10, bh + 0.10, fill=U.BLUE, alpha=0.08, radius=0.10)
    U.rect(s, bx, by, bw, bh, fill=U.PAPER, line=U.LINE, lw=0.75, radius=0.05)
    s.shapes.add_picture(shot, Inches(bx + 0.05), Inches(by + 0.05), width=Inches(bw - 0.10))

    T.notes(s, """【演示】当场双击 run-ui.bat，让全班看到浏览器弹出来 —— 这是“产品感”最强的一刻。

【追问】“它和终端版有什么不同？”——一问一答、禁按钮、停录音，这三个设计解决了回环。

【接口】不用讲 HTTP，只说“网页和后台靠三个地址说话”，够用。""")

    # ------------------------------------------------------------ 31 章节 验收
    U.section(prs, 5, "验收", "跑通只是开始：能问倒它、能解释为什么，才算学会。", "最后 · 验收与调优", 31,
              deco=(U.WAVE, 1.05, 0.10),
              stages_seen=(1, 2, 3, 4),
              note="""【换挡】“最后 8 分钟，我们来验收。”

验收不是打分，是让每个小组发现自己的产品哪里还不行。""")

    # ------------------------------------------------------------ 32 四个问题
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "验收", LAB, 32)
    U.title_block(s, "验收：四个固定问题", "前三个必须答对，第四个必须说“没有”。")
    U.kv_table(s, U.ML, 2.40, U.CW,
               ["问题", "应该答", "真实结果（实测）"],
               [["我们班周几上人工智能课？", "周二下午第二节，科创楼 302", "一致 · 相似度 0.68"],
                ["期末成绩怎么算？", "平时 40% + 期末项目 60%", "一致 · 第 3 块"],
                ["周末图书馆开门吗？", "9:00–17:00", "模型没把握 → 贴原文"],
                ["食堂几点开饭？", "资料里没有", "正确拒答 · 相似度 0.21"]],
               widths=[4.4, 4.5, 2.6], row_h=0.74, size=10.0, zebra=True,
               colors={3: U.GREEN, 2: U.BLUE})
    U.tip_band(s, U.ML, 5.86, U.CW,
               "验收只看一件事：<b>它答的每一句，都能在资料里找到出处</b>；找不到出处，它就该闭嘴。",
               color=U.BLUE, bg=U.BLUE_T, size=10.2)
    U.tx(s, U.ML, 6.50, U.CW, 0.3, "小组互测：换一个组的问题来问，答错就记下来 —— 这就是你的“错因分析”。", size=8.6, color=U.MUTE)
    T.notes(s, """【做法】四个问题投在屏幕上，每组依次问，其他组记录。

【重点】第四个问题才是关键：它必须说“资料里没有”。答对了当场鼓掌。

【收口】“一个不会说‘不知道’的 AI，是不能用的。”""")

    # ------------------------------------------------------------ 33 故障排查
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "排错", LAB, 33)
    U.title_block(s, "出问题先查哪里：一张按环节的排查表", "别一上来就重装。按链路从上往下查，90% 的问题在前三行。")
    U.kv_table(s, U.ML, 2.38, U.CW,
               ["现象", "先查这一处", "通常是"],
               [["一直不说话 / 说了没反应", "--thr 门限、麦克风编号", "环境太吵，门限被抬高"],
                ["识别全是错字", "采样率、--model", "不是 16k；或用了 tiny"],
                ["明明资料里有，它说没有", "索引、--min-score", "没重跑 --ingest；阈值太高"],
                ["答非所问", "top1 的分数与原文", "资料切太碎，或问题太绕"],
                ["回答在编", "温度、提示词", "温度高了，或没写“允许说没有”"],
                ["播报完又自己回答一遍", "回环", "用网页版；或播报时停录音"]],
               widths=[4.3, 4.2, 3.0], row_h=0.62, size=9.4, zebra=True)
    U.tx(s, U.ML, 6.30, U.CW, 0.3, "记法：<b>先看输入，再看模型</b> —— 大部分“AI 不准”，其实是录音或资料的问题。",
         size=9.5, color=U.MUTE)
    T.notes(s, """【教学价值】这张表可以贴在机房墙上。

【口径】“你们以后用任何 AI 工具，排查顺序都一样：输入对不对 → 资料对不对 → 模型对不对。”

【互动】现场制造一个故障（拔麦克风 / 改错阈值），让他们按表查。""")

    # ------------------------------------------------------------ 34 还能怎么改
    s = prs.slides.add_slide(prs.slide_layouts[6])
    U.page_frame(s, 4, "调优", LAB, 34)
    U.title_block(s, "还能怎么改：六条升级路线", "每条都只改一个地方，改完再验收一次 —— 一次只动一个变量。")
    ups = [("换更准的识别", "ggml-small.bin", "中文明显更好，慢约 3 倍", U.BLUE),
           ("换更聪明的模型", "Qwen3-1.7B / 8B", "回答更顺，内存与时间都涨", U.ORANGE),
           ("加关键词检索", "BM25 混合", "专有名词、编号类问题更稳", U.GREEN),
           ("加重排", "rerank 模型", "top3 更准，多一次小模型调用", U.BLUE),
           ("加多轮对话", "拼上文历史", "能追问，但要防上下文超长", U.ORANGE),
           ("改流式输出", "边生成边显示", "体验更快，代码改动最大", U.GREEN)]
    for i, (name, how, desc, col) in enumerate(ups):
        bx = U.ML + (i % 2) * 5.85
        by = 2.42 + (i // 2) * 1.24
        U.rect(s, bx, by, 5.55, 1.06, fill=U.PAPER, line=U.LINE, lw=0.75, radius=0.05)
        U.rect(s, bx, by, 0.05, 1.06, fill=col)
        U.tx(s, bx + 0.26, by + 0.14, 2.6, 0.28, name, size=10.5, color=U.INK, bold=True)
        U.tx(s, bx + 3.05, by + 0.16, 2.3, 0.26, how, size=7.5, color=col, font=U.MONO)
        U.tx(s, bx + 0.26, by + 0.52, 5.1, 0.4, desc, size=8.4, color=U.MUTE)
    T.notes(s, """【不要全讲】挑两条讲：换 small（最简单）和加 BM25（最实用）。

【原则】一次只改一个变量，改完跑同一组验收问题。

【收尾】“今天搭的是一个最小可用版本，剩下的每一条，都是你们可以自己试的方向。”""")

    # ------------------------------------------------------------ 35 收尾
    s = U.closing(prs, "两节课回顾", "四个开源项目，一条四秒链路", [
        "<b>输入</b>：16 kHz 的数字流，靠能量和停顿切出一句",
        "<b>识别</b>：whisper.cpp 把声音变成字，同音字靠词表救",
        "<b>检索</b>：切块 → 512 维向量 → 余弦 → 分数低就拒答",
        "<b>回答</b>：提示词两段式 + 三道保险，说不出就明说没有",
    ], "作业：把班级手册换成你自己的资料，录三个问题，交一份“答对 1 个 / 拒答 1 个 / 错因 1 条”的记录。", 35)
    T.notes(s, """【作业设计】重点在“拒答 1 个”和“错因 1 条”：说明他们真的去问倒了它、并且知道为什么。

【结束语】“这四个项目都是别人开源的，你们今天做的事，是把它们拼成一个属于自己的产品。这件事，比会调一个参数难得多。”

【延伸】想继续：把资料换成更大的、加多轮、做流式 —— 每一条都在 P34。""")

    return 35
