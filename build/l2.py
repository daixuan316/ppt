# -*- coding: utf-8 -*-
"""第二节课：做一个属于我们班的 AI（第 22–35 页）"""
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import theme as T
import parts as P

LAB = "AI 开源项目 · 第 2 课时"


def build(prs):
    # ------------------------------------------------------------ 22 封面
    s = T.slide_cover(
        prs,
        "第二节课 · 40 分钟 · 动手为主",
        "做一个\n属于我们班的 AI",
        "上一节我们“用”AI。这一节，让它只懂我们班的事 ——\n而且你会发现，难的不是模型，是资料。",
        [("0 行", "方案 A 的代码"), ("5 步", "装完就能用"), ("真实", "可验收的任务")],
        top_right="GITHUB 开源 AI 项目 · 第二节课",
    )
    T.notes(s, """【衔接】"上节课最后一句话是：它会编。今天我们就来解决'编'这个问题——不是让它更聪明，而是给它资料。"

【开场提问】"如果我让 ChatGPT 回答'我们班周几上 AI 课'，它会怎么答？"——学生一般会笑：它不知道。顺势问：为什么不知道？”
""")

    # ------------------------------------------------------------ 23 任务卡
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "今天的任务", LAB, 23)
    T.title_block(s, "任务卡：让它读懂我们的手册", "一个具体、可验收的小目标，比“学 AI”有用得多。")
    P.task_card(s, T.ML, 2.28, T.CW, [
        ("输入", "一份真实资料：课程手册 / 社团章程 / 课本一章", "课前老师已转成文字版 PDF，放在共享文件夹"),
        ("输出", "一个能回答“我们班的事”的问答机器人", ""),
        ("验收", "它的每个回答，都能点开看到出处", "没有出处的答案，在学习和工作里都不能用"),
        ("加分", "问到资料里没有的内容，它会老实说“资料里没有”", ""),
    ], "交付物：一个能被同学当场提问、并且经得起追问的机器人。")
    T.notes(s, """【为什么要强调"出处"】这是把学生从"AI 用户"变成"AI 审阅者"的关键动作。没有出处的 AI 答案，在学习和工作里都不能用。

【准备】老师课前把课程手册转成 PDF 或 txt 放到共享文件夹。学生用自己的资料也行，但要提醒：不要用含个人隐私的文件。”
""")

    # ------------------------------------------------------------ 24 为什么答不出
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "问题定位", LAB, 24)
    T.title_block(s, "为什么它答不出我们班的事？", "不是它笨，是它<b>没见过</b>。参数里没有的东西，它只能靠猜 —— 而猜，就是编。")
    T.list_rows(s, T.ML, 2.52, 5.9, [
        ("它的训练数据是公开语料，截止到某个时间点", ""),
        ("我们班的课表、手册、内部通知，从来没上过网", ""),
        ("你越追问，它越会“补细节”，编得越像真的", ""),
        ("<b>结论：知识不在模型里，就给它送进去</b>", ""),
    ], row_h=0.95)
    P.gap_visual(s, 6.95, 2.40, 5.45)
    T.notes(s, """【关键概念】区分两种"知识"：模型参数里的知识（通用、模糊、会过期）与外部资料里的知识（具体、准确、可更新）。

【追问】"那为什么不干脆把资料都训练一遍？"——一次训练几十万美元，而且资料一改就得重训。所以才有 RAG。”
""")

    # ------------------------------------------------------------ 25 章节 RAG
    T.slide_section(prs, "RAG", "检索增强生成", "Retrieval-Augmented Generation：先查资料，再回答。", "解决办法", 25,
                    outline=[(26, "其实只有三步"), (27, "动手 ①：AnythingLLM"),
                             (28, "对比实验：喂 vs 不喂"), (29, "三招识别“它在编”")],
                    top_right="LESSON 02 · 做一个属于我们班的 AI", num_size=104,
                    note="""【换挡页】上一页刚问完“为什么它答不出我们班的事”，这一页给答案：不是让它更聪明，是给它资料。

先把 RAG 三个字母念出来，再补一句：“英文很唬人，其实就是开卷考试。”然后进入三步拆解。""")

    # ------------------------------------------------------------ 26 RAG 三步
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "原理 · 只有三步", LAB, 26)
    T.title_block(s, "其实只有三步，一点都不神秘", "把“开卷考试”这个比喻讲透，学生就懂了 —— 考前先把书翻到相关那几页，再动笔。")
    steps = [
        ("01", "切块存起来", "资料切成小段，每段算一个“数字指纹”（向量）", "资料 → 数字指纹"),
        ("02", "检索", "你的问题也算一个指纹，找出最像的几段", "问题 → 最相近的几段"),
        ("03", "拼装", "把这几段和问题一起塞给模型 ——“看着资料回答”", "资料 + 问题 → 回答"),
    ]
    for i, (n, name, d, flow) in enumerate(steps):
        cx = T.ML + i * 3.85
        T.rect(s, cx, 2.46, 3.62, 2.34, fill=T.PAPER, line=T.LINE, lw=0.75, radius=0.07)
        T.tx(s, cx + 0.28, 2.66, 0.6, 0.3, n, size=11, color=T.ORANGE, bold=True, font=T.LAT, spc=40)
        T.tx(s, cx + 0.28, 2.94, 3.05, 0.36, name, size=17, color=T.INK, bold=True)
        T.tx(s, cx + 0.28, 3.42, 3.05, 0.8, d, size=10.5, color=T.INK_SOFT, line_spacing=1.45)
        T.hline(s, cx + 0.28, 4.34, 3.06, T.LINE, 0.75)
        T.tx(s, cx + 0.28, 4.46, 3.06, 0.24, flow, size=8, color=T.FAINT, font=T.MONO, spc=30)

    T.rect(s, T.ML, 5.16, T.CW, 0.86, fill=T.ORANGE_T, radius=0.06)
    T.rect(s, T.ML, 5.16, 0.05, 0.86, fill=T.ORANGE)
    T.tx(s, T.ML + 0.34, 5.16, T.CW - 0.6, 0.86,
         "模型还是那个模型，只是<b>开卷了</b> —— 考得好不好，取决于翻书翻得准不准。",
         size=13, color=T.INK, anchor=MSO_ANCHOR.MIDDLE)
    T.tx(s, T.ML, 6.24, T.CW, 0.3, "如果资料切得不好、问题问得太绕，检索就会失败 —— 它又会开始编。所以 RAG 不是万能的。",
         size=9.5, color=T.MUTE)
    T.notes(s, """【比喻】开卷考试。闭卷靠背（参数），开卷靠翻书（检索）。翻书翻得准，答案就准；翻错页，答案就错。

【难点预告】"如果资料切得不好，或者问题问得太绕，检索就会失败——这时它又开始编。所以 RAG 只是把'编'的概率降低了。"

【板书】资料 → 切块 → 向量 → 检索 → 拼提示词 → 模型回答。”
""")

    # ------------------------------------------------------------ 27 动手①
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "动手 ① · 0 行代码", LAB, 27)
    T.title_block(s, "装一个，5 步就能用", "AnythingLLM 有桌面安装包，Windows 双击即可，不需要 Docker、不需要命令行。", lead_size=14.5)
    steps = [
        ("下载桌面版并安装（约 300 MB，离线包可提前拷）", "anythingllm.com → Download for Windows"),
        ("设置里把模型选成 <b>Ollama</b>，指向 <code>127.0.0.1:11434</code>", "这样断网也能用；有 API Key 也可以填在线的"),
        ("新建一个 Workspace，起名叫“我们班”", "一个 Workspace = 一套独立的知识库"),
        ("把课程手册拖进去，等它变成“已嵌入”", "第一次会下载一个小的向量模型（约 100 MB）"),
        ("开始提问 —— 注意回答下方会列出引用了哪几段", "点开引用，这是本节课的高潮"),
    ]
    cy = 2.42
    for i, (a, b) in enumerate(steps, 1):
        T.rect(s, 0.9, cy + 0.02, 0.34, 0.34, fill=T.ORANGE, radius=0.17)
        T.tx(s, 0.9, cy + 0.02, 0.34, 0.34, str(i), size=10, color=T.PAPER, bold=True, font=T.LAT,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
        T.tx(s, 1.44, cy - 0.04, 5.9, 0.34, a, size=13, color=T.INK, line_spacing=1.3)
        T.tx(s, 1.44, cy + 0.38, 5.9, 0.3, b, size=9.5, color=T.MUTE)
        T.hline(s, 0.9, cy + 0.80, 6.55, T.LINE, 0.75)
        cy += 0.88

    T.rect(s, 7.85, 2.38, 4.58, 3.92, fill=T.WARM, radius=0.08)
    T.tx(s, 8.12, 2.58, 3.2, 0.24, "巡场要盯的三件事", size=9, color=T.ORANGE, bold=True, spc=120)
    issues = [("模型没连上", "Ollama 服务没启动（最常见）"),
              ("PDF 是扫描件", "文字提取不出来，换文字版"),
              ("嵌入模型卡住", "课前预下载，或临时切 API 版")]
    cy = 2.98
    for a, b in issues:
        T.rect(s, 8.12, cy + 0.11, 0.16, 0.02, fill=T.ORANGE)
        T.tx(s, 8.40, cy, 3.8, 0.28, a, size=11, color=T.INK, bold=True)
        T.tx(s, 8.40, cy + 0.28, 3.85, 0.28, b, size=9, color=T.MUTE)
        cy += 0.74
    T.hline(s, 8.12, 5.42, 4.05, T.LINE, 0.75)
    T.tx(s, 8.12, 5.56, 4.05, 0.6, "机房网络差？改成老师演示 + 学生两人一组出题，不要硬等。", size=9, color=T.INK_SOFT,
         line_spacing=1.4)
    T.notes(s, """【课堂节奏】这 8 分钟是学生动手时间。老师巡场，重点解决三个问题：模型没连上（Ollama 服务没启动，最常见）、PDF 是扫描件（提取不出文字）、嵌入模型下载卡住（课前预下载）。

【提示】如果机房网络差，改为"老师演示 + 学生两人一组讨论问题"，不要硬等。”
""")

    # ------------------------------------------------------------ 28 对比实验
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "对比实验 · 全课高潮", LAB, 28)
    T.title_block(s, "喂 vs 不喂，差别在这里", "同一个问题，问两次：一次关掉知识库，一次打开。让学生自己说出差别。")
    y = 2.44
    cols = [4.30, 3.60, 3.63]
    heads = ["你问它", "没喂资料（闭卷）", "喂了资料（开卷）"]
    T.rect(s, T.ML, y, T.CW, 0.52, fill=T.INK, radius=0.04)
    cx = T.ML
    for hd, cw in zip(heads, cols):
        T.tx(s, cx + 0.26, y, cw - 0.4, 0.52, hd, size=9.5, color=T.PAPER, bold=True, anchor=MSO_ANCHOR.MIDDLE,
             spc=40)
        cx += cw
    y += 0.62
    rows = [
        ("我们班周几上 AI 课？", "编一个像样的答案", "手册第 3 页：每周二下午"),
        ("期末成绩怎么算？", "“通常由平时和期末组成…”", "手册第 7 页：平时 40% + 期末 60%"),
        ("手册里没写的呢？", "继续编，语气很正常", "“资料中没有相关信息”"),
    ]
    for q, bad, good in rows:
        T.tx(s, T.ML + 0.26, y + 0.16, cols[0] - 0.4, 0.4, q, size=12.5, color=T.INK, bold=True)
        T.rect(s, T.ML + cols[0], y, cols[1], 0.86, fill=T.RED_T, radius=0.04)
        T.tx(s, T.ML + cols[0] + 0.24, y, cols[1] - 0.4, 0.86, bad, size=10.5, color=T.RED,
             anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.3)
        T.rect(s, T.ML + cols[0] + cols[1], y, cols[2], 0.86, fill=T.GREEN_T, radius=0.04)
        T.tx(s, T.ML + cols[0] + cols[1] + 0.24, y, cols[2] - 0.4, 0.86, good, size=10.5, color=T.GREEN,
             anchor=MSO_ANCHOR.MIDDLE, line_spacing=1.3)
        y += 0.96

    T.tx(s, T.ML, 6.10, T.CW, 0.34,
         "同一个模型、同一个问题，唯一的区别是我们给了它资料 —— AI 应用的竞争力，往往不在模型，在数据和检索质量。",
         size=10, color=T.INK_SOFT)
    T.tx(s, T.ML, 6.52, T.CW, 0.3, "AnythingLLM 卡住时，用课件里那个离线版对比页，30 秒跑完同样的四步。",
         size=9, color=T.MUTE)
    T.notes(s, """【全课最有说服力的一页】一定要让学生亲眼看"闭卷时它编得多像真的"。

【离线版】课件 P28 的橙色按钮 → labs/rag-compare.html：① 闭卷问一次（答"周三上午"，没有引用）→ ② 上传《课程手册》.pdf，看切块与向量 → ③ 同一个问题再问（答"周二下午第 7、8 节"，列出第 3 页）→ ④ 点"看原文"，右侧翻到第 3 页并高亮。用的是本机 Ollama 同一个小模型，检索是真实计算的。

【收口】"所以 AI 应用的核心竞争力，往往不在模型，在数据和检索质量。"【延伸】这也是为什么企业做 AI，第一件事往往是"整理文档"。”
""")

    # ------------------------------------------------------------ 29 三招
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "关键技能", LAB, 29)
    T.title_block(s, "三招识别“它在编”", "这套方法，比记住任何工具名都有用 —— 而且能迁移到所有 AI 工具。")
    items = [
        ("看引用", "能不能点开、页码对不对、原文真的这么写吗", "例：点开 [第 3 页] 对照原文"),
        ("问细节", "让它给出处、给原文、给日期 —— 编的东西经不起追问", "例：“哪一页？把原文抄一遍”"),
        ("交叉验证", "换个模型问同一个问题，两个都编一样的概率很低", "例：本地 Ollama 问一次，在线模型再问一次"),
    ]
    for i, (t, d, ex) in enumerate(items):
        cx = T.ML + i * 3.85
        T.rect(s, cx, 2.46, 3.62, 2.34, fill=T.PAPER, line=T.LINE, lw=0.75, radius=0.07)
        T.tx(s, cx + 0.30, 2.66, 0.6, 0.3, f"0{i+1}", size=11, color=T.ORANGE, bold=True, font=T.LAT)
        T.tx(s, cx + 0.30, 2.96, 3.0, 0.36, t, size=18, color=T.INK, bold=True)
        T.tx(s, cx + 0.30, 3.46, 3.02, 0.86, d, size=11, color=T.INK_SOFT, line_spacing=1.5)
        T.hline(s, cx + 0.30, 4.30, 3.02, T.LINE, 0.75)
        T.tx(s, cx + 0.30, 4.42, 3.04, 0.28, ex, size=8, color=T.FAINT, font=T.MONO, line_spacing=1.3)
    T.rect(s, T.ML, 5.16, T.CW, 0.86, fill=T.WARM, radius=0.06)
    T.tx(s, T.ML + 0.34, 5.16, T.CW - 0.6, 0.86,
         "养成一个习惯：<b>凡是能查到的事实，都不要只信它一次。</b>",
         size=13, color=T.INK, anchor=MSO_ANCHOR.MIDDLE)
    T.tx(s, T.ML, 6.30, T.CW, 0.3, "活动：让一个学生出题 ——“手册里确实有、但很少人注意的细节”，用两种方式各问一次。", size=9.5, color=T.MUTE)
    T.notes(s, """【活动】现场让一个学生出题："问一个我们班手册里确实有、但很少人注意的细节。"然后用两种方式各问一次，对比引用。

【价值】这三招可以迁移到所有 AI 工具：写作、编程、查资料。”
""")

    # ------------------------------------------------------------ 30 动手②
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "动手 ② · 看得见的流程", LAB, 30)
    T.title_block(s, "换一个工具，看清里面发生了什么",
                  "AnythingLLM 把细节藏起来了；Dify 把它们摊开在画布上 —— 拖拽连线，就能看懂 RAG 的每一步。", lead_size=14.5)
    steps = [
        ("docker 起一个 Dify（或直接用老师的演示环境）", "docker compose up -d，浏览器打开 localhost"),
        ("新建“知识库”，上传同一份手册，看它自动切块", "能看到每一块的字数、切在哪 —— 这一步最直观"),
        ("新建“聊天助手”，把知识库挂上去", "脑子里要有那张图：问题 → 检索 → 拼装 → 回答"),
        ("点“调试”，看它这次到底检索到了哪几段", "这就是可解释性：你能看到它“看了什么才这么答”"),
    ]
    cy = 2.62
    for i, (a, b) in enumerate(steps, 1):
        T.tx(s, 0.9, cy, 0.4, 0.3, f"0{i}", size=10, color=T.ORANGE, bold=True, font=T.LAT)
        T.tx(s, 1.38, cy - 0.04, 5.7, 0.34, a, size=13, color=T.INK, line_spacing=1.3)
        T.tx(s, 1.38, cy + 0.38, 5.7, 0.3, b, size=9.5, color=T.MUTE)
        T.hline(s, 0.9, cy + 0.80, 6.2, T.LINE, 0.75)
        cy += 0.86

    T.tx(s, 7.45, 2.44, 3.6, 0.24, "画布上就这三块", size=9, color=T.ORANGE, bold=True, spc=120)
    P.mini_flow(s, 7.45, 2.78, 4.98, [("01", "知识库 / 切块"), ("02", "聊天助手 / 检索"), ("03", "调试 / 看引用")], h=0.62, gap=0.24)
    T.tx(s, 7.45, 5.30, 4.98, 0.7, "从“黑盒产品”到“可视流程”，认知层级完全不同。学生会说：原来就这么几步。",
         size=9.5, color=T.INK_SOFT, line_spacing=1.45)
    T.notes(s, """【价值】从"黑盒产品"到"可视流程"，认知层级完全不同。学生看完会说"原来就这么几步"。

【如果没时间】只演示"知识库自动切块"那一步，30 秒，冲击力很强：一份 PDF 被切成几十块，每块带编号。

【对比】AnythingLLM = 买现成的；Dify = 自己搭。产品经理和工程师的分工，大概就是这个区别。”
""")

    # ------------------------------------------------------------ 31 30 行代码
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "进阶 · 有基础的同学", LAB, 31)
    T.title_block(s, "30 行代码，自己造一个助教", "不需要框架，Gradio + Ollama 就够。改一行提示词，它就换一个身份。", lead_size=14.5)
    code_bottom = T.code_panel_src(s, T.ML, 2.36, 7.55, 3.42, """
import gradio as gr
from ollama import chat

# ← 这一行是“人格开关”，课堂活动就改这里
SYSTEM = "你是一位耐心的初中数学老师。回答不超过 100 字，先给思路，再给答案。"

def reply(msg, history):
    messages = [{"role": "system", "content": SYSTEM}] + history \\
             + [{"role": "user", "content": msg}]
    return chat(model="qwen3:0.6b", messages=messages)["message"]["content"]

gr.ChatInterface(reply, title="我们班的 AI 助教").launch()
""", title="app.py", size=9.6, fit=True)

    T.rect(s, 8.75, 2.36, 3.68, code_bottom - 2.36, fill=T.WARM, radius=0.08)
    T.tx(s, 9.00, 2.54, 3.2, 0.24, "全班一起改这一行", size=9, color=T.ORANGE, bold=True, spc=100)
    ex = ["你是一位严格的英语老师，只回答英文",
          "你是一位苏格拉底式的老师，从不直接给答案",
          "你是一位小学二年级学生，用幼稚的语气"]
    cy = 2.92
    for e in ex:
        T.tx(s, 9.00, cy, 0.2, 0.26, "·", size=12, color=T.ORANGE, bold=True)
        T.tx(s, 9.24, cy - 0.02, 2.98, 0.62, e, size=9.5, color=T.INK_SOFT, line_spacing=1.4)
        cy += 0.66
    T.hline(s, 9.00, code_bottom - 0.78, 3.2, T.LINE, 0.75)
    T.tx(s, 9.00, code_bottom - 0.64, 3.2, 0.3, "改完 → 点 Run → 问同一个问题，感受差别", size=8,
         color=T.FAINT, font=T.MONO)
    T.tx(s, 8.75, code_bottom + 0.22, 3.7, 0.3, "代码一行没变，为什么它变成了另一个人？", size=10, color=T.INK, bold=True)
    T.tx(s, 8.75, code_bottom + 0.54, 3.7, 0.3, "因为提示词变成了它这次“猜下一个词”的上下文。", size=9, color=T.MUTE)
    T.notes(s, """【课堂活动 —— 全班一起改 SYSTEM 这一行】改成"严格的英语老师，只回答英文"、改成"苏格拉底式老师，从不直接给答案"、改成"小学二年级学生"。

【提问】"代码一行没变，为什么它变成了另一个人？"——因为提示词变成了它这次"猜下一个词"的上下文。这就是提示词工程的本质。

【注意】0.6B 模型对提示词的服从度较弱，效果不明显是正常的；有 8B 更好。”
""")

    # ------------------------------------------------------------ 32 提示词
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "一项通用能力", LAB, 32)
    T.title_block(s, "提示词工程不是玄学，是“把要求说清楚”", "同一件事，说清楚和说不清楚，结果差很远。")
    rows = [
        ("ROLE", "给角色", "你是谁：老师 / 审稿人 / 面试官"),
        ("FORMAT", "给格式", "用表格、分三点、不超过 100 字"),
        ("EXAMPLE", "给例子", "照着这个风格写（few-shot）"),
        ("LIMIT", "给限制", "不知道就说不知道，别编"),
        ("ORDER", "给顺序", "把最重要的要求放在最后"),
    ]
    cy = 2.44
    for i, (code, name, d) in enumerate(rows):
        T.tx(s, 0.9, cy - 0.02, 1.4, 0.26, code, size=9, color=T.FAINT, font=T.MONO, spc=80)
        T.tx(s, 2.42, cy - 0.08, 2.4, 0.34, name, size=15, color=T.INK, bold=True)
        T.tx(s, 5.05, cy - 0.04, 7.3, 0.34, d, size=13, color=T.INK_SOFT)
        if i < len(rows) - 1:
            T.hline(s, 0.9, cy + 0.58, T.CW, T.LINE, 0.75)
        cy += 0.80
    T.tx(s, T.ML, 6.58, T.CW, 0.3, "练习：把“帮我写一篇关于环保的作文”改写成一条高质量提示词，全班一起改，看输出怎么变。",
         size=9.5, color=T.MUTE)
    T.notes(s, """【活动】把"帮我写一篇关于环保的作文"改写成一条高质量提示词，全班一起改，看输出质量的变化。

【收口】"提示词写得好，说明你想得清楚。它不是技巧，是表达能力的延伸。”
""")

    # ------------------------------------------------------------ 33 生成式创作
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "另一个方向", LAB, 33)
    T.title_block(s, "不只文字：图片、声音、视频", "这些项目都能本地跑，但需要显卡 —— 今天先看效果，原理以后再说。")
    cards = [
        ("ComfyUI", "150k", "节点式出图", "把“文生图”拆成流水线：编码 → 采样 → 解码，每一步都能改。"),
        ("GPT-SoVITS", "64k", "1 分钟克隆声音", "给它一分钟录音，就能用那个声音读任何文字。效果惊人，风险也惊人。"),
        ("MoneyPrinterTurbo", "148k", "一句话出短视频", "文案、配音、素材、字幕全自动。演示“AI 流水线”最直观。"),
        ("Qwen-Image", "8.5k", "国产开源生图", "中文提示词理解好，阿里开源，可商用。"),
    ]
    for i, (n, st, tag, d) in enumerate(cards):
        cx = T.ML + (i % 2) * 5.92
        cy = 2.42 + (i // 2) * 1.90
        T.card(s, cx, cy, 5.62, 1.70, n, st, tag, d)
    T.rect(s, T.ML, 6.18, T.CW, 0.44, fill=T.RED_T, radius=0.04)
    T.tx(s, T.ML + 0.26, 6.18, T.CW - 0.5, 0.44, "越是这种东西，越要讲清边界：声音克隆已被用于电信诈骗，换脸已经出现在新闻里。",
         size=9.5, color=T.RED, anchor=MSO_ANCHOR.MIDDLE)
    T.notes(s, """【演示策略】有显卡就现场跑 ComfyUI 出图（30 秒一张）；没显卡就放一段录屏。

【必备的一段话】"越是这种东西，越要讲清边界：声音克隆已经被用来做电信诈骗，视频换脸已经在新闻里出现过。这不是技术问题，是使用者的选择。”
""")

    # ------------------------------------------------------------ 34 三条红线
    s = prs.slides.add_slide(prs.slide_layouts[6])
    T.page_frame(s, "必须讲的", LAB, 34)
    T.title_block(s, "用之前，先知道三条红线", "技术没有价值观，但使用技术的人必须有。")
    cols = [("版权", "训练数据、生成结果的归属，法律还在追赶；商用要格外小心"),
            ("真实性", "声音克隆、换脸、伪造截图 ——“有图有真相”已经不成立了"),
            ("标识", "AI 生成的内容应当标注；很多学校已把它写进作业规范")]
    for i, (t, d) in enumerate(cols):
        cx = T.ML + i * 3.90
        T.hline(s, cx, 2.54, 3.55, T.INK, 1.0)
        T.tx(s, cx, 2.72, 3.5, 0.28, f"0{i+1}", size=9.5, color=T.ORANGE, bold=True, font=T.LAT, spc=40)
        T.tx(s, cx, 3.02, 3.5, 0.4, t, size=22, color=T.INK, bold=True)
        T.tx(s, cx, 3.66, 3.42, 1.6, d, size=11.5, color=T.INK_SOFT, line_spacing=1.6)
    T.rect(s, T.ML, 5.34, T.CW, 1.12, fill=T.INK, radius=0.06)
    T.tx(s, T.ML + 0.40, 5.34, T.CW - 0.8, 1.12,
         "对你个人最实际的一条：用 AI 写作业，你要能解释每一句话。\nAI 让“产出”变便宜了，所以“判断力”变贵了。",
         size=12, color=T.PAPER, line_spacing=1.6, anchor=MSO_ANCHOR.MIDDLE)
    T.notes(s, """【不要回避】这页不要讲成"思想品德课"。用具体案例：有学生用 AI 生成论文被识别（不是查 AI，是查"没有过程"）；有公司用 AI 生成图片商用被起诉。

【落点】"AI 让'产出'变便宜了，所以'判断力'变贵了。”
""")

    # ------------------------------------------------------------ 35 回顾
    s = T.slide_closing(prs, "回顾 · 两节课", "从“用 AI”到“做一个 AI”", [
        "课 1：它能<b>看</b>、能<b>听</b>、能<b>说</b> —— 本质都是在数字里找规律",
        "课 1：它给的是<b>概率</b>，所以会编 —— 重要的事要核对来源",
        "课 2：知识不在模型里，就<b>给它送进去</b> —— 这就是 RAG",
        "课 2：同一个模型，<b>资料和提示词</b>决定了它是不是“我们班的 AI”",
    ], "作业：给你的社团 / 班级做一个问答机器人，下周带来演示 3 分钟。要求：说出一个它答对的、一个它答错的。", 35)
    T.notes(s, """【最后的作业设计】重点在"说出它答错的一个"——这要求学生真的去测试、去审阅，而不是交一个能跑的玩具。

【后续路线】datawhalechina/hello-agents（从零构建智能体）、mlabonne/llm-course（完整学习路线图）、karpathy/nanoGPT（亲手训一个 GPT）。

【结束语】"这两节课我们没有写很多代码。但你们见过了 AI 的三种感官、它的撒谎方式、以及怎么把一个通用模型改造成只属于你们的东西。剩下的，是你们自己的事了。”
""")

    return 35
