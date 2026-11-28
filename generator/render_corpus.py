#!/usr/bin/env python3
"""Render the binary corpus files from the hand-written markdown wordings.

Run:  uv run python generator/render_corpus.py

Writes (all deterministic: same inputs give byte-identical outputs):
  data-room/corpus/policy_wordings/<CODE>_V<n>.pdf   one PDF per wording .md (reportlab)
  data-room/corpus/policy_wordings/HRS_V2.docx       Word version of Heart Secure V2 (python-docx)
  data-room/corpus/riders_endorsements/END-0019.pdf  scanned, image-only endorsement (Pillow + reportlab)

Markdown tables become real PDF tables (multi-column) in every wording PDF, which
includes Table T-4.2 and Annexure B in EHS_V2.pdf and the maternity and schedule
tables in WWP_V1.pdf. END-0019.pdf has no text layer: it needs OCR.

The markdown files are hand-written and are never modified by this script.
"""
from __future__ import annotations

import io
import random
import re
import sys
import zipfile
from datetime import datetime
from pathlib import Path

from PIL import Image, ImageDraw, ImageFilter, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import mm
from reportlab.lib.utils import ImageReader
from reportlab.pdfgen import canvas as rl_canvas
from reportlab.platypus import KeepTogether, Paragraph, SimpleDocTemplate, Spacer, Table, TableStyle

ROOT = Path(__file__).resolve().parent.parent
CORPUS = ROOT / "data-room" / "corpus"
WORDINGS = CORPUS / "policy_wordings"
RIDERS = CORPUS / "riders_endorsements"

SEED = 20261020
FIXED_DT = datetime(2026, 10, 20, 9, 0, 0)  # fixed metadata timestamp (the case's "today")
ZIP_DT = (2026, 10, 20, 9, 0, 0)
AUTHOR = "Simulated corpus (teaching)"


# --------------------------------------------------------------------------- markdown parsing
def parse_md(text: str):
    """Return a list of blocks: ("h1"|"h2"|"h3"|"quote"|"p"|"li", str) or ("table", [rows])."""
    blocks, para, lines = [], [], text.splitlines()
    i = 0

    def flush():
        if para:
            blocks.append(("p", " ".join(s.strip() for s in para)))
            para.clear()

    while i < len(lines):
        ln = lines[i]
        if not ln.strip():
            flush()
        elif ln.startswith("# "):
            flush(); blocks.append(("h1", ln[2:].strip()))
        elif ln.startswith("## "):
            flush(); blocks.append(("h2", ln[3:].strip()))
        elif ln.startswith("### "):
            flush(); blocks.append(("h3", ln[4:].strip()))
        elif ln.startswith(">"):
            flush(); blocks.append(("quote", ln.lstrip("> ").strip()))
        elif ln.startswith("|"):
            flush()
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                cells = [c.strip() for c in lines[i].strip().strip("|").split("|")]
                if not all(re.fullmatch(r":?-{3,}:?", c) for c in cells):
                    rows.append(cells)
                i += 1
            blocks.append(("table", rows))
            continue
        elif ln.lstrip().startswith("- "):
            flush(); blocks.append(("li", ln.lstrip()[2:].strip()))
        else:
            para.append(ln)
        i += 1
    flush()
    return blocks


def meta_from(text: str):
    m = re.search(r"\*\*UIN:\*\*\s*(\S+)", text)
    return m.group(1) if m else ""


# --------------------------------------------------------------------------- PDF rendering
_PDF_MAP = {"₹": "INR ", "≈": "~", "≤": "<=", "≥": ">=", "→": "->", "…": "...", " ": " "}


def pdf_safe(s: str) -> str:
    """The built-in Helvetica font has no rupee sign etc.; map those few characters."""
    for k, v in _PDF_MAP.items():
        s = s.replace(k, v)
    return s


def inline(s: str) -> str:
    s = pdf_safe(s).replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    s = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", s)
    s = re.sub(r"(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", r"<i>\1</i>", s)
    return s


