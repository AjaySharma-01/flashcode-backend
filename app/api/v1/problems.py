from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db
from app.core.auth import get_current_user
from app.models.user import User

from app.schemas.problem import (
    ProblemCreate,
    ProblemResponse
)
from app.services.problem_service import ProblemService

router = APIRouter(
    prefix="/problems",
    tags=["Problems"]
)


@router.post(
    "",
    response_model=ProblemResponse
)
def create_problem(
    request: ProblemCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)

):

    return ProblemService.create_problem(
        db=db,
        request=request
    )


@router.get(
    "",
    response_model=list[ProblemResponse]
)
def get_all_problems(
    db: Session = Depends(get_db)
):
    return ProblemService.get_all_problems(db)


@router.get(
    "/{problem_id}",
    response_model=ProblemResponse
)
def get_problem(
    problem_id: int,
    db: Session = Depends(get_db)
):
    return ProblemService.get_problem_by_id(
        db=db,
        problem_id=problem_id
    )


@router.delete(
    "/{problem_id}"
)
def delete_problem(
    problem_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)

):
    return ProblemService.delete_problem(
        db=db,
        problem_id=problem_id
    )