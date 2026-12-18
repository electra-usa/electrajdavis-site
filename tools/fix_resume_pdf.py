"""Corrections to the Tulane PM/AI resume PDF (source: Davis_Electra_Resume_20261129.pdf).
Keeps the original type and layout and keeps the text in top-to-bottom reading order:
each page is rebuilt from pieces of the original, with changed lines set between them.
Changed lines use Caladea (metric-compatible with Cambria)."""
import sys, pymupdf
SRC, OUT = sys.argv[1], sys.argv[2]
FD = "/usr/share/fonts/truetype/crosextra/"
F = {False: ("cal", FD + "Caladea-Regular.ttf"), True: ("calb", FD + "Caladea-Bold.ttf")}
M = {k: pymupdf.Font(fontfile=v[1]) for k, v in F.items()}
src = pymupdf.open(SRC); out = pymupdf.open(); W, H = src[0].rect.width, src[0].rect.height
LEFT, RIGHT, DESC = 51.8, 560.0, 3.8          # text margins; room under a baseline for letter tails

def find(pn, key, exact=False):
    hit = [l for b in src[pn].get_text("dict")["blocks"] for l in b.get("lines", []) if (key == "".join(s["text"] for s in l["spans"]).strip() if exact else key in "".join(s["text"] for s in l["spans"]))]
    assert len(hit) == 1, (key, len(hit)); l = hit[0]
    return dict(top=l["bbox"][1], x=l["spans"][0]["origin"][0], base=l["spans"][0]["origin"][1], x0=l["bbox"][0], x1=l["bbox"][2], text="".join(s["text"] for s in l["spans"]))

def piece(dst, pn, r, dx=0, dy=0):
    """Copy rectangle r of an original page to dst, moved by dx, dy. All text outside r is really removed first."""
    r = pymupdf.Rect(r) & pymupdf.Rect(0, 0, W, H)
    if r.height < 1 or r.width < 1: return
    d = pymupdf.open(SRC); p = d[pn]
    for q in (pymupdf.Rect(0, 0, W, r.y0), pymupdf.Rect(0, r.y1, W, H), pymupdf.Rect(0, r.y0, r.x0, r.y1), pymupdf.Rect(r.x1, r.y0, W, r.y1)):
        if q.height > 0.1 and q.width > 0.1: p.add_redact_annot(q, fill=(1, 1, 1))
    p.apply_redactions(images=0, graphics=0)
    dst.show_pdf_page(r + (dx, dy, dx, dy), d, pn, clip=r)

def text(dst, x, y, t, bold=False):
    dst.insert_text((x, y), t, fontname=F[bold][0], fontfile=F[bold][1], fontsize=11, color=(0, 0, 0))

def wrap(t, width):
    out_, cur = [], ""
    for w in t.split():
        if cur and M[False].text_length(cur + " " + w, 11) > width: out_.append(cur); cur = w
        else: cur = (cur + " " + w).strip()
    return out_ + [cur]

def base_above(pn, y):
    bs = [l["spans"][0]["origin"][1] for b in src[pn].get_text("dict")["blocks"] for l in b.get("lines", []) if "".join(s["text"] for s in l["spans"]).strip()]
    return max(v for v in bs if v < y - 1)

def splice(p, l, old, new, bold=False):
    """Swap one word in a line, keeping the rest of the line's original type (moved sideways as needed)."""
    ws = [w for w in src[p.pn].get_text("words") if abs(w[1] - l["top"]) < 1]; i = [w[4] for w in ws].index(old)
    w, nxt = ws[i], ws[i + 1]; p.keep_to(l["top"] - 1.0); y0, y1 = p.y, l["base"] + DESC
    piece(p.dst, p.pn, (0, y0, w[0] - 1.2, y1), dy=p.dy)
    text(p.dst, w[0], l["base"] + p.dy, new, bold=bold)
    gap = nxt[0] - w[2]; dx = w[0] + M[bold].text_length(new, 11) + gap - nxt[0]
    assert l["x1"] + dx <= RIGHT + 0.5, "line would run past the right margin"
    piece(p.dst, p.pn, (nxt[0] - gap / 2, y0, W, y1), dx=dx, dy=p.dy); p.y = y1

