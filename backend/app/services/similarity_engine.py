from sentence_transformers import SentenceTransformer
from sklearn.metrics.pairwise import cosine_similarity
import numpy as np

from backend.app.services.skill_extractor import extract_skills


model = SentenceTransformer('all-MiniLM-L6-v2')



def analyze_resume(resume_skills, job_description):

    jd_skills = extract_skills(job_description)

    resume_text = " ".join(resume_skills)
    jd_text = " ".join(jd_skills)

    resume_embedding = model.encode([resume_text])
    jd_embedding = model.encode([jd_text])

    similarity = cosine_similarity(
        resume_embedding,
        jd_embedding
    )[0][0]

    similarity_score = float(round(similarity * 100, 2))

    missing_skills = list(
        set(jd_skills) - set(resume_skills)
    )

    matched_skills = list(
        set(jd_skills).intersection(set(resume_skills))
    )

    return {
        "similarity_score": similarity_score,
        "matched_skills": matched_skills,
        "missing_skills": missing_skills,
        "required_skills": jd_skills
    }