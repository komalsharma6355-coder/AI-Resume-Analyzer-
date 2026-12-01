
import pandas as pd
import re
from pathlib import Path


def extract_skills(resume_text):

    # Load CSV from the same folder as this Python file
    csv_path = Path(__file__).resolve().parent / "Skills.csv"

    df = pd.read_csv(csv_path)

    skills = df["Skill"].dropna().tolist()

    resume_text = resume_text.lower()

    found_skills = []

    for skill in skills:

        skill_lower = str(skill).lower().strip()

        pattern = r"(?<!\w)" + re.escape(skill_lower) + r"(?!\w)"

        if re.search(pattern, resume_text):
            found_skills.append(str(skill).strip())

    # Remove duplicates
    unique_skills = list(dict.fromkeys(found_skills))

    return unique_skills
