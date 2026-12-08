"""Turn the generated playbook text into DOCX or PDF bytes."""
from io import BytesIO

from docx import Document
from fpdf import FPDF

TITLE = "Ransomware Incident Response Playbook"


def to_docx(text):
    document = Document()
    document.add_heading(TITLE, level=1)
    for line in text.splitlines():
        document.add_paragraph(line)
    buffer = BytesIO()
    document.save(buffer)
    return buffer.getvalue()


def to_pdf(text):
    pdf = FPDF()
    pdf.add_page()
    pdf.set_font("Helvetica", "B", 14)
    pdf.multi_cell(0, 8, TITLE, new_x="LMARGIN", new_y="NEXT")
    pdf.set_font("Helvetica", size=11)
    # The built-in PDF fonts only support Latin-1 characters.
    safe = text.encode("latin-1", "replace").decode("latin-1")
    for line in safe.splitlines():
        pdf.multi_cell(0, 6, line or " ", new_x="LMARGIN", new_y="NEXT")
    return bytes(pdf.output())