def styles():
    ss = getSampleStyleSheet()
    base = ParagraphStyle("body", parent=ss["Normal"], fontName="Helvetica", fontSize=9.2, leading=12.2, alignment=TA_LEFT, spaceAfter=4)
    return {
        "h1": ParagraphStyle("h1", parent=base, fontName="Helvetica-Bold", fontSize=16, leading=20, spaceAfter=8, textColor=colors.HexColor("#12355b")),
        "h2": ParagraphStyle("h2", parent=base, fontName="Helvetica-Bold", fontSize=11.5, leading=14, spaceBefore=9, spaceAfter=4, textColor=colors.HexColor("#12355b")),
        "h3": ParagraphStyle("h3", parent=base, fontName="Helvetica-Bold", fontSize=10, leading=12.5, spaceBefore=6),
        "quote": ParagraphStyle("quote", parent=base, fontName="Helvetica-Oblique", fontSize=7.8, leading=10, textColor=colors.HexColor("#555555"),
                                leftIndent=6, borderPadding=3, backColor=colors.HexColor("#f2f2f2")),
        "p": base,
        "li": ParagraphStyle("li", parent=base, leftIndent=12, bulletIndent=2),
        "cell": ParagraphStyle("cell", parent=base, fontSize=8.2, leading=10.2, spaceAfter=0),
        "cellh": ParagraphStyle("cellh", parent=base, fontName="Helvetica-Bold", fontSize=8.2, leading=10.2, spaceAfter=0),
    }


def build_table(rows, st, avail):
    ncol = max(len(r) for r in rows)
    rows = [r + [""] * (ncol - len(r)) for r in rows]
    weights = []
    for c in range(ncol):
        longest = max(len(r[c]) for r in rows)
        longest_word = max(len(w) for r in rows for w in r[c].split()) if any(r[c] for r in rows) else 4
        weights.append(max(min(max(longest, 8), 38), longest_word * 1.15 + 2))
    total = sum(weights)
    widths = [avail * w / total for w in weights]
    data = []
    for ri, r in enumerate(rows):
        data.append([Paragraph(inline(c), st["cellh"] if ri == 0 else st["cell"]) for c in r])
    t = Table(data, colWidths=widths, repeatRows=1)
    t.setStyle(TableStyle([
        ("GRID", (0, 0), (-1, -1), 0.5, colors.HexColor("#8a8a8a")),
        ("BACKGROUND", (0, 0), (-1, 0), colors.HexColor("#dfe7f1")),
        ("VALIGN", (0, 0), (-1, -1), "TOP"),
        ("LEFTPADDING", (0, 0), (-1, -1), 4), ("RIGHTPADDING", (0, 0), (-1, -1), 4),
        ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 3),
    ]))
    return t


def render_pdf(md_path: Path, pdf_path: Path):
    text = md_path.read_text(encoding="utf-8")
    uin = meta_from(text)
    blocks = parse_md(text)
    title = next((b[1] for b in blocks if b[0] == "h1"), md_path.stem)
    st = styles()
    lm = rm = 18 * mm
    avail = A4[0] - lm - rm
    story = []
    for kind, val in blocks:
        if kind == "table":
            tbl = build_table(val, st, avail)
            # keep a table with its label/intro line and heading, and keep short tables whole
            lead = []
            while story and len(lead) < 3 and (story[-1].style.name in ("h2", "h3") or (story[-1].style.name == "p" and len(story[-1].text) < 260)):
                lead.insert(0, story.pop())
                if lead[0].style.name in ("h2", "h3"):
                    break
            if len(val) <= 16:
                story.append(KeepTogether(lead + [tbl]))
            else:
                story.extend(lead)
                story.append(tbl)
            story.append(Spacer(1, 6))
        elif kind == "li":
            story.append(Paragraph(inline(val), st["li"], bulletText="•"))
        else:
            story.append(Paragraph(inline(val), st[kind]))

    def footer(c, d):
        c.saveState()
        c.setFont("Helvetica", 7)
        c.setFillColor(colors.HexColor("#666666"))
        c.drawString(lm, 10 * mm, pdf_safe(f"SIMULATED FOR TEACHING | {uin or md_path.stem} | not a real policy document"))
        c.drawRightString(A4[0] - rm, 10 * mm, f"Page {d.page}")
        c.restoreState()

    doc = SimpleDocTemplate(str(pdf_path), pagesize=A4, leftMargin=lm, rightMargin=rm, topMargin=16 * mm, bottomMargin=18 * mm,
                            title=pdf_safe(title), author=AUTHOR, subject=uin, creator="render_corpus.py", invariant=1)
    doc.build(story, onFirstPage=footer, onLaterPages=footer)


