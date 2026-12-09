import sys, io
from pptx import Presentation
from pptx.util import Emu

path = sys.argv[1]
out = sys.argv[2]
prs = Presentation(path)
buf = []
def color_of(fmt):
    try:
        if fmt.type is None:
            return "-"
        if fmt.type == 1:  # solid
            c = fmt.fore_color
            if c.type == 1:
                return f"rgb:{c.rgb}"
            return f"theme:{c.theme_color}"
        return f"type{fmt.type}"
    except Exception as e:
        return "?"

for idx in [0,1,2,4,12,13,17,27,30,34,38]:
    slide = prs.slides[idx]
    buf.append(f"\n===== SLIDE {idx+1} =====")
    for sh in slide.shapes:
        buf.append(f"[{sh.name}] {sh.shape_type} pos=({Emu(sh.left).inches:.2f},{Emu(sh.top).inches:.2f}) size=({Emu(sh.width).inches:.2f}x{Emu(sh.height).inches:.2f})")
        try:
            buf.append(f"   fill={color_of(sh.fill)} line={color_of(sh.line.fill)} lw={sh.line.width.pt if sh.line.width else '-'}")
        except Exception:
            pass
        if sh.has_text_frame:
            for p in sh.text_frame.paragraphs:
                if not p.text.strip():
                    continue
                runs = []
                for r in p.runs:
                    f = r.font
                    runs.append(f"'{r.text}' font={f.name} size={f.size.pt if f.size else '-'} bold={f.bold} color={color_of(f.color)}")
                buf.append(f"   p(align={p.alignment}, space={p.space_after.pt if p.space_after else '-'}) " + " | ".join(runs))
        if sh.has_table:
            tbl = sh.table
            buf.append(f"   TABLE rows={len(tbl.rows)} cols={len(tbl.columns)} colwidths={[round(Emu(c.width).inches,2) for c in tbl.columns]}")
            for ri, row in enumerate(tbl.rows):
                buf.append(f"     row{ri} h={Emu(row.height).inches:.2f}")
                for ci, cell in enumerate(row.cells):
                    fills = color_of(cell.fill)
                    txt = cell.text.replace("\n"," / ")
                    buf.append(f"       c{ci} fill={fills} text='{txt[:40]}'")

with io.open(out,"w",encoding="utf-8") as f:
    f.write("\n".join(buf))
print("wrote", len(buf))
