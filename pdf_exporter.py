import io
from xhtml2pdf import pisa


def _markdown_to_html(text: str) -> str:
    """Convert basic markdown to HTML for PDF rendering."""
    import re
    lines = text.split("\n")
    html_lines = []

    for line in lines:
        # Headings
        if line.startswith("### "):
            html_lines.append(f"<h3>{line[4:]}</h3>")
        elif line.startswith("## "):
            html_lines.append(f"<h2>{line[3:]}</h2>")
        elif line.startswith("# "):
            html_lines.append(f"<h1>{line[2:]}</h1>")
        # Horizontal rule
        elif line.strip() == "---":
            html_lines.append("<hr/>")
        # Bullet points
        elif line.startswith("- ") or line.startswith("* "):
            html_lines.append(f"<li>{line[2:]}</li>")
        # Empty line
        elif line.strip() == "":
            html_lines.append("<br/>")
        else:
            # Inline bold **text**
            line = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", line)
            # Inline code `text`
            line = re.sub(r"`(.+?)`", r"<code>\1</code>", line)
            html_lines.append(f"<p>{line}</p>")

    return "\n".join(html_lines)


def export_pdf(content: dict) -> bytes:
    """
    Build a PDF from the generated study material and return as bytes.
    content keys: subject, difficulty, notes, mcqs, cheatsheet, flashcards
    """

    html = f"""
    <html>
    <head>
    <meta charset="utf-8"/>
    <style>
        body    {{ font-family: Arial, sans-serif; font-size: 11pt; color: #1a1a1a; margin: 40px; }}
        h1      {{ color: #2c3e50; font-size: 20pt; border-bottom: 2px solid #2c3e50; padding-bottom: 6px; }}
        h2      {{ color: #2980b9; font-size: 15pt; margin-top: 22px; }}
        h3      {{ color: #27ae60; font-size: 13pt; }}
        li      {{ margin-bottom: 4px; }}
        hr      {{ border: 0; border-top: 1px solid #ccc; margin: 14px 0; }}
        code    {{ background: #f4f4f4; padding: 1px 4px; border-radius: 3px; font-size: 10pt; }}
        .cover  {{ text-align: center; margin-top: 60px; margin-bottom: 40px; }}
        .section-title {{ background: #2c3e50; color: white; padding: 8px 12px;
                          font-size: 14pt; font-weight: bold; margin: 28px 0 14px 0; }}
    </style>
    </head>
    <body>

    <div class="cover">
        <h1>📚 AI Study Notes Generator</h1>
        <h2>{content['subject']}</h2>
        <p>Difficulty: <b>{content['difficulty']}</b></p>
    </div>

    <div class="section-title">1. Structured Notes</div>
    {_markdown_to_html(content['notes'])}

    <div class="section-title">2. Multiple Choice Questions</div>
    {_markdown_to_html(content['mcqs'])}

    <div class="section-title">3. Cheat Sheet</div>
    {_markdown_to_html(content['cheatsheet'])}

    <div class="section-title">4. Flashcards</div>
    {_markdown_to_html(content['flashcards'])}

    </body>
    </html>
    """

    pdf_buffer = io.BytesIO()
    pisa.CreatePDF(io.StringIO(html), dest=pdf_buffer)
    return pdf_buffer.getvalue()
