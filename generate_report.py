"""Generate report.pdf from report.md using reportlab."""
from __future__ import annotations

import argparse
from pathlib import Path

from reportlab.lib.enums import TA_LEFT
from reportlab.lib.pagesizes import LETTER
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.platypus import Paragraph, Preformatted, SimpleDocTemplate, Spacer


def md_to_flowables(md_text: str):
    styles = getSampleStyleSheet()
    heading1 = ParagraphStyle(
        "Heading1Custom", parent=styles["Heading1"], fontName="Helvetica-Bold", fontSize=16, spaceAfter=8, spaceBefore=12
    )
    heading2 = ParagraphStyle(
        "Heading2Custom", parent=styles["Heading2"], fontName="Helvetica-Bold", fontSize=14, spaceAfter=6, spaceBefore=10
    )
    body = ParagraphStyle("BodyCustom", parent=styles["BodyText"], alignment=TA_LEFT, spaceAfter=4)
    bullet = ParagraphStyle("BulletCustom", parent=body, leftIndent=12, bulletIndent=0, spaceAfter=2)
    code_style = ParagraphStyle("CodeCustom", parent=body, fontName="Courier", fontSize=9, leading=11)

    flowables = []
    in_code = False
    code_buffer = []

    for line in md_text.splitlines():
        stripped = line.strip("\n")

        if stripped.startswith("```"):
            if in_code:
                flowables.append(Preformatted("\n".join(code_buffer), style=code_style))
                code_buffer = []
                in_code = False
            else:
                in_code = True
                code_buffer = []
            continue

        if in_code:
            code_buffer.append(stripped)
            continue

        if not stripped:
            flowables.append(Spacer(1, 8))
            continue

        if stripped.startswith("# "):
            flowables.append(Paragraph(stripped[2:], style=heading1))
        elif stripped.startswith("## "):
            flowables.append(Paragraph(stripped[3:], style=heading2))
        elif stripped.startswith("- "):
            flowables.append(Paragraph(f"• {stripped[2:]}", style=bullet))
        else:
            flowables.append(Paragraph(stripped, style=body))

    if code_buffer:
        flowables.append(Preformatted("\n".join(code_buffer), style=code_style))

    return flowables


def generate_pdf(md_path: Path, pdf_path: Path) -> None:
    md_text = md_path.read_text(encoding="utf-8")
    doc = SimpleDocTemplate(str(pdf_path), pagesize=LETTER, leftMargin=40, rightMargin=40, topMargin=40, bottomMargin=40)
    story = md_to_flowables(md_text)
    doc.build(story)


def main():
    parser = argparse.ArgumentParser(description="Generate report.pdf from report.md.")
    parser.add_argument("--input", type=Path, default=Path("report.md"), help="Path to markdown source.")
    parser.add_argument("--output", type=Path, default=Path("report.pdf"), help="Path to output PDF.")
    args = parser.parse_args()

    generate_pdf(args.input, args.output)
    print(f"Generated PDF at: {args.output.resolve()}")


if __name__ == "__main__":
    main()