# --------------------------------------------------------------------------- DOCX rendering
def add_runs(par, s: str):
    """Add inline **bold** / *italic* markdown to a python-docx paragraph."""
    pos = 0
    for m in re.finditer(r"\*\*(.+?)\*\*|(?<![\*\w])\*(?!\s)(.+?)(?<!\s)\*(?![\*\w])", s):
        if m.start() > pos:
            par.add_run(s[pos:m.start()])
        if m.group(1) is not None:
            par.add_run(m.group(1)).bold = True
        else:
            par.add_run(m.group(2)).italic = True
        pos = m.end()
    if pos < len(s):
        par.add_run(s[pos:])


def render_docx(md_path: Path, docx_path: Path):
    from docx import Document
    from docx.shared import Pt

    blocks = parse_md(md_path.read_text(encoding="utf-8"))
    d = Document()
    d.styles["Normal"].font.name = "Calibri"
    d.styles["Normal"].font.size = Pt(10)
    for kind, val in blocks:
        if kind == "h1":
            d.add_heading(val, level=0)
        elif kind == "h2":
            d.add_heading(val, level=1)
        elif kind == "h3":
            d.add_heading(val, level=2)
        elif kind == "quote":
            p = d.add_paragraph()
            r = p.add_run(val.strip("*"))
            r.italic = True
            r.font.size = Pt(8)
        elif kind == "li":
            add_runs(d.add_paragraph(style="List Bullet"), val)
        elif kind == "table":
            ncol = max(len(r) for r in val)
            t = d.add_table(rows=len(val), cols=ncol)
            t.style = "Table Grid"
            for ri, row in enumerate(val):
                for ci in range(ncol):
                    cell = t.cell(ri, ci)
                    cell.text = ""
                    par = cell.paragraphs[0]
                    add_runs(par, row[ci] if ci < len(row) else "")
                    if ri == 0:
                        for r in par.runs:
                            r.bold = True
            d.add_paragraph()
        else:
            add_runs(d.add_paragraph(), val)
    cp = d.core_properties
    cp.author = AUTHOR
    cp.last_modified_by = AUTHOR
    cp.title = md_path.stem
    cp.created = cp.modified = cp.last_printed = FIXED_DT
    cp.revision = 1
    buf = io.BytesIO()
    d.save(buf)
    # python-docx stamps every zip entry with the current time; rewrite with a fixed timestamp.
    src = zipfile.ZipFile(io.BytesIO(buf.getvalue()))
    out = io.BytesIO()
    with zipfile.ZipFile(out, "w", zipfile.ZIP_DEFLATED) as dst:
        for info in src.infolist():
            zi = zipfile.ZipInfo(info.filename, date_time=ZIP_DT)
            zi.compress_type = zipfile.ZIP_DEFLATED
            zi.external_attr = info.external_attr
            dst.writestr(zi, src.read(info.filename))
    docx_path.write_bytes(out.getvalue())


