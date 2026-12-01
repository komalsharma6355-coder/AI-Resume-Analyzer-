import streamlit as st

from pdf_reader import extract_text_from_pdf
from skill_extractor import extract_skills
from resume_score import calculate_resume_score
from job_predictor import predict_job_role
from ats_score import calculate_ats_score
from interview_questions import generate_interview_questions
from chart_generator import create_skill_chart
from report_generator import generate_report

# --------------------------------
# Page Configuration
# --------------------------------

st.set_page_config(
    page_title="AI Resume Analyzer",
    page_icon="🤖",
    layout="wide"
)

# --------------------------------
# Custom CSS
# --------------------------------

st.markdown("""
<style>

/* Main Background */
.stApp {
    background: linear-gradient(135deg, #0f172a, #111827);
}

/* Main Title */
.main-title {
    font-size: 45px;
    font-weight: bold;
    text-align: center;
    color: #ffffff;
    margin-bottom: 5px;
}

/* Subtitle */
.subtitle {
    text-align: center;
    font-size: 20px;
    color: #94a3b8;
    margin-bottom: 35px;
}

/* Section Titles */
.section-title {
    font-size: 26px;
    font-weight: bold;
    color: #38bdf8;
    margin-top: 25px;
    margin-bottom: 15px;
}

/* Skill Badge */
.skill-badge {
    display: inline-block;
    background: #2563eb;
    color: white;
    padding: 8px 15px;
    margin: 5px;
    border-radius: 20px;
    font-size: 15px;
}

/* Interview Question Card */
.question-card {
    background: #1e293b;
    padding: 18px;
    border-radius: 12px;
    border-left: 5px solid #38bdf8;
    margin-bottom: 15px;
}

/* Footer */
.footer {
    text-align: center;
    color: #64748b;
    padding: 30px;
}

</style>
""", unsafe_allow_html=True)


# --------------------------------
# Imports
# --------------------------------


# --------------------------------
# Imports
# --------------------------------

import streamlit as st

from pdf_reader import extract_text_from_pdf
from skill_extractor import extract_skills
from resume_score import calculate_resume_score
from job_predictor import predict_job_role
from ats_score import calculate_ats_score
from interview_questions import generate_interview_questions
from chart_generator import create_skill_chart
from report_generator import generate_report



# --------------------------------
# Header
# --------------------------------

st.markdown("""
<div class="main-title">
🤖 AI Resume Analyzer
</div>

<div class="subtitle">
Upload • Analyze • Discover Skills • Generate Interview Questions
</div>
""", unsafe_allow_html=True)

st.divider()


# --------------------------------
# Sidebar
# --------------------------------

with st.sidebar:

    st.title("🤖 Resume Analyzer")

    st.divider()

    st.write("### 🚀 Features")

    st.write("📄 Resume Text Extraction")
    st.write("🛠 Skill Detection")
    st.write("📊 Resume Analysis")
    st.write("🎯 Job Role Prediction")
    st.write("⭐ ATS Score")
    st.write("🎤 Interview Questions")
    st.write("📑 PDF Report")

    st.divider()

    st.caption("Powered by Python & Machine Learning")


# --------------------------------
# Upload Resume
# --------------------------------

uploaded_file = st.file_uploader(
    "📤 Upload Resume (PDF Only)",
    type=["pdf"]
)


# --------------------------------
# Main Program
# --------------------------------

