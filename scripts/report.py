"""Produce a short, linked A4 research brief. All prose is plain Unicode text."""

from html import escape
from pathlib import Path
import math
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
PLUM = "#32213D"
BERRY = "#774365"
INK = "#272635"
MUTED = "#656071"
GOLD = "#FFD283"
PAPER = "#F5F0F6"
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
    color = GREEN if outcome in SOLVED else BERRY
    title = row["problem"]
    link = f"{REPO}/tree/main/research/{i}"
    doc = SimpleDocTemplate(str(path), pagesize=A4, topMargin=91, bottomMargin=60,
                            leftMargin=MARGIN, rightMargin=MARGIN,
                            author="100 Big but Tractable Open Problems",
                            title=f"Problem {i} | {title}", pageCompression=1)

    def layout(c, _):
        c.saveState()
        c.setFillColor(colors.HexColor(PLUM))
        c.rect(0, H-71, W, 71, stroke=0, fill=1)
        c.setFillColor(colors.HexColor(GOLD))
        c.setFont("Strong", 9.5)
        c.drawString(MARGIN, H-28, "100 BIG BUT TRACTABLE OPEN PROBLEMS")
        c.setFillColor(colors.white)
        c.setFont("Title", 14)
        c.drawString(MARGIN, H-51, f"Research report   /   {i}    ·    {row['field']}")
        c.setStrokeColor(colors.HexColor(GOLD))
        c.setLineWidth(1.7)
        knot = c.beginPath()
        for k in range(241):
            a = math.tau*k/240
            x = W-76 + 8*(math.sin(a)+2*math.sin(2*a))
            y = H-39 + 8*(2*math.cos(2*a)-math.cos(a))
            (knot.moveTo if k == 0 else knot.lineTo)(x, y)
        c.drawPath(knot)
        c.setStrokeColor(colors.HexColor("#DED6E0"))
        c.setLineWidth(0.7)
        c.line(MARGIN, 48, W-MARGIN, 48)
        c.setFillColor(colors.HexColor(BERRY))
        c.setFont("Strong", 9)
        c.drawString(MARGIN, 30, "Full research log and evidence on GitHub")
        c.linkURL(link, (MARGIN, 24, MARGIN+202, 44), relative=0, thickness=0)
        c.setFillColor(colors.HexColor(MUTED))
        c.setFont("Body", 9)
        c.drawRightString(W-MARGIN, 30, f"Problem {i}    /    {r['date']}    /    {c.getPageNumber()}")
        c.restoreState()

    story = [text(title, "Title", 25, PLUM, 31), Spacer(1, 10),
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
    refs = [text("SELECTED SOURCES", "Strong", 9.4, BERRY), Spacer(1, 5)]
    for n, item in enumerate(r["sources"][:3], 1):
        name, url = escape(item["title"]), escape(item["url"], quote=True)
        refs.append(text(f'{n}.   <link href="{url}" color="{BERRY}">{name}</link>',
                         "Body", 9.7, MUTED, 13.5, links=True))
    story.append(KeepTogether(refs))
    doc.build(story, onFirstPage=layout, onLaterPages=layout)
    pdf = PdfReader(str(path))
    ensure(1 <= len(pdf.pages) <= 2, "Shorten the PDF summary to one or two pages")
    body = " ".join(page.extract_text() for page in pdf.pages)
    ensure(all(h.upper() in body for h in section_titles(r)), "Check missing PDF sections")
    ensure(all(page.get("/Annots") for page in pdf.pages), "Missing GitHub links in PDF")