class Page:
    """Walk an original page top to bottom: keep(), replace a line, or skip a block."""
    def __init__(self, pn):
        self.pn = pn; self.dst = out.new_page(width=W, height=H); self.y = 0; self.dy = 0
    def keep_to(self, y):                      # copy original from the cursor down to y
        piece(self.dst, self.pn, (0, self.y, W, y), dy=self.dy); self.y = y
    def replace(self, l, lines, pitch=15.3, centered=False, old_lines=1, old_pitch=15.3):
        self.keep_to(l["top"] + 1)
        for i, t in enumerate(lines):
            x = (l["x0"] + l["x1"]) / 2 - M[False].text_length(t, 11) / 2 if centered else l["x"]
            text(self.dst, x, l["base"] + self.dy + i * pitch, t)
        self.y = l["base"] + (old_lines - 1) * old_pitch + DESC
        self.dy += (len(lines) - 1) * pitch - (old_lines - 1) * old_pitch
    def skip_to(self, y):                      # drop original content between the cursor and y
        self.dy -= y - self.y; self.y = y
    def finish(self):
        self.keep_to(min(H, H - self.dy))

# ---------------- page 1
p = Page(0)
l = find(0, "816.835.9828"); p.replace(l, [l["text"].replace(" | 816.835.9828", "").strip()], centered=True)
l = find(0, ">1,000+");      p.replace(l, [l["text"].replace("and  >1,000+", "and >1,000").rstrip()])
l = find(0, "new tools.");   p.replace(l, ["new tools. Google Cloud Generative AI Leader Certified."])
splice(p, find(0, "Built and test"), "test", "tested")
l = find(0, "Claudel");      p.replace(l, [l["text"].replace("Claudel", "Claude").rstrip()])
p.finish()

# ---------------- page 2
p = Page(1)
svc = find(1, "SERVICE & LEADERSHIP"); cert = find(1, "CERTIFICATIONS & LEADERSHIP FRAMEWORKS")
p.keep_to(svc["top"] - 1.4); p.skip_to(cert["top"] - 1.0)             # remove the Service & Leadership section
ind = find(0, "INDEPENDENT BUSINESS & AI PROJECTS"); G = ind["base"] - base_above(0, ind["base"])   # the usual space above a section heading
p.dy += G - ((cert["base"] + p.dy) - base_above(1, svc["base"]))      # match it above Certifications
splice(p, cert, "LEADERSHIP", "PROFESSIONAL", bold=True)
l = find(1, "Exam Scheduled Late November")
p.replace(l, ["Google Cloud, Generative AI Leader Certification (December 2026)", "(Exam Scheduled January 2027) PMP Certification", "Agile and Scrum Frameworks (Familiar)"], old_lines=2)
p.keep_to(p.y + 0.2); p.dy += 6.0                                      # a little more space between the Agile line and Skills & Software
ops3 = find(1, "in-the-loop guardrails)"); last = find(1, "management", exact=True)   # last = the lone last line of the paragraph
assert abs(last["base"] - ops3["base"] - 13.3) < 0.2
tail = wrap("management, risk management through platform agnostic knowledge management systems, adult education leader", RIGHT - LEFT)
p.replace(last, tail, pitch=13.3)
l = find(1, "Claude (Custom Skills)"); p.replace(l, [l["text"].replace("Claude (Custom Skills)", "Claude").rstrip()])
p.finish()
out.set_metadata({"title": "Electra Davis, MBA - Resume", "author": "Electra Davis"})
out.save(OUT, garbage=4, deflate=True)
print("usual gap", round(G, 1), "| skills tail lines:", tail)
