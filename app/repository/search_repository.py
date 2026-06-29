from sqlalchemy.orm import Session

from app.models.flashcard import Flashcard
from app.models.learning import Learning
from app.models.problem import Problem


class SearchRepository:

    @staticmethod
    def search(
        db: Session,
        user_id: int,
        query: str
    ):

        problems = (
            db.query(Problem)
            .filter(
                Problem.title.ilike(f"%{query}%")
            )
            .all()
        )

        learning = (
            db.query(Learning)
            .filter(
                Learning.user_id == user_id,
                Learning.learning_points.contains([query])
            )
            .all()
        )

        flashcards = (
            db.query(Flashcard)
            .filter(
                Flashcard.user_id == user_id,
                Flashcard.question.ilike(f"%{query}%")
            )
            .all()
        )

        return {
            "problems": problems,
            "learning": learning,
            "flashcards": flashcards
        }