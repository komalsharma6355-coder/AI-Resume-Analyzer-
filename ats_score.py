ROLE_SKILLS = {

    "Python Developer": [
        "python", "django", "flask", "sql", "git", "oop"
    ],

    "Java Developer": [
        "java", "spring", "hibernate", "mysql", "git"
    ],

    "Web Designing": [
        "html",
        "css",
        "javascript",
        "bootstrap",
        "react",
        "responsive"
    ],

    "Data Science": [
        "python",
        "machine learning",
        "pandas",
        "numpy",
        "tensorflow",
        "sql"
    ],

    "DevOps Engineer": [
        "docker",
        "kubernetes",
        "aws",
        "linux",
        "jenkins",
        "git"
    ]

}


def calculate_ats_score(resume_text, job_role):

    resume = resume_text.lower()

    required = ROLE_SKILLS.get(job_role, [])

    found = []

    missing = []

    for skill in required:

        if skill.lower() in resume:

            found.append(skill)

        else:

            missing.append(skill)

    if len(required) == 0:

        return 50, []

    score = int((len(found) / len(required)) * 100)

    return score, missing