if uploaded_file is not None:

    st.success("✅ Resume Uploaded Successfully")

    st.write(f"**Filename:** {uploaded_file.name}")

    # --------------------------------
    # Extract Resume Text
    # --------------------------------

    resume_text = extract_text_from_pdf(uploaded_file)

    st.divider()


    # --------------------------------
    # Extracted Resume
    # --------------------------------

    st.subheader("📄 Extracted Resume")

    st.text_area(
        "Resume Content",
        resume_text,
        height=300
    )

    st.divider()


    # --------------------------------
    # Skill Extraction
    # --------------------------------

    st.markdown(
        '<div class="section-title">🛠 Detected Skills</div>',
        unsafe_allow_html=True
    )

    skills = extract_skills(resume_text)

    if len(skills) > 0:

        skill_html = ""

        for skill in skills:
            skill_html += f'<span class="skill-badge">{skill}</span>'

        st.markdown(skill_html, unsafe_allow_html=True)

    else:

        st.warning("No Skills Found")

    st.divider()


    # --------------------------------
    # Resume Score
    # --------------------------------

    score, suggestions = calculate_resume_score(resume_text)

    st.markdown(
        '<div class="section-title">📊 Resume Analysis</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:

        st.metric(
            "Resume Score",
            f"{score}/100"
        )

    with col2:

        st.metric(
            "Skills Found",
            len(skills)
        )

    with col3:

        if score >= 80:
            status = "Excellent ⭐"

        elif score >= 60:
            status = "Good 👍"

        else:
            status = "Needs Improvement"

        st.metric(
            "Status",
            status
        )

    # Progress Bar

    st.progress(int(score))

    if score >= 80:
        st.success("Excellent Resume! Your resume looks strong. ⭐")

    elif score >= 60:
        st.info("Good Resume! Some improvements can make it better. 👍")

    else:
        st.warning("Your resume needs improvement.")

    st.divider()


    # --------------------------------
    # Resume Suggestions
    # --------------------------------

    st.subheader("💡 Resume Suggestions")

    if len(suggestions) == 0:

        st.success("No Suggestions Required 🎉")

    else:

        for suggestion in suggestions:
            st.warning(suggestion)

    st.divider()


    # --------------------------------
    # Job Prediction
    # --------------------------------

    st.subheader("🎯 Predicted Job Role")

    result = predict_job_role(resume_text)

    if isinstance(result, tuple):

        job_role = result[0]
        confidence = result[1]

    else:

        job_role = result
        confidence = 100

    st.success(f"Predicted Role: {job_role}")

    st.info(f"Prediction Confidence: {confidence:.2f}%")

    st.divider()


    # --------------------------------
    # ATS Score
    # --------------------------------

    ats_score, missing_skills = calculate_ats_score(
        resume_text,
        job_role
    )

    st.subheader("⭐ ATS Score")

    st.progress(int(ats_score))

    st.metric(
        "ATS Score",
        f"{ats_score}/100"
    )

    st.divider()


    # --------------------------------
    # Dashboard
    # --------------------------------

    st.markdown(
        '<div class="section-title">📊 Performance Dashboard</div>',
        unsafe_allow_html=True
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric(
            "Resume Score",
            f"{score}/100"
        )

    with col2:
        st.metric(
            "ATS Score",
            f"{ats_score}/100"
        )

    with col3:
        st.metric(
            "Job Role",
            job_role
        )

    st.divider()


    # --------------------------------
    # Missing Skills
    # --------------------------------

    st.subheader("❌ Missing Skills")

    if len(missing_skills) == 0:

        st.success("No Missing Skills 🎉")

    else:

        missing_html = ""

        for skill in missing_skills:
            missing_html += f'<span class="skill-badge">{skill}</span>'

        st.markdown(missing_html, unsafe_allow_html=True)

    st.divider()


    # --------------------------------
    # Skills Chart
    # --------------------------------

    st.subheader("📊 Skills Chart")

    if len(skills) > 0:

        create_skill_chart(skills)

        st.image(
            "skills_chart.png",
            use_container_width=True
        )

    else:

        st.warning("No skills available for chart.")

    st.divider()


    # --------------------------------
    # Interview Questions
    # --------------------------------


    # --------------------------------
    # Interview Questions
    # --------------------------------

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

            st.markdown(f"### Q{i}. {item['question']}")

            st.caption(f"Related Skill: {item['skill']}")

    st.divider()

    # --------------------------------
    # PDF Report
    # --------------------------------

    st.subheader("📄 Download Resume Report")

    generate_report(
        "resume_report.pdf",
        score,
        ats_score,
        job_role,
        skills,
        suggestions
    )

    with open("resume_report.pdf", "rb") as pdf:

        st.download_button(
            label="⬇ Download PDF Report",
            data=pdf,
            file_name="Resume_Report.pdf",
            mime="application/pdf"
        )


# --------------------------------
# No Resume Uploaded
# --------------------------------

else:

    st.info("📄 Please Upload a Resume to Start Analysis")


# --------------------------------
# Footer
# --------------------------------

st.markdown("""
<div class="footer">
    🤖 AI Resume Analyzer | Built with Python, Streamlit & Machine Learning
</div>
""", unsafe_allow_html=True)



# --------------------------------
# Footer
# --------------------------------

st.markdown("""
<div class="footer">
    🤖 AI Resume Analyzer | Built with Python, Streamlit & Machine Learning
</div>
""", unsafe_allow_html=True)
