
import os
from xml.sax.saxutils import escape

from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(filename, score, ats, role, skills, suggestions):

    folder = os.path.dirname(filename)

    if folder:
        os.makedirs(folder, exist_ok=True)

    doc = SimpleDocTemplate(filename)
    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("AI Resume Analyzer Report", styles["Title"])
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph(f"Resume Score: {escape(str(score))}/100", styles["BodyText"])
    )

    story.append(
        Paragraph(f"ATS Score: {escape(str(ats))}/100", styles["BodyText"])
    )

    story.append(
        Paragraph(f"Predicted Job Role: {escape(str(role))}", styles["BodyText"])
    )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph("Detected Skills", styles["Heading2"])
    )

    for skill in skills:
        story.append(
            Paragraph(f"- {escape(str(skill))}", styles["BodyText"])
        )

    story.append(Spacer(1, 15))

    story.append(
        Paragraph("Suggestions", styles["Heading2"])
    )

    if not suggestions:
        story.append(
            Paragraph("No Suggestions Required", styles["BodyText"])
        )
    else:
        for item in suggestions:
            story.append(
                Paragraph(f"- {escape(str(item))}", styles["BodyText"])
            )

    doc.build(story)
