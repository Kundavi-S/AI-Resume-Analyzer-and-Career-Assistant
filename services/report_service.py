from pathlib import Path
from reportlab.lib.pagesizes import A4
from reportlab.platypus import (
    SimpleDocTemplate,
    Paragraph,
    Spacer
)
from reportlab.lib.styles import getSampleStyleSheet
from xml.sax.saxutils import escape

from config import REPORT_DIR


def create_pdf_report(title, content):
    output_path = REPORT_DIR / "career_analysis_report.pdf"

    document = SimpleDocTemplate(
        str(output_path),
        pagesize=A4
    )

    styles = getSampleStyleSheet()
    story = [
        Paragraph(escape(title), styles["Title"]),
        Spacer(1, 20)
    ]

    for paragraph in content.split("\n"):
        if paragraph.strip():
            story.append(
                Paragraph(
                    escape(paragraph),
                    styles["BodyText"]
                )
            )
            story.append(Spacer(1, 8))

    document.build(story)

    return output_path