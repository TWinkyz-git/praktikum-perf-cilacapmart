"""Helper dokumen .docx untuk laporan praktikum 7."""
import os
from docx import Document
from docx.shared import Pt, Inches, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT

IMG = r"D:\praktikum\cilacapmart-target\laporan\img"
OUT = r"D:\praktikum\cilacapmart-target\laporan\Laporan Praktikum 7 - Muhammad Raihan Dwi Handika.docx"
REPO = "https://github.com/TWinkyz-git/praktikum-perf-cilacapmart"
OUT2 = r"D:\praktikum\cilacapmart-target\laporan\Laporan Praktikum 7 - Muhammad Raihan Dwi Handika (revisi).docx"
OUT3 = r"D:\praktikum\cilacapmart-target\laporan\Laporan Praktikum 7 - Muhammad Raihan Dwi Handika (revisi 2).docx"

doc = Document()
st = doc.styles["Normal"]
st.font.name = "Times New Roman"
st.font.size = Pt(11)
st.paragraph_format.space_after = Pt(4)
st.paragraph_format.line_spacing = 1.15


def h(text, level=1):
    par = doc.add_heading(text, level=level)
    for r in par.runs:
        r.font.name = "Times New Roman"
        r.font.color.rgb = RGBColor(0, 0, 0)
    return par


def p(text, bold=False, italic=False, size=None, align=None):
    par = doc.add_paragraph()
    run = par.add_run(text)
    run.bold, run.italic = bold, italic
    if size:
        run.font.size = Pt(size)
    if align:
        par.alignment = align
    return par


def code(text):
    par = doc.add_paragraph()
    run = par.add_run(text)
    run.font.name = "Consolas"
    run.font.size = Pt(9)
    par.paragraph_format.left_indent = Inches(0.25)
    par.paragraph_format.space_after = Pt(2)
    return par


def table(headers, rows, widths=None):
    t = doc.add_table(rows=1, cols=len(headers))
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, name in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ""
        run = cell.paragraphs[0].add_run(name)
        run.bold = True
        run.font.size = Pt(9.5)
    for row in rows:
        cells = t.add_row().cells
        for i, val in enumerate(row):
            cells[i].text = ""
            run = cells[i].paragraphs[0].add_run(str(val))
            run.font.size = Pt(9.5)
    if widths:
        for r in t.rows:
            for i, w in enumerate(widths):
                r.cells[i].width = Inches(w)
    doc.add_paragraph()
    return t


def figure(name, caption, width=6.0):
    path = os.path.join(IMG, name)
    if os.path.exists(path):
        doc.add_picture(path, width=Inches(width))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        p("[gambar " + name + " tidak ditemukan]", italic=True)
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = cap.add_run(caption)
    run.italic, run.font.size = True, Pt(9)


def slot(caption, petunjuk, height_cm=6.0):
    """Kotak kosong untuk ditempeli screenshot sendiri, plus keterangan gambar."""
    t = doc.add_table(rows=1, cols=1)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    cell = t.rows[0].cells[0]
    cell.width = Inches(6.0)
    cell.text = ""
    par = cell.paragraphs[0]
    par.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = par.add_run("[ TEMPEL SCREENSHOT DI SINI ]")
    run.bold = True
    run.font.size = Pt(10)
    note = cell.add_paragraph()
    note.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r2 = note.add_run(petunjuk)
    r2.italic, r2.font.size = True, Pt(9)
    for _ in range(int(height_cm * 2)):
        cell.add_paragraph()
    cap = doc.add_paragraph()
    cap.alignment = WD_ALIGN_PARAGRAPH.CENTER
    rc = cap.add_run(caption)
    rc.italic, rc.font.size = True, Pt(9)
    return t
