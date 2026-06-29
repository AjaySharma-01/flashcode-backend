from datetime import date

from sqlalchemy.orm import Session

from app.models.plan import Plan


class PlanRepository:

    @staticmethod
    def create_plan(
        db: Session,
        plan: Plan
    ):
        db.add(plan)
        db.commit()
        db.refresh(plan)
        return plan

    @staticmethod
    def get_plan_by_user_and_problem(
        db: Session,
        user_id: int,
        problem_id: int
    ):
        return (
            db.query(Plan)
            .filter(
                Plan.user_id == user_id,
                Plan.problem_id == problem_id
            )
            .first()
        )

    @staticmethod
    def get_plan_by_id(
        db: Session,
        plan_id: int
    ):
        return (
            db.query(Plan)
            .filter(Plan.id == plan_id)
            .first()
        )

    @staticmethod
    def get_all_plans_by_user(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Plan)
            .filter(Plan.user_id == user_id)
            .all()
        )

    @staticmethod
    def get_today_plans(
        db: Session,
        user_id: int,
        today: date
    ):
        return (
            db.query(Plan)
            .filter(
                Plan.user_id == user_id,
                Plan.task_date == today
            )
            .all()
        )

    @staticmethod
    def update_plan(
        db: Session,
        plan: Plan
    ):
        db.commit()
        db.refresh(plan)
        return plan

    @staticmethod
    def delete_plan(
        db: Session,
        plan: Plan
    ):
        db.delete(plan)
        db.commit()