# -*- coding: utf-8 -*-
"""组装 44 页深色版课件（新链路口径）。"""
import os
import sys

HERE = os.path.dirname(os.path.abspath(__file__))
sys.path.insert(0, HERE)

from pptx import Presentation          # noqa: E402
from pptx.util import Inches           # noqa: E402

import deck3_theme as T                # noqa: E402
import deck3_pages1 as A               # noqa: E402
import deck3_pages2 as B               # noqa: E402

PAGES = [
    A.p01, A.p02, A.p03, A.p04, A.p05, A.p06, A.p07, A.p08, A.p09, A.p10,
    A.p11, A.p12, A.p13, A.p14, A.p15, A.p16, A.p17, A.p18, A.p19, A.p20,
    A.p21, A.p22,
    B.p23, B.p24, B.p25, B.p26, B.p27, B.p28, B.p29, B.p30, B.p31, B.p32,
    B.p33, B.p34, B.p35, B.p36, B.p37, B.p38, B.p39, B.p40, B.p41, B.p42,
    B.p43, B.p44,
]


def main():
    prs = Presentation()
    prs.slide_width = Inches(T.W)
    prs.slide_height = Inches(T.H)
    for fn in PAGES:
        fn(prs)
    cp = prs.core_properties
    cp.title = "AI 学生服务台 · 一句话进来，一条能核验的答复出去"
    cp.subject = "语音 → SKILL → Function Calling → MCP/CLI → 事实 → 答复 → 守门"
    cp.author = "课堂课件"
    cp.comments = "44 页，两次课；每页带讲稿备注。视觉精修版。"
    out = os.path.join(T.ROOT, "AI学生服务台_两次课_44页_深色精修版_v4.pptx")
    prs.save(out)
    print("saved", out, "slides", len(prs.slides._sldIdLst))


if __name__ == "__main__":
    main()
