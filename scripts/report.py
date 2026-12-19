"""Produce a short, linked A4 research brief. All prose is plain Unicode text."""

from html import escape
from pathlib import Path
import os

from pypdf import PdfReader
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (KeepTogether, Paragraph, SimpleDocTemplate,
                               Spacer, Table, TableStyle)

from sessions import FIELDS, SOLVED, duration, ensure, section_titles

REPO = "https://github.com/eybmits/100-big-but-tractable-open-problems"
W, H = A4
MARGIN = 46
BANNER = Path(__file__).resolve().parents[1] / "assets" / "ai-for-open-problems.png"
FOREST = "#112E29"
TEAL = "#285D58"
INK = "#272635"
MUTED = "#656071"
GOLD = "#FFD283"
PAPER = "#EFF6F3"
GREEN = "#17624C"


def fonts():
    candidates = [Path(os.environ.get("RESEARCH_FONTS", ".")),
                  Path("/System/Library/Fonts/Supplemental"),
                  Path("/usr/share/fonts/truetype/dejavu")]
    for tag, names in {"Body": ("Arial.ttf", "DejaVuSans.ttf"),
                       "Strong": ("Arial Bold.ttf", "DejaVuSans-Bold.ttf"),
                       "Title": ("Georgia.ttf", "DejaVuSerif.ttf")}.items():
        font = next((base / name for base in candidates for name in names if (base / name).is_file()), None)
        ensure(font, "Install DejaVu Sans and Serif or point RESEARCH_FONTS at their directory")
        pdfmetrics.registerFont(TTFont(tag, str(font)))


def text(value, font="Body", size=11.2, ink=INK, leading=None, links=False):
    if not links:
        bad = {c for c in value if not c.isspace() and ord(c) not in pdfmetrics.getFont(font).face.charWidths}
        ensure(not bad, f"Use plain text or supported Unicode in the PDF summary. Missing glyphs: {bad}")
    style = ParagraphStyle("type", fontName=font, fontSize=size, leading=leading or size * 1.36,
                           textColor=colors.HexColor(ink), alignment=TA_LEFT,
                           allowWidows=0, allowOrphans=0)
    return Paragraph(value if links else escape(value), style)


def make_pdf(r, row, path):
    fonts()
    i, outcome = r["id"], r["outcome"]
    color = GREEN if outcome in SOLVED else TEAL
    title = row["problem"]
    link = f"{REPO}/tree/main/research/{i}"
    doc = SimpleDocTemplate(str(path), pagesize=A4, topMargin=91, bottomMargin=60,
                            leftMargin=MARGIN, rightMargin=MARGIN,
                            author="AI for Open Problems",
                            title=f"Problem {i} | {title}", pageCompression=1)

    def layout(c, _):
        c.saveState()
        c.saveState()
        header = c.beginPath()
        header.rect(0, H-71, W, 71)
        c.clipPath(header, stroke=0)
        c.linearGradient(0, H, W-94, H,
                         [colors.HexColor(FOREST), colors.HexColor("#001D11")])
        c.restoreState()
        c.setFillColor(colors.HexColor(GOLD))
        c.setFont("Strong", 9.5)
        c.drawString(MARGIN, H-28, "AI FOR OPEN PROBLEMS")
        c.setFillColor(colors.white)
        c.setFont("Title", 14)
        c.drawString(MARGIN, H-51, f"Research report   /   {i}    ·    {row['field']}")
        # Show the maze at the right of the 1440 × 320 banner without repeating the title.
        c.saveState()
        clip = c.beginPath()
        clip.rect(W-94, H-71, 94, 71)
        c.clipPath(clip, stroke=0)
        c.drawImage(str(BANNER), W-71*4.5, H-71, width=71*4.5, height=71)
        c.restoreState()
        c.setStrokeColor(colors.HexColor("#D7E4DE"))
        c.setLineWidth(0.7)
        c.line(MARGIN, 48, W-MARGIN, 48)
        c.setFillColor(colors.HexColor(TEAL))
        c.setFont("Strong", 9)
        c.drawString(MARGIN, 30, "Full research log and evidence on GitHub")
        c.linkURL(link, (MARGIN, 24, MARGIN+202, 44), relative=0, thickness=0)
        c.setFillColor(colors.HexColor(MUTED))
        c.setFont("Body", 9)
        c.drawRightString(W-MARGIN, 30, f"Problem {i}    /    {r['date']}    /    {c.getPageNumber()}")
        c.restoreState()

    story = [text(title, "Title", 25, FOREST, 31), Spacer(1, 10),
             text(f"{outcome.upper()}     /     {r['date']}     /     {duration(r)} elapsed     /     GPT-6.3 Astra",
                  "Strong", 9.8, color), Spacer(1, 20)]
    for n, (heading, field) in enumerate(zip(section_titles(r), FIELDS)):
        body = r[field]
        if outcome == "Interrupted" and field == "finding":
            body += " " + r["interruption"]
        section = [text(heading.upper(), "Strong", 9.4, color), Spacer(1, 4),
                   text(body, "Body", 11.6 if n == 1 else 11.1, INK, 15.3)]
        if n == 1:
            block = Table([[section]], colWidths=[doc.width-12], hAlign="LEFT")
            block.setStyle(TableStyle([("BACKGROUND", (0,0), (-1,-1), colors.HexColor(PAPER)),
                                       ("LINEBEFORE", (0,0), (0,-1), 2.4, colors.HexColor(color)),
                                       ("LEFTPADDING", (0,0), (-1,-1), 13),
                                       ("RIGHTPADDING", (0,0), (-1,-1), 13),
                                       ("TOPPADDING", (0,0), (-1,-1), 11),
                                       ("BOTTOMPADDING", (0,0), (-1,-1), 11)]))
            story.append(block)
        else:
            story.append(KeepTogether(section))
        story.append(Spacer(1, 15))
    refs = [text("SELECTED SOURCES", "Strong", 9.4, TEAL), Spacer(1, 5)]
    for n, item in enumerate(r["sources"][:3], 1):
        name, url = escape(item["title"]), escape(item["url"], quote=True)
        refs.append(text(f'{n}.   <link href="{url}" color="{TEAL}">{name}</link>',
                         "Body", 9.7, MUTED, 13.5, links=True))
    story.append(KeepTogether(refs))
    doc.build(story, onFirstPage=layout, onLaterPages=layout)
    pdf = PdfReader(str(path))
    ensure(1 <= len(pdf.pages) <= 2, "Shorten the PDF summary to one or two pages")
    body = " ".join(page.extract_text() for page in pdf.pages)
    ensure(all(h.upper() in body for h in section_titles(r)), "Check missing PDF sections")
    ensure(all(page.get("/Annots") for page in pdf.pages), "Missing GitHub links in PDF")
