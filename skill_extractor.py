import pandas as pd
import re


def extract_skills(resume_text):

    df = pd.read_csv("dataset/skills.csv")

    skills = df["Skill"].dropna().tolist()

    resume_text = resume_text.lower()

    found_skills = []

    for skill in skills:

        skill_lower = skill.lower().strip()

        # Exact phrase/skill search
        pattern = r"(?<!\w)" + re.escape(skill_lower) + r"(?!\w)"

        if re.search(pattern, resume_text):
            found_skills.append(skill.strip())

    # Remove duplicates while preserving order
    unique_skills = list(dict.fromkeys(found_skills))

    return unique_skills