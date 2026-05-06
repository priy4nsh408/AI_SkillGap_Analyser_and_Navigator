import os

from fastapi import APIRouter
from fastapi import Depends
from fastapi import HTTPException

from sqlalchemy.orm import Session

from backend.app.database import get_db

from backend.app.schemas import AnalyzeSchema

from backend.app.models import AnalysisHistory

from backend.app.services.resume_parser import parse_resume
from backend.app.services.skill_extractor import extract_skills
from backend.app.services.similarity_engine import analyze_resume
from backend.app.services.ats_service import calculate_ats_score
from backend.app.services.ollama_service import generate_roadmap
from backend.app.services.youtube_service import get_youtube_courses


router = APIRouter()


@router.post("/analyze")
def analyze(
    data: AnalyzeSchema,
    db: Session = Depends(get_db)
):

    # Resume folder path
    resume_folder = "app/data/resumes"

    # Build full resume path
    resume_path = os.path.join(
        resume_folder,
        data.resume_name
    )

    # Check if resume exists
    if not os.path.exists(resume_path):

        raise HTTPException(
            status_code=404,
            detail="Resume file not found"
        )

    print("\n===================================")
    print("AI SKILL GAP ANALYZER")
    print("===================================")

    print("\nLoading Resume...")

    resume_text = parse_resume(resume_path)

    print("Resume Loaded Successfully")

    # Extract Resume Skills
    resume_skills = extract_skills(resume_text)

    print("\nExtracted Resume Skills:")
    print(resume_skills)

    # Analyze Resume
    result = analyze_resume(
        resume_skills,
        data.job_description
    )

    # ATS Score
    ats_score = calculate_ats_score(
        resume_skills,
        result["required_skills"]
    )

    # AI Roadmap
    roadmap = generate_roadmap(
        result["missing_skills"]
    )

    # YouTube Recommendations
    youtube_courses = {}

    for skill in result["missing_skills"]:

        youtube_courses[skill] = get_youtube_courses(skill)

    # Save History
    history = AnalysisHistory(

        user_email=data.user_email,

        job_role=data.job_description,

        similarity_score=float(
            result["similarity_score"]
        ),

        missing_skills=result["missing_skills"],

        recommendations={
            "roadmap": roadmap,
            "youtube_courses": youtube_courses
        }
    )

    db.add(history)

    db.commit()

    print("\nSimilarity Score:")
    print(result["similarity_score"])

    print("\nMatched Skills:")
    print(result["matched_skills"])

    print("\nMissing Skills:")
    print(result["missing_skills"])

    print("\nATS Score:")
    print(ats_score)

    return {

        "resume_used": data.resume_name,

        "similarity_score": result["similarity_score"],

        "matched_skills": result["matched_skills"],

        "missing_skills": result["missing_skills"],

        "ats_score": ats_score,

        "roadmap": roadmap,

        "youtube_courses": youtube_courses
    }