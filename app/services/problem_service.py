from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.problem import Problem
from app.repository.problem_repository import ProblemRepository
from app.schemas.problem import ProblemCreate


class ProblemService:

    @staticmethod
    def create_problem(
        db: Session,
        request: ProblemCreate
    ) -> Problem:

        existing_problem = (
            ProblemRepository.get_problem_by_url(
                db,
                request.url
            )
        )

        if existing_problem:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Problem already exists."
            )

        problem = Problem(
            title=request.title,
            url=request.url,
            description=request.description,
            difficulty=request.difficulty,
            platform=request.platform
        )

        return ProblemRepository.create_problem(
            db,
            problem
        )

    @staticmethod
    def get_all_problems(
        db: Session
    ):
        return ProblemRepository.get_all_problems(db)

    @staticmethod
    def get_problem_by_id(
        db: Session,
        problem_id: int
    ):

        problem = ProblemRepository.get_problem_by_id(
            db,
            problem_id
        )

        if not problem:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Problem not found."
            )

        return problem

    @staticmethod
    def delete_problem(
        db: Session,
        problem_id: int
    ):

        problem = ProblemRepository.get_problem_by_id(
            db,
            problem_id
        )

        if not problem:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Problem not found."
            )

        ProblemRepository.delete_problem(
            db,
            problem
        )

        return {
            "message": "Problem deleted successfully."
        }