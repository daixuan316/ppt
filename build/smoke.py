# -*- coding: utf-8 -*-
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
import theme as T

prs = Presentation()
prs.slide_width = Inches(T.W)
prs.slide_height = Inches(T.H)

# 1 封面
s = T.slide_cover(prs,
    "GITHUB 开源 AI 项目 · 第一节课",
    "AI 能看见、\n能听见、能说话",
    "今天不写代码，只做三件事：让它看见你、听懂你、然后回答你。\n最后再告诉你一件更重要的事。",
    [("4 个", "现场实验"), ("0 行", "要写的代码"), ("断网", "也能跑")])
T.notes(s, "开场 30 秒，不讲概念。")

# 2 内容页
s = prs.slides.add_slide(prs.slide_layouts[6])
T.page_frame(s, "课程地图 · 40 分钟", "AI 开源项目 · 第 1 课时", 2)
T.title_block(s, "今天只做三件事", "每件事都有一个现场实验，你只需要观察。")
T.list_rows(s, T.ML, 2.28, 7.4, [
    ("<b>让它看见</b> —— 摄像头对着教室，它实时框出每个人", "YOLO · 3 行代码，CPU 就能实时"),
    ("<b>让它听见</b> —— 你随便说一句话，三秒后变成文字", "whisper.cpp · base 模型 142MB，离线"),
    ("<b>让它说话</b> —— 同一个问题，两个脑容量不同的模型", "ollama · 0.6B vs 8B"),
    ("<b>它会一本正经地编答案</b> —— 这比前三条都重要", "幻觉 · 今天最该记住的一件事"),
], row_h=0.98)
T.rect(s, 9.0, 2.28, 3.42, 3.9, fill=T.WARM, radius=0.1)
T.tx(s, 9.28, 2.56, 2.9, 0.3, "核心一句话", size=10, color=T.ORANGE, bold=True, spc=120)
T.tx(s, 9.28, 2.96, 2.86, 2.8, "AI 不是魔法，\n它是在数据里\n找规律。", size=25, color=T.INK, bold=True, line_spacing=1.35)
T.hline(s, 9.28, 5.72, 1.2, T.ORANGE, 1.75)
T.tx(s, 9.28, 5.86, 2.9, 0.3, "记这一句就够", size=10.5, color=T.MUTE)

# 3 章节页
T.slide_section(prs, "01", "看见", "它到底是怎么从一堆像素里，认出“这是个人”的？", "第一件事", 7)

out = os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", ".tmp", "smoke.pptx")
out = os.path.abspath(out)
prs.save(out)
print("saved", out)
