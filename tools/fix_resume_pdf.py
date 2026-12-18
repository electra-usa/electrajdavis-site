"""Apply header, wording and certification corrections to the Tulane PM/AI resume PDF.
Keeps the original type and layout, and keeps the text in top-to-bottom reading order
(each page is rebuilt as bands of the original with the corrected lines placed between them).
Re-set lines use Caladea (metric-compatible with Cambria)."""
import sys, pymupdf
SRC, OUT = sys.argv[1], sys.argv[2]
FONT = ("cal", "/usr/share/fonts/truetype/crosextra/Caladea-Regular.ttf")
MEAS = pymupdf.Font(fontfile=FONT[1]); PITCH = 15.3
src = pymupdf.open(SRC); out = pymupdf.open()

def lines(pg):
    for b in pg.get_text("dict")["blocks"]:
        for l in b.get("lines", []):
            yield l, "".join(s["text"] for s in l["spans"])

def band(page_no, y0, y1, dy, dst, W, H):
    """Copy the horizontal band y0..y1 of an original page, with all other text really removed."""
    if y1 - y0 < 1: return
    d = pymupdf.open(SRC); p = d[page_no]
    if y0 > 0: p.add_redact_annot(pymupdf.Rect(0, 0, W, y0), fill=(1, 1, 1))
    if y1 < H: p.add_redact_annot(pymupdf.Rect(0, y1, W, H), fill=(1, 1, 1))
    p.apply_redactions(images=0, graphics=0)
    dst.show_pdf_page(pymupdf.Rect(0, y0 + dy, W, y1 + dy), d, page_no, clip=pymupdf.Rect(0, y0, W, y1))

def rebuild(page_no, edits):
    """edits: list of (old line dict, [new line texts], centered?) in top-to-bottom order."""
    sp = src[page_no]; W, H = sp.rect.width, sp.rect.height
    dst = out.new_page(width=W, height=H); y = 0; dy = 0
    for l, texts, centered in edits:
        bb = l["bbox"]; ox, oy = l["spans"][0]["origin"]
        band(page_no, y, bb[1] + 1, dy, dst, W, H)
        for i, t in enumerate(texts):
            x = (bb[0] + bb[2]) / 2 - MEAS.text_length(t, 11) / 2 if centered else ox
            dst.insert_text((x, oy + dy + i * PITCH), t, fontname=FONT[0], fontfile=FONT[1], fontsize=11, color=(0, 0, 0))
        y = oy + 3.8; dy += (len(texts) - 1) * PITCH   # start the next band below the new line's descenders (the page has a white background that would cover them)
    band(page_no, y, H - dy, dy, dst, W, H)

def find(page_no, key):
    hit = [(l, t) for l, t in lines(src[page_no]) if key in t]; assert len(hit) == 1, key
    return hit[0]

l1, t1 = find(0, "816.835.9828"); l2, t2 = find(0, ">1,000+"); l3, t3 = find(0, "Claudel")
rebuild(0, [(l1, [t1.replace(" | 816.835.9828", "").strip()], True),
            (l2, [t2.replace("and  >1,000+", "and >1,000").rstrip()], False),
            (l3, [t3.replace("Claudel", "Claude").rstrip()], False)])
l4, t4 = find(1, "Exam Scheduled Late November")
last = max(l["bbox"][3] for l, _ in lines(src[1])); assert last + PITCH < 792 - 36
rebuild(1, [(l4, ["Certified Google Generative AI Leader (December 2026)", "PMP Certification (Exam Scheduled January 2027)"], False)])
out.set_metadata({"title": "Electra Davis, MBA - Resume", "author": "Electra Davis"})
out.save(OUT, garbage=4, deflate=True)
