import json


with open("backend/app/data/skills_db.json", "r") as file:
    SKILLS_DB = json.load(file)



def extract_skills(text: str):
    found_skills = []

    text_lower = text.lower()

    for skill in SKILLS_DB:
        if skill.lower() in text_lower:
            found_skills.append(skill)

    return list(set(found_skills))