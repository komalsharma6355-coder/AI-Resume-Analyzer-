def calculate_resume_score(resume_text):

    score = 0
    suggestions = []

    resume_text = resume_text.lower()

    # Education
    if "b.tech" in resume_text or "bachelor" in resume_text or "degree" in resume_text:
        score += 20
    else:
        suggestions.append("Add your Education details.")

    # Skills
    if "python" in resume_text or "java" in resume_text or "sql" in resume_text:
        score += 20
    else:
        suggestions.append("Mention your technical skills.")

    # Projects
    if "project" in resume_text or "projects" in resume_text:
        score += 20
    else:
        suggestions.append("Add at least 2 Projects.")

    # Experience
    if "experience" in resume_text or "internship" in resume_text:
        score += 20
    else:
        suggestions.append("Mention Internship or Experience.")

    # Certifications
    if "certificate" in resume_text or "certification" in resume_text:
        score += 20
    else:
        suggestions.append("Add Certifications.")

    return score, suggestions