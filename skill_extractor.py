skills_db = [
    "python",
    "java",
    "c++",
    "machine learning",
    "deep learning",
    "tensorflow",
    "pytorch",
    "sql",
    "mysql",
    "mongodb",
    "power bi",
    "tableau",
    "excel",
    "aws",
    "azure",
    "docker",
    "kubernetes",
    "data science"
]

def extract_skills(text):

    found_skills = []

    text = text.lower()

    for skill in skills_db:

        if skill in text:

            found_skills.append(skill)

    return list(set(found_skills))