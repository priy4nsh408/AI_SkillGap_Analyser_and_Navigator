from sqlalchemy import Column, Integer, String, Float, Text, JSON, TIMESTAMP
from sqlalchemy.sql import func

from backend.app.database import Base


class User(Base):
    __tablename__ = "users"

    id = Column(Integer, primary_key=True, index=True)
    username = Column(String(100))
    email = Column(String(255), unique=True)
    password = Column(String(255))


class AnalysisHistory(Base):
    __tablename__ = "analysis_history"

    id = Column(Integer, primary_key=True, index=True)

    user_email = Column(String(255))

    job_role = Column(Text)

    similarity_score = Column(Float)

    missing_skills = Column(JSON)

    recommendations = Column(JSON)

    created_at = Column(
        TIMESTAMP,
        server_default=func.now()
    )