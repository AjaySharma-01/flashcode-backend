from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.flashcard import Flashcard
from app.models.user import User
from app.repository.flashcard_repository import FlashcardRepository
from app.repository.problem_repository import ProblemRepository
from app.schemas.flashcard import FlashcardCreate, FlashcardUpdate


class FlashcardService:

    @staticmethod
    def create_flashcard(
        db: Session,
        request: FlashcardCreate,
        current_user: User
    ):

        problem = ProblemRepository.get_problem_by_id(
            db,
            request.problem_id
        )

        if not problem:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Problem not found."
            )

        flashcard = Flashcard(
            user_id=current_user.id,
            problem_id=request.problem_id,
            question=request.question,
            answer=request.answer,
            category=request.category
        )

        return FlashcardRepository.create_flashcard(
            db,
            flashcard
        )

    @staticmethod
    def get_flashcard(
        db: Session,
        flashcard_id: int,
        current_user: User
    ):

        flashcard = FlashcardRepository.get_flashcard_by_id(
            db,
            flashcard_id
        )

        if not flashcard or flashcard.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Flashcard not found."
            )

        return flashcard

    @staticmethod
    def get_all_flashcards(
        db: Session,
        current_user: User
    ):

        return FlashcardRepository.get_flashcards_by_user(
            db,
            current_user.id
        )

    @staticmethod
    def update_flashcard(
        db: Session,
        flashcard_id: int,
        request: FlashcardUpdate,
        current_user: User
    ):

        flashcard = FlashcardRepository.get_flashcard_by_id(
            db,
            flashcard_id
        )

        if not flashcard or flashcard.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Flashcard not found."
            )

        update_data = request.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(flashcard, key, value)

        return FlashcardRepository.update_flashcard(
            db,
            flashcard
        )

    @staticmethod
    def delete_flashcard(
        db: Session,
        flashcard_id: int,
        current_user: User
    ):

        flashcard = FlashcardRepository.get_flashcard_by_id(
            db,
            flashcard_id
        )

        if not flashcard or flashcard.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Flashcard not found."
            )

        FlashcardRepository.delete_flashcard(
            db,
            flashcard
        )

        return {
            "message": "Flashcard deleted successfully."
        }