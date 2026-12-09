# -*- coding: utf-8 -*-
"""组装完整课件。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches
import theme as T

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def main():
    import l1, l2
    prs = Presentation()
    prs.slide_width = Inches(T.W)
    prs.slide_height = Inches(T.H)

    n1 = l1.build(prs)
    n2 = l2.build(prs)

    cp = prs.core_properties
    cp.title = "AI 能看见、能听见、能说话 · 做一个属于我们班的 AI"
    cp.subject = "GitHub 开源 AI 项目 · 两节 40 分钟课堂实操"
    cp.author = "课堂课件"
    cp.comments = "配套《教学方案》，35 页，每页含讲稿备注。"

    out = os.path.join(ROOT, "AI开源项目实操课-课堂演示.pptx")
    prs.save(out)
    print("saved", out, "slides=", len(prs.slides.__iter__.__self__._sldIdLst), n1, n2)


if __name__ == "__main__":
    main()