# --------------------------------------------------------------------------- END-0019 scan
FONT_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Courier New.ttf",
    "/System/Library/Fonts/Supplemental/Arial.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Regular.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono.ttf",
]
BOLD_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Courier New Bold.ttf",
    "/System/Library/Fonts/Supplemental/Arial Bold.ttf",
    "/usr/share/fonts/truetype/liberation/LiberationMono-Bold.ttf",
    "/usr/share/fonts/truetype/dejavu/DejaVuSansMono-Bold.ttf",
]
HAND_CANDIDATES = [
    "/System/Library/Fonts/Supplemental/Brush Script.ttf",
    "/System/Library/Fonts/Supplemental/Courier New Italic.ttf",
]


def load_font(cands, size):
    for p in cands:
        if Path(p).exists():
            return ImageFont.truetype(p, size)
    return ImageFont.load_default(size)


def wrap(draw, text, font, width):
    words, lines, cur = text.split(), [], ""
    for w in words:
        trial = (cur + " " + w).strip()
        if draw.textlength(trial, font=font) <= width:
            cur = trial
        else:
            lines.append(cur)
            cur = w
    if cur:
        lines.append(cur)
    return lines


def render_scan(pdf_path: Path):
    rng = random.Random(SEED + 19)
    W, H = 1240, 1754  # A4 at 150 dpi
    paper = (246, 243, 236)
    ink = (28, 28, 34)
    img = Image.new("RGB", (W, H), paper)
    d = ImageDraw.Draw(img)
    f_body, f_bold = load_font(FONT_CANDIDATES, 27), load_font(BOLD_CANDIDATES, 27)
    f_head, f_small = load_font(BOLD_CANDIDATES, 40), load_font(FONT_CANDIDATES, 20)
    f_hand = load_font(HAND_CANDIDATES, 46)

    def jitter():
        return rng.randint(-1, 1)

    x0, y = 110, 120
    d.text((x0, y), "STAR HEALTH AND ALLIED INSURANCE", font=f_head, fill=ink)
    y += 58
    d.text((x0, y), "POLICY ENDORSEMENT - ADDITION OF RIDER", font=f_bold, fill=ink)
    y += 48
    d.line((x0, y, W - x0, y), fill=ink, width=3)
    y += 28
    rows = [
        ("Endorsement No.", "END-0019"),
        ("Policy No.", "SH-P-200417"),
        ("Member ID", "SH-M-2004171"),
        ("Insured", "Kavitha Balan"),
        ("Base product", "Everyday Health Shield (V2)"),
        ("Base wording UIN", "SIM-EHS-2023-V2"),
        ("Sum Insured", "USD 6,000 (unchanged)"),
        ("Date of issue", "30-Aug-2026"),
        ("EFFECTIVE FROM", "30-Aug-2026 (2026-08-30)"),
    ]
    for k, v in rows:
        d.text((x0 + jitter(), y + jitter()), k, font=f_small if False else f_body, fill=ink)
        d.text((x0 + 400 + jitter(), y + jitter()), v, font=f_bold if k == "EFFECTIVE FROM" else f_body, fill=ink)
        y += 46
        d.line((x0, y - 8, W - x0, y - 8), fill=(150, 150, 150), width=1)
    y += 24
    d.text((x0, y), "CHANGE MADE", font=f_bold, fill=ink)
    y += 44
    paras = [
        "Rider RDR-RRW (Room Rent Waiver, UIN SIM-RDR-RRW-2021-V1) is added to this Policy at the request of the proposer. "
        "With effect from the date above, the room rent limit and the proportionate deduction under Section 4.2 of the base wording are waived, as set out in the rider wording.",
        "This endorsement applies from the effective date shown and not before. It does not apply to any hospitalisation that began before that date.",
        "Additional premium: USD 54.00 plus tax USD 9.72, total USD 63.72, received 28-Aug-2026.",
        "All other terms, conditions and exclusions of the Policy remain unchanged.",
    ]
    for p in paras:
        for ln in wrap(d, p, f_body, W - 2 * x0):
            d.text((x0 + jitter(), y + jitter()), ln, font=f_body, fill=ink)
            y += 38
        y += 16
    y += 40
    d.text((x0, y), "For the Company", font=f_body, fill=ink)
    d.text((x0 + 620, y), "Policy Servicing Desk", font=f_body, fill=ink)
    # scribbled signature
    sx, sy = x0 + 20, y + 110
    pts = [(sx, sy)]
    for _ in range(26):
        sx += rng.randint(6, 22)
        sy = y + 90 + rng.randint(-34, 34)
        pts.append((sx, sy))
    d.line(pts, fill=(25, 40, 120), width=3, joint="curve")
    d.line((x0, y + 150, x0 + 330, y + 150), fill=ink, width=2)
    d.text((x0 + 620, y + 70), "Authorised signatory", font=f_small, fill=ink)
    d.text((x0, H - 90), "Simulated document for teaching. All names, numbers and identifiers are fictional.", font=f_small, fill=(110, 110, 110))
    # handwritten margin note
    d.text((x0 + 560, y + 105), "checked - ok", font=f_hand, fill=(30, 50, 140))

    # received stamp on its own layer, rotated
    stamp = Image.new("RGBA", (460, 130), (0, 0, 0, 0))
    sd = ImageDraw.Draw(stamp)
    sd.rectangle((2, 2, 457, 127), outline=(170, 40, 40, 235), width=5)
    sd.text((24, 22), "RECEIVED", font=f_head, fill=(170, 40, 40, 235))
    sd.text((24, 74), "28 AUG 2026  DESK 3", font=f_body, fill=(170, 40, 40, 235))
    stamp = stamp.rotate(9, expand=True, resample=Image.BICUBIC)
    img.paste(stamp, (W - 640, 1440), stamp)

    # scan artefacts: skew, blur, noise, specks, a dark edge and a faint streak
    img = img.rotate(0.9, resample=Image.BICUBIC, fillcolor=(228, 226, 220))
    img = img.filter(ImageFilter.GaussianBlur(0.7))
    noise = Image.frombytes("L", (W, H), rng.randbytes(W * H)).convert("RGB")
    img = Image.blend(img, noise, 0.10)
    sp = ImageDraw.Draw(img)
    for _ in range(140):
        x, yy, r = rng.randrange(W), rng.randrange(H), rng.choice((1, 1, 2, 3))
        g = rng.randrange(60, 150)
        sp.ellipse((x, yy, x + r, yy + r), fill=(g, g, g))
    sx = rng.randrange(150, W - 150)
    sp.line((sx, 0, sx + 6, H), fill=(205, 205, 205), width=2)
    sp.rectangle((0, 0, 10, H), fill=(120, 120, 120))
    img = img.convert("L")

    jpg = io.BytesIO()
    img.save(jpg, "JPEG", quality=72)
    jpg.seek(0)
    c = rl_canvas.Canvas(str(pdf_path), pagesize=A4, invariant=1, pageCompression=1)
    c.setTitle("scan")
    c.setAuthor(AUTHOR)
    c.drawImage(ImageReader(jpg), 0, 0, width=A4[0], height=A4[1])
    c.showPage()
    c.save()


# --------------------------------------------------------------------------- main
def main():
    made = []
    for md in sorted(WORDINGS.glob("*_V*.md")):
        out = md.with_suffix(".pdf")
        render_pdf(md, out)
        made.append(out)
    hrs = WORDINGS / "HRS_V2.md"
    if hrs.exists():
        render_docx(hrs, WORDINGS / "HRS_V2.docx")
        made.append(WORDINGS / "HRS_V2.docx")
    RIDERS.mkdir(parents=True, exist_ok=True)
    render_scan(RIDERS / "END-0019.pdf")
    made.append(RIDERS / "END-0019.pdf")
    for p in made:
        print(f"wrote {p.relative_to(ROOT)} ({p.stat().st_size:,} bytes)")
    return 0


if __name__ == "__main__":
    sys.exit(main())
