from pathlib import Path
import re

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_SECTION
from docx.enum.table import WD_TABLE_ALIGNMENT, WD_CELL_VERTICAL_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt

ROOT = Path(__file__).resolve().parents[1]
SOURCE = ROOT / "AutoTrust_Research_Paper.md"
OUTPUT = ROOT / "AutoTrust_Research_Paper_Final.docx"
ASSETS = ROOT / "tools" / "paper_assets"


def shade(cell, fill):
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:fill"), fill)
    tc_pr.append(shd)


def set_columns(section, count=2, spacing=360):
    sect_pr = section._sectPr
    cols = sect_pr.first_child_found_in("w:cols")
    if cols is None:
        cols = OxmlElement("w:cols")
        sect_pr.append(cols)
    cols.set(qn("w:num"), str(count))
    cols.set(qn("w:space"), str(spacing))


def text_run(paragraph, value, bold=False, italic=False):
    run = paragraph.add_run(value)
    run.bold = bold
    run.italic = italic
    run.font.name = "Times New Roman"
    run._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    return run


def add_inline(paragraph, value):
    parts = re.split(r"(\*\*[^*]+\*\*|\*[^*]+\*|`[^`]+`)", value)
    for part in parts:
        if not part:
            continue
        if part.startswith("**"):
            text_run(paragraph, part[2:-2], bold=True)
        elif part.startswith("*"):
            text_run(paragraph, part[1:-1], italic=True)
        elif part.startswith("`"):
            run = text_run(paragraph, part[1:-1])
            run.font.name = "Consolas"
        else:
            text_run(paragraph, part)


def add_rule(doc):
    paragraph = doc.add_paragraph()
    paragraph.paragraph_format.space_before = Pt(4)
    paragraph.paragraph_format.space_after = Pt(5)
    p_pr = paragraph._p.get_or_add_pPr()
    borders = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "8")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), "000000")
    borders.append(bottom)
    p_pr.append(borders)


def main():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Inches(0.85)
    section.bottom_margin = Inches(0.85)
    section.left_margin = Inches(0.85)
    section.right_margin = Inches(0.85)
    styles = doc.styles
    styles["Normal"].font.name = "Times New Roman"
    styles["Normal"].font.size = Pt(11.5)
    styles["Normal"]._element.rPr.rFonts.set(qn("w:eastAsia"), "Times New Roman")
    for name, size in [("Title", 21), ("Heading 1", 13), ("Heading 2", 11.5), ("Heading 3", 10.5)]:
        styles[name].font.name = "Times New Roman"
        styles[name].font.size = Pt(size)
        styles[name].font.bold = True

    lines = SOURCE.read_text(encoding="utf-8").splitlines()
    i = 0
    body_started = False
    while i < len(lines):
        line = lines[i].rstrip()
        if not line:
            i += 1
            continue
        if line == "---":
            add_rule(doc)
        elif line.startswith("# "):
            p = doc.add_paragraph(style="Title")
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            text_run(p, line[2:])
        elif line.startswith("## "):
            if line.startswith("## 1.") and not body_started:
                body_section = doc.add_section(WD_SECTION.NEW_PAGE)
                body_section.top_margin = Inches(0.75)
                body_section.bottom_margin = Inches(0.75)
                body_section.left_margin = Inches(0.75)
                body_section.right_margin = Inches(0.75)
                set_columns(body_section)
                body_started = True
            elif body_started and line.startswith(("## 4.", "## 5.", "## 6.", "## 8.", "## 10.", "## 12.")):
                doc.add_page_break()
            doc.add_heading(line[3:], level=1)
        elif line.startswith("### "):
            doc.add_heading(line[4:], level=2)
        elif line.startswith("```mermaid"):
            i += 1
            while i < len(lines) and not lines[i].startswith("```"):
                i += 1
            image_name = "architecture.png" if not hasattr(main, "figure_count") else "workflow.png"
            main.figure_count = getattr(main, "figure_count", 0) + 1
            image_path = ASSETS / image_name
            if image_path.exists():
                p = doc.add_paragraph()
                p.alignment = WD_ALIGN_PARAGRAPH.CENTER
                p.add_run().add_picture(str(image_path), width=Inches(3.15))
        elif line.startswith("|") and i + 1 < len(lines) and re.match(r"^\|[-| ]+\|$", lines[i + 1]):
            rows = []
            while i < len(lines) and lines[i].startswith("|"):
                if not re.match(r"^\|[-| ]+\|$", lines[i]):
                    rows.append([c.strip() for c in lines[i].strip("|").split("|")])
                i += 1
            table = doc.add_table(rows=0, cols=len(rows[0]))
            table.style = "Table Grid"
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            for r_idx, row in enumerate(rows):
                cells = table.add_row().cells
                for c_idx, value in enumerate(row):
                    cells[c_idx].vertical_alignment = WD_CELL_VERTICAL_ALIGNMENT.CENTER
                    p = cells[c_idx].paragraphs[0]
                    add_inline(p, value)
                    if r_idx == 0:
                        shade(cells[c_idx], "D9EAF7")
                        for run in p.runs:
                            run.bold = True
            continue
        elif line.startswith("**Figure"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(p, line)
            chart = None
            if "Figure 3." in line:
                chart = ASSETS / "platform_snapshot.png"
            elif "Figure 4." in line:
                chart = ASSETS / "fuel_snapshot.png"
            if chart and chart.exists():
                pic = doc.add_paragraph()
                pic.alignment = WD_ALIGN_PARAGRAPH.CENTER
                pic.add_run().add_picture(str(chart), width=Inches(3.1))
        elif line.startswith("**RESEARCH ARTICLE"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            add_inline(p, line)
        elif line.startswith(("**Umesh Mahajan", "*Department of MCA", "**PRN No.:")):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.LEFT
            add_inline(p, line)
        elif line.startswith("**") and line.endswith("**"):
            p = doc.add_paragraph()
            p.alignment = WD_ALIGN_PARAGRAPH.CENTER
            add_inline(p, line)
        else:
            p = doc.add_paragraph()
            p.paragraph_format.space_after = Pt(5)
            p.paragraph_format.line_spacing = 1.15
            add_inline(p, line)
        i += 1

    doc.core_properties.title = "AutoTrust Research Paper"
    doc.core_properties.subject = "Used-car valuation and purchase decision support"
    doc.core_properties.author = "Umesh Mahajan"
    main.figure_count = 0
    doc.save(OUTPUT)
    print(f"Created {OUTPUT}")


if __name__ == "__main__":
    main()
