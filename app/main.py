from fastapi import FastAPI

from app.database.database import Base, engine

# Models
from app.models.user import User
from app.models.problem import Problem
from app.models.plan import Plan
from app.models.learning import Learning
from app.models.revision import Revision
from app.models.flashcard import Flashcard


# API Routers
from app.api.v1.auth import router as auth_router
from app.api.v1.problems import router as problem_router
from app.api.v1.learning import router as learning_router
from app.api.v1.plans import router as plan_router
from app.api.v1.revisions import router as revision_router
from app.api.v1.flashcards import router as flashcard_router
from app.api.v1.dashboard import router as dashboard_router
from app.api.v1.search import router as search_router
from app.api.v1.upload import router as upload_router
from app.api.v1.session import router as session_router


Base.metadata.create_all(bind=engine)

app = FastAPI(
    title="FlashCode Backend",
    version="1.0.0"
)

# Register API Routes
app.include_router(auth_router)
app.include_router(problem_router)
app.include_router(learning_router)
app.include_router(plan_router)
app.include_router(revision_router)
app.include_router(flashcard_router)
app.include_router(dashboard_router)
app.include_router(search_router)
app.include_router(upload_router)
app.include_router(session_router)


@app.get("/")
def home():
    return {
        "message": "FlashCode Backend Running 🚀"
    }