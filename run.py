from backend.app.services.resume_parser import parse_resume
from backend.app.services.skill_extractor import extract_skills
from backend.app.services.similarity_engine import analyze_resume
from backend.app.services.ats_service import calculate_ats_score
from backend.app.services.ollama_service import generate_roadmap
from backend.app.services.youtube_service import get_youtube_courses


print("\n===================================")
print("AI SKILL GAP ANALYZER")
print("===================================")

resume_path = input(
    "\nEnter Resume Path: "
)

job_description = """
We are looking for a Backend Python Developer
with experience in:

Python
FastAPI
Docker
Kubernetes
AWS
PostgreSQL
REST API
Linux
Git
"""

print("\nLoading Resume...")

resume_text = parse_resume(resume_path)

print("Resume Loaded Successfully")

resume_skills = extract_skills(
    resume_text
)

print("\nExtracted Resume Skills:")
print(resume_skills)

result = analyze_resume(
    resume_skills,
    job_description
)

ats_score = calculate_ats_score(
    resume_skills,
    result["required_skills"]
)

roadmap = generate_roadmap(
    result["missing_skills"]
)

youtube_courses = {}

for skill in result["missing_skills"]:

    youtube_courses[skill] = get_youtube_courses(skill)

print("\n===================================")
print("FINAL ANALYSIS")
print("===================================")

print("\nSimilarity Score:")
print(result["similarity_score"])

print("\nMatched Skills:")
print(result["matched_skills"])

print("\nMissing Skills:")
print(result["missing_skills"])

print("\nATS Score:")
print(ats_score)

print("\n===================================")
print("AI ROADMAP")
print("===================================")

print(roadmap)

print("\n===================================")
print("YOUTUBE COURSES")
print("===================================")

for skill, videos in youtube_courses.items():

    print(f"\n{skill} Courses:\n")

    for video in videos:

        print(video["title"])
        print(video["url"])