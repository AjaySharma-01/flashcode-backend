from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.learning import (
    LearningCreate,
    LearningResponse
)
from app.services.learning_service import LearningService

router = APIRouter(
    prefix="/learning",
    tags=["Learning"]
)


@router.post(
    "",
    response_model=LearningResponse
)
def save_learning(
    request: LearningCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return LearningService.save_learning(
        db=db,
        request=request,
        current_user=current_user
    )


@router.get("")
def get_all_learning(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return LearningService.get_all_learning(
        db=db,
        current_user=current_user
    )


@router.get(
    "/{problem_id}",
    response_model=LearningResponse
)
def get_learning(
    problem_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return LearningService.get_learning(
        db=db,
        current_user=current_user,
        problem_id=problem_id
    )