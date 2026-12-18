"""Apply header, wording and certification corrections to the Tulane PM/AI resume PDF,
keeping the original layout. Re-set lines use Caladea (metric-compatible with Cambria)."""
import sys, pymupdf
SRC, OUT = sys.argv[1], sys.argv[2]
FD = "/usr/share/fonts/truetype/crosextra/"
FONTS = {"Cambria": ("cal", FD+"Caladea-Regular.ttf"), "Cambria-Bold": ("calb", FD+"Caladea-Bold.ttf"), "Cambria-Italic": ("cali", FD+"Caladea-Italic.ttf")}
MEAS = {k: pymupdf.Font(fontfile=v[1]) for k, v in FONTS.items()}
d = pymupdf.open(SRC)

def lines(pg):
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            yield l

def put(pg, x, y, text, font="Cambria", size=11):
    name, path = FONTS[font]
    pg.insert_text((x, y), text, fontname=name, fontfile=path, fontsize=size, color=(0, 0, 0))

# ---- page 1: three single-line replacements
p = d[0]; todo = []
for l in lines(p):
    t = "".join(s["text"] for s in l["spans"]); s0 = l["spans"][0]
    if "816.835.9828" in t:
        new = t.replace(" | 816.835.9828", "").strip()
        cx = (l["bbox"][0] + l["bbox"][2]) / 2
        todo.append((l["bbox"], cx - MEAS["Cambria"].text_length(new, 11) / 2, s0["origin"][1], new))
    elif ">1,000+" in t:
        todo.append((l["bbox"], s0["origin"][0], s0["origin"][1], t.replace("and  >1,000+", "and >1,000").rstrip()))
    elif "Claudel" in t:
        todo.append((l["bbox"], s0["origin"][0], s0["origin"][1], t.replace("Claudel", "Claude").rstrip()))
assert len(todo) == 3, todo
for bb, *_ in todo:
    p.add_redact_annot(pymupdf.Rect(bb[0]-1, bb[1]+1, bb[2]+1, bb[3]-1), fill=(1, 1, 1))
p.apply_redactions(images=0, graphics=0)
for bb, x, y, t in todo: put(p, x, y, t)

# ---- page 2: keep the original glyphs; move everything under the certification line down one line
p = d[1]; PITCH = 15.3; cert = None
for l in lines(p):
    t = "".join(s["text"] for s in l["spans"])
    if "Exam Scheduled Late November" in t: cert = l
assert cert
cert_y = cert["spans"][0]["origin"][1]; cut = cert["bbox"][3] + 2          # split just under the old certification line
last = max(l["bbox"][3] for l in lines(p)); assert last + PITCH < 792 - 36, last
W, H = p.rect.width, p.rect.height
top = pymupdf.open(SRC); bot = pymupdf.open(SRC)                           # two copies, each with the other half's text really removed
tp = top[1]; tp.add_redact_annot(pymupdf.Rect(0, cert["bbox"][1] + 1, W, H), fill=(1, 1, 1)); tp.apply_redactions(images=0, graphics=0)
bp = bot[1]; bp.add_redact_annot(pymupdf.Rect(0, 0, W, cut - 1), fill=(1, 1, 1)); bp.apply_redactions(images=0, graphics=0)
d.delete_page(1); p = d.new_page(1, width=W, height=H)
p.show_pdf_page(pymupdf.Rect(0, 0, W, cut), top, 1, clip=pymupdf.Rect(0, 0, W, cut))
p.show_pdf_page(pymupdf.Rect(0, cut + PITCH, W, H), bot, 1, clip=pymupdf.Rect(0, cut, W, H - PITCH))
put(p, 51.8, cert_y, "Certified Google Generative AI Leader (December 2026)")
put(p, 51.8, cert_y + PITCH, "PMP Certification (Exam Scheduled January 2027)")
d.set_metadata({"title": "Electra Davis, MBA - Resume", "author": "Electra Davis"})
d.save(OUT, garbage=4, deflate=True)
