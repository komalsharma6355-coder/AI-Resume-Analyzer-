def generate_interview_questions(skills, resume_text="", number_of_questions=10):

    questions = []

    for skill in skills:
        questions.append({
            "skill": skill,
            "question": f"Explain your experience with {skill}."
        })

    return questions[:number_of_questions]
import random


QUESTION_BANK = {

    "python": [
        "What is Python and why is it popular for software development?",
        "What is the difference between a list, tuple, set, and dictionary in Python?",
        "What are Python decorators?",
        "Explain exception handling in Python.",
        "What is the difference between shallow copy and deep copy?",
    ],

    "java": [
        "What are the main features of Java?",
        "Explain the difference between JDK, JRE, and JVM.",
        "What is inheritance in Java?",
        "What is method overloading and method overriding?",
        "Explain the concept of interfaces in Java.",
    ],

    "sql": [
        "What is SQL and why is it used?",
        "What is the difference between WHERE and HAVING?",
        "Explain INNER JOIN, LEFT JOIN, and RIGHT JOIN.",
        "What is normalization in databases?",
        "What is the difference between DELETE, DROP, and TRUNCATE?",
    ],

    "machine learning": [
        "What is Machine Learning?",
        "What is the difference between supervised and unsupervised learning?",
        "What is overfitting and how can you prevent it?",
        "What is the difference between classification and regression?",
        "What is cross-validation?",
    ],

    "html": [
        "What is HTML?",
        "What is the difference between div and span?",
        "What are semantic HTML elements?",
        "What is the purpose of HTML forms?",
    ],

    "css": [
        "What is CSS?",
        "Explain the CSS box model.",
        "What is the difference between Flexbox and Grid?",
        "What is CSS specificity?",
    ],

    "javascript": [
        "What is JavaScript?",
        "What is the difference between var, let, and const?",
        "What is a closure in JavaScript?",
        "What is the difference between == and ===?",
        "Explain promises in JavaScript.",
    ],

    "react": [
        "What is React?",
        "What are React components?",
        "What are props and state in React?",
        "What is the use of React Hooks?",
        "What is the virtual DOM?",
    ],

    "pandas": [
        "What is Pandas?",
        "What is a DataFrame?",
        "How do you handle missing values in Pandas?",
        "What is the difference between loc and iloc?",
    ],

    "numpy": [
        "What is NumPy?",
        "Why is NumPy faster than normal Python lists?",
        "What is a NumPy array?",
        "Explain broadcasting in NumPy.",
    ],

    "tensorflow": [
        "What is TensorFlow?",
        "What is a neural network?",
        "What is an activation function?",
        "What is backpropagation?",
    ],

    "git": [
        "What is Git?",
        "What is the difference between Git and GitHub?",
        "What is a Git branch?",
        "What is the difference between git pull and git fetch?",
    ]
}


def generate_interview_questions(skills, resume_text="", number_of_questions=10):

    questions = []

    # Normalize skills
    normalized_skills = [
        str(skill).strip().lower()
        for skill in skills
    ]

    # Generate skill-specific questions
    for skill in normalized_skills:

        if skill in QUESTION_BANK:

            for question in QUESTION_BANK[skill]:

                questions.append({
                    "skill": skill.title(),
                    "question": question
                })

    # Remove duplicate questions
    unique_questions = []

    seen = set()

    for item in questions:

        question = item["question"]

        if question not in seen:
            unique_questions.append(item)
            seen.add(question)

    # Randomize questions
    random.shuffle(unique_questions)

    # Limit questions
    unique_questions = unique_questions[:number_of_questions]

    # Add resume-based questions
    resume_questions = [
        {
            "skill": "Resume",
            "question": "Can you explain your most important project mentioned in your resume?"
        },
        {
            "skill": "Resume",
            "question": "What was your specific contribution to the projects mentioned in your resume?"
        },
        {
            "skill": "Resume",
            "question": "What was the biggest challenge you faced during your project and how did you solve it?"
        },
        {
            "skill": "Resume",
            "question": "Which skill mentioned in your resume are you most confident about?"
        },
        {
            "skill": "Resume",
            "question": "Can you explain one achievement mentioned in your resume?"
        }
    ]

    # Add resume questions if required
    remaining = number_of_questions - len(unique_questions)

    if remaining > 0:

        random.shuffle(resume_questions)

        unique_questions.extend(
            resume_questions[:remaining]
        )

    return unique_questions[:number_of_questions]