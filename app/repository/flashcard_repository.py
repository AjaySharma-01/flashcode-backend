from sqlalchemy.orm import Session

from app.models.flashcard import Flashcard


class FlashcardRepository:

    @staticmethod
    def create_flashcard(
        db: Session,
        flashcard: Flashcard
    ):
        db.add(flashcard)
        db.commit()
        db.refresh(flashcard)
        return flashcard

    @staticmethod
    def get_flashcard_by_id(
        db: Session,
        flashcard_id: int
    ):
        return (
            db.query(Flashcard)
            .filter(Flashcard.id == flashcard_id)
            .first()
        )

    @staticmethod
    def get_flashcards_by_user(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Flashcard)
            .filter(Flashcard.user_id == user_id)
            .all()
        )

    @staticmethod
    def update_flashcard(
        db: Session,
        flashcard: Flashcard
    ):
        db.commit()
        db.refresh(flashcard)
        return flashcard

    @staticmethod
    def delete_flashcard(
        db: Session,
        flashcard: Flashcard
    ):
        db.delete(flashcard)
        db.commit()