import os
import streamlit as st

from reportlab.platypus import SimpleDocTemplate, Paragraph
from reportlab.lib.styles import getSampleStyleSheet


def generate_report(filename, score, ats, role, skills, suggestions):

    folder = os.path.dirname(filename)

    if folder:
        os.makedirs(folder, exist_ok=True)

    doc = SimpleDocTemplate(filename)

    styles = getSampleStyleSheet()

    story = []

    story.append(
        Paragraph("<b>AI Resume Analyzer Report</b>", styles["Title"])
    )

    story.append(
        Paragraph(f"<b>Resume Score:</b> {score}/100", styles["BodyText"])
    )

    story.append(
        Paragraph(f"<b>ATS Score:</b> {ats}/100", styles["BodyText"])
    )

    story.append(
        Paragraph(f"<b>Predicted Job Role:</b> {role}", styles["BodyText"])
    )

    story.append(
        Paragraph("<br/><b>Detected Skills</b>", styles["Heading2"])
    )

    for skill in skills:
        story.append(
            Paragraph(f"• {skill}", styles["BodyText"])
        )

    story.append(
        Paragraph("<br/><b>Suggestions</b>", styles["Heading2"])
    )

    if len(suggestions) == 0:
        story.append(
            Paragraph("No Suggestions Required", styles["BodyText"])
        )
    else:
        for item in suggestions:
            story.append(
                Paragraph(f"• {item}", styles["BodyText"])
            )

    doc.build(story)

    st.divider()

st.subheader("🎤 AI Interview Questions")

if st.button("Generate Interview Questions"):

    interview_questions = generate_interview_questions(
        skills=skills,
        resume_text=resume_text,
        number_of_questions=10
    )

    st.session_state["interview_questions"] = interview_questions


if "interview_questions" in st.session_state:

    for i, item in enumerate(
        st.session_state["interview_questions"],
        start=1
    ):

        st.markdown(
            f"### Q{i}. {item['question']}"
        )

        st.caption(
            f"Related Skill: {item['skill']}"
        )
