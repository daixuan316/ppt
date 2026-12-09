import sys, io
from pptx import Presentation
from pptx.util import Emu

path = sys.argv[1]
out = sys.argv[2]
buf = []
prs = Presentation(path)
buf.append(f"SLIDE_SIZE {Emu(prs.slide_width).inches:.2f} x {Emu(prs.slide_height).inches:.2f} in, slides={len(prs.slides)}")
for i, slide in enumerate(prs.slides, 1):
    buf.append(f"\n===== SLIDE {i} =====")
    for sh in slide.shapes:
        try:
            pos = f"({Emu(sh.left).inches:.2f},{Emu(sh.top).inches:.2f}) {Emu(sh.width).inches:.2f}x{Emu(sh.height).inches:.2f}"
        except Exception:
            pos = "?"
        if sh.has_text_frame and sh.text_frame.text.strip():
            buf.append(f"--[{sh.name}|{sh.shape_type}|{pos}]--")
            buf.append(sh.text_frame.text)
        elif sh.has_table:
            buf.append(f"--TABLE[{sh.name}|{pos}]--")
            for r in sh.table.rows:
                buf.append(" | ".join(c.text.replace("\n", " / ") for c in r.cells))
        elif sh.shape_type == 13:
            try:
                buf.append(f"--[PICTURE {sh.image.filename or sh.image.content_type} {sh.image.size} {pos}]--")
            except Exception:
                buf.append(f"--[PICTURE {pos}]--")
        else:
            buf.append(f"--[{sh.name}|{sh.shape_type}|{pos}] (no text)")
with io.open(out, "w", encoding="utf-8") as f:
    f.write("\n".join(buf))
print("wrote", out, len(buf), "lines")
