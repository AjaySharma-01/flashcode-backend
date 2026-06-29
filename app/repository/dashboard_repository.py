from datetime import date

from sqlalchemy import func
from sqlalchemy.orm import Session

from app.models.flashcard import Flashcard
from app.models.learning import Learning
from app.models.plan import Plan
from app.models.problem import Problem
from app.models.revision import Revision


class DashboardRepository:

    @staticmethod
    def get_dashboard(
        db: Session,
        user_id: int
    ):

        return {
            "total_problems":
                db.query(Problem).count(),

            "total_learning":
                db.query(Learning)
                .filter(Learning.user_id == user_id)
                .count(),

            "total_plans":
                db.query(Plan)
                .filter(Plan.user_id == user_id)
                .count(),

            "total_revisions":
                db.query(Revision)
                .filter(Revision.user_id == user_id)
                .count(),

            "total_flashcards":
                db.query(Flashcard)
                .filter(Flashcard.user_id == user_id)
                .count(),

            "today_plans":
                db.query(Plan)
                .filter(
                    Plan.user_id == user_id,
                    Plan.task_date == date.today()
                )
                .count(),

            "today_completed":
                db.query(Plan)
                .filter(
                    Plan.user_id == user_id,
                    Plan.task_date == date.today(),
                    Plan.completed == True
                )
                .count(),

            "pending_revisions":
                db.query(Revision)
                .filter(
                    Revision.user_id == user_id,
                    Revision.completed == False
                )
                .count(),

            "average_confidence":
                db.query(
                    func.avg(Learning.confidence)
                )
                .filter(
                    Learning.user_id == user_id
                )
                .scalar() or 0
        }