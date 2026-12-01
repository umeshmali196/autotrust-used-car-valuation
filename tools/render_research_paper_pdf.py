from pathlib import Path
import re

from PIL import Image as PilImage, ImageDraw, ImageFont
from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import cm
from reportlab.platypus import BaseDocTemplate, Frame, HRFlowable, NextPageTemplate, PageTemplate, PageBreak, Paragraph, Spacer, Table, TableStyle, Image, KeepTogether

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "AutoTrust_Research_Paper.md"
OUTPUT = ROOT / "AutoTrust_Research_Paper.pdf"
ASSETS = ROOT / "tools" / "paper_assets"


def diagram(path, title, nodes):
    width, height = 1500, 430
    im = PilImage.new("RGB", (width, height), "white")
    draw = ImageDraw.Draw(im)
    try:
        font = ImageFont.truetype("arial.ttf", 25)
        small = ImageFont.truetype("arial.ttf", 19)
    except OSError:
        font = small = ImageFont.load_default()
    draw.text((30, 20), title, fill="#0b3142", font=font)
    margin, top, box_w, box_h = 35, 120, 250, 125
    for idx, label in enumerate(nodes):
        x = margin + idx * 290
        draw.rounded_rectangle((x, top, x + box_w, top + box_h), radius=18, fill="#eaf5f8", outline="#1b728f", width=4)
        words = label.split()
        lines, line = [], ""
        for word in words:
            candidate = (line + " " + word).strip()
            if draw.textlength(candidate, font=small) > box_w - 25:
                lines.append(line); line = word
            else:
                line = candidate
        lines.append(line)
        y = top + 35
        for item in lines:
            draw.text((x + (box_w - draw.textlength(item, font=small)) / 2, y), item, fill="#102a43", font=small)
            y += 27
        if idx < len(nodes) - 1:
            draw.line((x + box_w + 10, top + box_h / 2, x + 275, top + box_h / 2), fill="#1b728f", width=5)
            draw.polygon([(x + 275, top + box_h / 2), (x + 255, top + box_h / 2 - 10), (x + 255, top + box_h / 2 + 10)], fill="#1b728f")
    im.save(path)


def footer(canvas, doc):
    canvas.saveState()
    canvas.setFont("TimesNewRoman", 8)
    canvas.setFillColor(colors.HexColor("#555555"))
    canvas.drawCentredString(A4[0] / 2, 1.1 * cm, f"AutoTrust Research Paper | Page {doc.page}")
    canvas.restoreState()


def register_times_new_roman():
    """Embed the Windows Times New Roman family when available."""
    fonts = {
        "TimesNewRoman": "times.ttf",
        "TimesNewRoman-Bold": "timesbd.ttf",
        "TimesNewRoman-Italic": "timesi.ttf",
        "TimesNewRoman-BoldItalic": "timesbi.ttf",
    }
    font_dir = Path("C:/Windows/Fonts")
    for name, filename in fonts.items():
        path = font_dir / filename
        if path.exists():
            pdfmetrics.registerFont(TTFont(name, str(path)))
        else:
            # This fallback preserves rendering on machines without the Windows fonts.
            fallback = "Times-Roman" if name == "TimesNewRoman" else "Times-Bold" if "Bold" in name else "Times-Italic"
            pdfmetrics.registerFont(pdfmetrics.Font(name, fallback, "WinAnsiEncoding"))


def p(text, style):
    text = text.replace("&", "&amp;").replace("<", "&lt;").replace(">", "&gt;")
    text = re.sub(r"\*\*(.*?)\*\*", r"<b>\1</b>", text)
    text = re.sub(r"\*(.*?)\*", r"<i>\1</i>", text)
    text = re.sub(r"`(.*?)`", r"<font name='Courier'>\1</font>", text)
    text = text.replace("$$", "").replace("\\(", "").replace("\\)", "")
    return Paragraph(text, style)


