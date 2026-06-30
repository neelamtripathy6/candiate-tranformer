import pdfplumber
import re

def read_resume(path):
    text = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            text += page.extract_text() + "\n"
    return text


def extract_email(text):
    pattern = r'[a-zA-Z0-9_.+-]+@[a-zA-Z0-9-]+\.[a-zA-Z0-9-.]+'
    match = re.search(pattern, text)

    if match:
        return match.group()
    return None
def extract_phone(text):
    pattern = r'(\+?\d{1,3}[-\s]?)?\d{10}'
    match = re.search(pattern, text)

    if match:
        return match.group()
    return None
def extract_skills(text):
    skills_db = [
        "python", "java", "c++", "sql", "excel",
        "power bi", "tableau", "machine learning",
        "deep learning", "nlp", "pandas", "numpy",
        "data analysis", "communication"
    ]

    text = text.lower()
    found_skills = []

    for skill in skills_db:
        if skill in text:
            found_skills.append(skill)

    return found_skills