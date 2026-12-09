# -*- coding: utf-8 -*-
"""组装「语音问答全链路」课件。"""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from pptx import Presentation
from pptx.util import Inches
import theme as T

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.dirname(HERE)


def main():
    import v1, v2
    prs = Presentation()
    prs.slide_width = Inches(T.W)
    prs.slide_height = Inches(T.H)
    v1.build(prs)
    v2.build(prs)

    cp = prs.core_properties
    cp.title = "一条语音的四秒旅程 · AI 语音问答全链路"
    cp.subject = "麦克风 → 语音识别 → 向量检索 → 本地大模型 → 语音播报"
    cp.author = "课堂课件"
    cp.comments = "35 页，每页含讲稿备注；配套《教学方案》。"

    out = os.path.join(ROOT, "AI语音问答全链路-课堂演示-优化版.pptx")
    prs.save(out)
    print("saved", out, "slides=", len(prs.slides._sldIdLst))


if __name__ == "__main__":
    main()
