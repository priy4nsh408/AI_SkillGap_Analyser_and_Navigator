from fastapi import APIRouter
from fastapi import Depends

from sqlalchemy.orm import Session

from backend.app.database import get_db
from backend.app.models import AnalysisHistory


router = APIRouter()


@router.get("/history/{email}")
def get_history(email: str, db: Session = Depends(get_db)):

    history = db.query(AnalysisHistory).filter(
        AnalysisHistory.user_email == email
    ).all()

    return history