def main():
    register_times_new_roman()
    ASSETS.mkdir(exist_ok=True)
    arch = ASSETS / "architecture.png"
    workflow = ASSETS / "workflow.png"
    diagram(arch, "AutoTrust: implemented system architecture", ["React/Vite client", "Flask REST API", "Decision rules and model", "SQLite and local evidence"])
    diagram(workflow, "AutoTrust: valuation-to-decision workflow", ["Authenticated vehicle input", "Valuation and inspection", "Risk, cost and advice", "Report, history and listing"])

    page_w, page_h = A4
    left = 1.55 * cm; right = 1.55 * cm; top = 1.35 * cm; bottom = 1.65 * cm; gap = 0.65 * cm
    col_w = (page_w - left - right - gap) / 2
    frames = [Frame(left, bottom, col_w, page_h-top-bottom, id="left"), Frame(left + col_w + gap, bottom, col_w, page_h-top-bottom, id="right")]
    first_frame = Frame(left, bottom, page_w-left-right, page_h-top-bottom, id="first")
    doc = BaseDocTemplate(str(OUTPUT), pagesize=A4, leftMargin=left, rightMargin=right, topMargin=top, bottomMargin=bottom)
    doc.addPageTemplates([
        PageTemplate(id="FirstPage", frames=[first_frame], onPage=footer),
        PageTemplate(id="TwoColumn", frames=frames, onPage=footer),
    ])
    base = getSampleStyleSheet()
    normal = ParagraphStyle("paper", parent=base["BodyText"], fontName="TimesNewRoman", fontSize=9.6, leading=12.1, alignment=TA_JUSTIFY, spaceAfter=6)
    h1 = ParagraphStyle("h1", parent=normal, fontName="TimesNewRoman-Bold", fontSize=12, leading=14, spaceBefore=10, spaceAfter=5, textColor=colors.black)
    h2 = ParagraphStyle("h2", parent=normal, fontName="TimesNewRoman-Bold", fontSize=10.5, leading=12.5, spaceBefore=7, spaceAfter=3, textColor=colors.black)
    caption = ParagraphStyle("caption", parent=normal, fontName="TimesNewRoman-Italic", fontSize=8, leading=9.5, alignment=TA_CENTER, spaceAfter=7)
    title = ParagraphStyle("title", parent=normal, fontName="TimesNewRoman-Bold", fontSize=21, leading=25, alignment=0, spaceBefore=27, spaceAfter=12, textColor=colors.black)
    author = ParagraphStyle("author", parent=normal, fontName="TimesNewRoman", fontSize=11, leading=14, alignment=0, spaceAfter=4)
    article_type = ParagraphStyle("article_type", parent=author, fontName="TimesNewRoman-Bold", fontSize=12, leading=14, spaceBefore=10, spaceAfter=13)
    story = []
    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    i = 0; figure_no = 0; body_started = False
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1; continue
        if line == "---":
            story.append(HRFlowable(width="100%", thickness=1.0, color=colors.black, spaceBefore=6, spaceAfter=7))
        elif line.startswith("# "):
            story.extend([p(line[2:], title), Spacer(1, 2)])
        elif line.startswith("**RESEARCH ARTICLE"):
            story.append(p(line, article_type))
        elif line.startswith(("**Umesh Mahajan", "*Department of MCA", "**PRN No.:")):
            story.append(p(line, author))
        elif line.startswith("## "):
            if line.startswith("## 1.") and not body_started:
                story.append(NextPageTemplate("TwoColumn"))
                body_started = True
            story.append(p(line[3:], h1))
        elif line.startswith("### "):
            story.append(p(line[4:], h2))
        elif line.startswith("```mermaid"):
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                i += 1
            figure_no += 1
            img = arch if figure_no == 1 else workflow
            story.append(KeepTogether([Image(str(img), width=col_w, height=col_w * 430 / 1500), p(f"Figure {figure_no}. {'Overall system architecture' if figure_no == 1 else 'Proposed system workflow'}.", caption)]))
        elif line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[-| ]+\|$", lines[i+1]):
            rows=[]
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[-| ]+\|$", lines[i]):
                    rows.append([p(x.strip(), ParagraphStyle("cell", parent=normal, fontSize=7.5, leading=9)) for x in lines[i].strip("|").split("|")])
                i += 1
            widths=[col_w/len(rows[0])]*len(rows[0])
            t=Table(rows, colWidths=widths, repeatRows=1)
            t.setStyle(TableStyle([("GRID",(0,0),(-1,-1),0.25,colors.HexColor("#9ab")),("BACKGROUND",(0,0),(-1,0),colors.HexColor("#dceff5")),("VALIGN",(0,0),(-1,-1),"TOP"),("LEFTPADDING",(0,0),(-1,-1),3),("RIGHTPADDING",(0,0),(-1,-1),3),("TOPPADDING",(0,0),(-1,-1),3),("BOTTOMPADDING",(0,0),(-1,-1),3)]))
            story.extend([t, Spacer(1,5)])
            continue
        elif line.startswith("**Figure"):
            story.append(p(line, caption))
            if "Figure 3." in line:
                story.extend([Image(str(ASSETS / "platform_snapshot.png"), width=col_w, height=col_w * 700 / 1500), Spacer(1, 4)])
            elif "Figure 4." in line:
                story.extend([Image(str(ASSETS / "fuel_snapshot.png"), width=col_w, height=col_w * 700 / 1500), Spacer(1, 4)])
        else:
            story.append(p(line, normal))
        i += 1
    doc.build(story)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
