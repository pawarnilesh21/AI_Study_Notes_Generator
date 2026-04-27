import io
import re
from docx import Document
from docx.shared import Pt, RGBColor, Inches
from docx.enum.text import WD_ALIGN_PARAGRAPH


def _add_markdown_content(doc: Document, text: str):
    """Parse basic markdown and add it to the Word document."""
    lines = text.split("\n")

    for line in lines:
        # Heading levels
        if line.startswith("### "):
            p = doc.add_heading(line[4:].strip(), level=3)
        elif line.startswith("## "):
            p = doc.add_heading(line[3:].strip(), level=2)
        elif line.startswith("# "):
            p = doc.add_heading(line[2:].strip(), level=1)
        # Horizontal rule → empty paragraph with bottom border effect
        elif line.strip() == "---":
            doc.add_paragraph("─" * 60)
        # Bullet list
        elif line.startswith("- ") or line.startswith("* "):
            clean = line[2:].strip()
            clean = re.sub(r"\*\*(.+?)\*\*", r"\1", clean)  # strip bold markers
            doc.add_paragraph(clean, style="List Bullet")
        # Empty line → blank paragraph
        elif line.strip() == "":
            doc.add_paragraph("")
        else:
            # Regular paragraph — handle inline bold
            p = doc.add_paragraph()
            parts = re.split(r"(\*\*.+?\*\*)", line)
            for part in parts:
                if part.startswith("**") and part.endswith("**"):
                    run = p.add_run(part[2:-2])
                    run.bold = True
                else:
                    p.add_run(part)


def export_docx(content: dict) -> bytes:
    """
    Build a DOCX from the generated study material and return as bytes.
    content keys: subject, difficulty, notes, mcqs, cheatsheet, flashcards
    """
    doc = Document()

    # ── Cover / Title ────────────────────────────────────────────────────────
    title_para = doc.add_heading("AI Study Notes Generator", level=0)
    title_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    sub_para = doc.add_paragraph(content["subject"])
    sub_para.alignment = WD_ALIGN_PARAGRAPH.CENTER
    sub_para.runs[0].font.size = Pt(16)
    sub_para.runs[0].bold = True

    diff_para = doc.add_paragraph(f"Difficulty: {content['difficulty']}")
    diff_para.alignment = WD_ALIGN_PARAGRAPH.CENTER

    doc.add_page_break()

    # ── Section 1: Notes ─────────────────────────────────────────────────────
    doc.add_heading("1. Structured Notes", level=1)
    _add_markdown_content(doc, content["notes"])
    doc.add_page_break()

    # ── Section 2: MCQs ─────────────────────────────────────────────────────
    doc.add_heading("2. Multiple Choice Questions", level=1)
    _add_markdown_content(doc, content["mcqs"])
    doc.add_page_break()

    # ── Section 3: Cheat Sheet ───────────────────────────────────────────────
    doc.add_heading("3. Cheat Sheet", level=1)
    _add_markdown_content(doc, content["cheatsheet"])
    doc.add_page_break()

    # ── Section 4: Flashcards ────────────────────────────────────────────────
    doc.add_heading("4. Flashcards", level=1)
    _add_markdown_content(doc, content["flashcards"])

    # ── Save to bytes ────────────────────────────────────────────────────────
    buffer = io.BytesIO()
    doc.save(buffer)
    buffer.seek(0)
    return buffer.read()
