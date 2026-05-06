from pydantic import BaseModel
from typing import List


class RegisterSchema(BaseModel):
    username: str
    email: str
    password: str


class LoginSchema(BaseModel):
    email: str
    password: str


class AnalyzeSchema(BaseModel):
    user_email: str
    job_description: str


class AnalysisResponse(BaseModel):
    similarity_score: float
    matched_skills: List[str]
    missing_skills: List[str]
    ats_score: float