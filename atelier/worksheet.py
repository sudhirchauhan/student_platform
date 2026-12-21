"""Typeset only learner-facing material for the PDF reader."""

from io import BytesIO
from xml.sax.saxutils import escape

from reportlab.lib.pagesizes import A4
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.units import mm
from reportlab.platypus import (
    KeepTogether,
    PageBreak,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)
from reportlab.platypus.flowables import HRFlowable


def printable(pack):
    out = BytesIO()
    doc = SimpleDocTemplate(
        out,
        pagesize=A4,
        title=pack["title"],
        leftMargin=18 * mm,
        rightMargin=18 * mm,
        topMargin=19 * mm,
        bottomMargin=17 * mm,
    )
    title = ParagraphStyle(
        "Title", fontName="Helvetica-Bold", fontSize=19, leading=23, spaceAfter=16
    )
    body = ParagraphStyle(
        "Text", fontName="Times-Roman", fontSize=14, leading=21, spaceAfter=12
    )
    task = ParagraphStyle("Task", fontName="Helvetica", fontSize=11, leading=15)

    def footer(canvas, document):
        canvas.setFont("Helvetica", 9)
        canvas.drawString(19 * mm, A4[1] - 14 * mm, pack["subject"])
        canvas.drawRightString(
            A4[0] - 19 * mm, 10 * mm, f"Lernatelier   /   {document.page}"
        )

    story = [Paragraph(escape(pack["title"]), title)]
    for n, p in enumerate(pack["passage"], 1):
        story.append(Paragraph(f"<b>{n}</b> &nbsp; {escape(p)}", body))
    story.extend([PageBreak(), Paragraph("Aufgaben · " + escape(pack["title"]), title)])
    for code, prompt in pack["questions"].items():
        block = [Paragraph(f"<b>{code}</b> &nbsp; {escape(prompt)}", task)]
        for _ in range(4):
            block.extend(
                [
                    Spacer(1, 8 * mm),
                    HRFlowable(width="100%", thickness=0.4, color="#888888"),
                ]
            )
        block.append(Spacer(1, 4 * mm))
        story.append(KeepTogether(block))
    doc.build(story, onFirstPage=footer, onLaterPages=footer)
    return out.getvalue()
