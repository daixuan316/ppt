# -*- coding: utf-8 -*-
import sys, json, io
from pptx import Presentation
from pptx.util import Pt

sys.stdout.reconfigure(encoding='utf-8')
path = sys.argv[1] if len(sys.argv) > 1 else 'AI学生服务台_两次课_44页_深色版.pptx'
prs = Presentation(path)

def runs_of(shape):
    out = []
    if not shape.has_text_frame:
        return out
    for p in shape.text_frame.paragraphs:
        for r in p.runs:
            t = r.text.strip()
            if not t:
                continue
            sz = r.font.size.pt if r.font.size else 0
            out.append((t, sz))
    return out

slides = []
for i, s in enumerate(prs.slides, 1):
    runs = []
    for sh in s.shapes:
        if sh.shape_type == 6 or sh.width is None:  # group
            try:
                for sub in sh.shapes:
                    runs += [(t, sz) for t, sz in runs_of(sub)]
                continue
            except Exception:
                pass
        runs += runs_of(sh)
    sizes = sorted({sz for _, sz in runs if sz > 0}, reverse=True)
    top = sizes[0] if sizes else 0
    title = ''.join(t for t, sz in runs if sz == top)
    body = [f'{t}@{sz:g}' for t, sz in runs if sz != top]
    slides.append({'page': i, 'title': title, 'top': top, 'body': body,
                   'n': len(runs)})

for s in slides:
    print(f"--- P{s['page']:02d}  [{s['top']:g}pt] {s['title']}")
    print('    ' + ' / '.join(s['body'][:24]))

with io.open('_outline_raw.json', 'w', encoding='utf-8') as f:
    json.dump(slides, f, ensure_ascii=False, indent=1)
print('TOTAL', len(slides))
