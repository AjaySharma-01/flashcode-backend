from app.models.flashcard import Flashcard
from app.models.learning import Learning
from app.models.problem import Problem
from app.models.revision import Revision
from app.models.user import User
from app.repository.flashcard_repository import FlashcardRepository
from app.repository.learning_repository import LearningRepository
from app.repository.problem_repository import ProblemRepository
from app.repository.revision_repository import RevisionRepository
from app.schemas.session import SaveSessionRequest

from sqlalchemy.orm import Session


class SessionService:

    @staticmethod
    def save_session(
        db: Session,
        request: SaveSessionRequest,
        current_user: User
    ):

        # --------------------------------------------------
        # Create/Get Problem
        # --------------------------------------------------

        problem = ProblemRepository.get_problem_by_url(
            db,
            request.url
        )

        if not problem:

            problem = Problem(
                title=request.title,
                url=request.url,
                description=request.description,
                difficulty=request.difficulty,
                platform=request.platform
            )

            problem = ProblemRepository.create_problem(
                db,
                problem
            )

        # --------------------------------------------------
        # Save Learning
        # --------------------------------------------------

        learning = (
            LearningRepository.get_learning_by_user_and_problem(
                db=db,
                user_id=current_user.id,
                problem_id=problem.id
            )
        )

        if learning:

            learning.learning_points = request.learning_points
            learning.time_complexity = request.time_complexity
            learning.space_complexity = request.space_complexity
            learning.confidence = request.confidence
            learning.time_taken_minutes = request.time_taken_minutes
            learning.revision_date = request.revision_date

            learning = LearningRepository.update_learning(
                db,
                learning
            )

        else:

            learning = Learning(
                user_id=current_user.id,
                problem_id=problem.id,
                learning_points=request.learning_points,
                time_complexity=request.time_complexity,
                space_complexity=request.space_complexity,
                confidence=request.confidence,
                time_taken_minutes=request.time_taken_minutes,
                revision_date=request.revision_date
            )

            learning = LearningRepository.create_learning(
                db,
                learning
            )

        # --------------------------------------------------
        # Save Flashcards
        # --------------------------------------------------

        for item in request.flashcards:

            flashcard = Flashcard(
                user_id=current_user.id,
                problem_id=problem.id,
                question=item.question,
                answer=item.answer,
                category=item.category
            )

            FlashcardRepository.create_flashcard(
                db,
                flashcard
            )

        # --------------------------------------------------
        # Schedule Revision
        # --------------------------------------------------

        if request.revision_date:

            revision = Revision(
                user_id=current_user.id,
                learning_id=learning.id,
                scheduled_date=request.revision_date
            )

            RevisionRepository.create_revision(
                db,
                revision
            )

        return {
            "message": "Session saved successfully.",
            "problem_id": problem.id
        }