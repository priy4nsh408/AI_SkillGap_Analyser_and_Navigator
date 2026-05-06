
def calculate_ats_score(resume_skills, jd_skills):

    matched = len(
        set(resume_skills).intersection(set(jd_skills))
    )

    total = len(jd_skills)

    if total == 0:
        return 0

    score = (matched / total) * 100

    return round(score, 2)