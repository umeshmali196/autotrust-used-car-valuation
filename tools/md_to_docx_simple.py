import os
import sys
from docx import Document
from docx.shared import Pt

INPUT = os.path.join(os.path.dirname(__file__), '..', 'AutoTrust_Research_Paper.md')
OUTPUT = os.path.join(os.path.dirname(__file__), '..', 'AutoTrust_Research_Paper.docx')

if not os.path.exists(INPUT):
    print('Input file not found:', INPUT)
    sys.exit(1)

with open(INPUT, 'r', encoding='utf-8') as f:
    lines = f.readlines()

doc = Document()
style = doc.styles['Normal']
font = style.font
font.name = 'Times New Roman'
font.size = Pt(11)

in_list = False
for line in lines:
    s = line.rstrip('\n')
    if not s:
        in_list = False
        doc.add_paragraph('')
        continue
    # Headings
    if s.startswith('# '):
        doc.add_heading(s[2:].strip(), level=1)
        continue
    if s.startswith('## '):
        doc.add_heading(s[3:].strip(), level=2)
        continue
    if s.startswith('### '):
        doc.add_heading(s[4:].strip(), level=3)
        continue
    # Lists
    if s.lstrip().startswith('- '):
        text = s.lstrip()[2:]
        p = doc.add_paragraph(style='List Bullet')
        p.add_run(text)
        in_list = True
        continue
    if s.lstrip().startswith('1. ') or s.lstrip().startswith('2. '):
        text = s.lstrip()
        p = doc.add_paragraph(style='List Number')
        p.add_run(text)
        in_list = True
        continue
    # Code fences
    if s.startswith('```'):
        # Simple handling: skip code fence markers
        continue
    # Blockquotes
    if s.startswith('> '):
        p = doc.add_paragraph(s[2:].strip())
        p.style = 'Intense Quote'
        continue
    # Else normal paragraph
    doc.add_paragraph(s)

# Save
try:
    doc.save(OUTPUT)
    print('Saved DOCX to', OUTPUT)
except Exception as e:
    print('Failed to save DOCX:', e)
    sys.exit(1)
