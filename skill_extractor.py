SKILLS = [
    "python",
    "sql",
    "machine learning",
    "deep learning",
    "nlp",
    "power bi",
    "excel",
    "tableau",
    "tensorflow",
    "pytorch",
    "scikit learn",
    "git",
    "java",
    "c++",
    "data analysis",
    "statistics"
]


def extract_skills(text):

    found = []

    text = text.lower()

    for skill in SKILLS:
        if skill in text:
            found.append(skill)

    return found


def find_missing_skills(candidate_skills, jd_skills):

    missing = []

    for skill in jd_skills:

        if skill not in candidate_skills:
            missing.append(skill)

    return missing