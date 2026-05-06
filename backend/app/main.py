from fastapi import FastAPI

from backend.app.database import Base
from backend.app.database import engine

from backend.app.routes.auth_routes import router as auth_router
from backend.app.routes.analysis_routes import router as analysis_router
from backend.app.routes.history_routes import router as history_router


Base.metadata.create_all(bind=engine)


app = FastAPI(
    title="AI Skill Gap Analyzer"
)


@app.get("/")
def home():
    return {
        "message": "AI Skill Gap Analyzer Running"
    }


app.include_router(
    auth_router,
    prefix="/auth",
    tags=["Authentication"]
)

app.include_router(
    analysis_router,
    prefix="/analysis",
    tags=["Analysis"]
)

app.include_router(
    history_router,
    prefix="/user",
    tags=["History"]
)