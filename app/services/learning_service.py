from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.learning import Learning
from app.models.user import User
from app.repository.learning_repository import LearningRepository
from app.repository.problem_repository import ProblemRepository
from app.schemas.learning import LearningCreate


class LearningService:

    @staticmethod
    def save_learning(
        db: Session,
        request: LearningCreate,
        current_user: User
    ) -> Learning:

        problem = ProblemRepository.get_problem_by_id(
            db,
            request.problem_id
        )

        if not problem:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Problem not found."
            )

        learning = LearningRepository.get_learning_by_user_and_problem(
            db=db,
            user_id=current_user.id,
            problem_id=request.problem_id
        )

        if learning:

            learning.learning_points = request.learning_points
            learning.time_complexity = request.time_complexity
            learning.space_complexity = request.space_complexity
            learning.confidence = request.confidence
            learning.time_taken_minutes = request.time_taken_minutes
            learning.revision_date = request.revision_date

            return LearningRepository.update_learning(
                db,
                learning
            )

        learning = Learning(
            user_id=current_user.id,
            problem_id=request.problem_id,
            learning_points=request.learning_points,
            time_complexity=request.time_complexity,
            space_complexity=request.space_complexity,
            confidence=request.confidence,
            time_taken_minutes=request.time_taken_minutes,
            revision_date=request.revision_date
        )

        return LearningRepository.create_learning(
            db,
            learning
        )

    @staticmethod
    def get_learning(
        db: Session,
        current_user: User,
        problem_id: int
    ):

        learning = LearningRepository.get_learning_by_user_and_problem(
            db=db,
            user_id=current_user.id,
            problem_id=problem_id
        )

        if not learning:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Learning not found."
            )

        return learning

    @staticmethod
    def get_all_learning(
        db: Session,
        current_user: User
    ):

        return LearningRepository.get_all_learning_by_user(
            db=db,
            user_id=current_user.id
        )