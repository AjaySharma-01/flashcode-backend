from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.plan import Plan
from app.models.user import User
from app.repository.plan_repository import PlanRepository
from app.repository.problem_repository import ProblemRepository
from app.schemas.plan import PlanCreate, PlanUpdate


class PlanService:

    @staticmethod
    def create_plan(
        db: Session,
        request: PlanCreate,
        current_user: User
    ) -> Plan:

        problem = ProblemRepository.get_problem_by_id(
            db,
            request.problem_id
        )

        if not problem:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Problem not found."
            )

        plan = Plan(
            user_id=current_user.id,
            problem_id=request.problem_id,
            task_date=request.task_date,
            start_time=request.start_time,
            end_time=request.end_time,
            priority=request.priority
        )

        return PlanRepository.create_plan(
            db,
            plan
        )

    @staticmethod
    def get_plan(
        db: Session,
        plan_id: int,
        current_user: User
    ):

        plan = PlanRepository.get_plan_by_id(
            db,
            plan_id
        )

        if not plan or plan.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plan not found."
            )

        return plan

    @staticmethod
    def get_all_plans(
        db: Session,
        current_user: User
    ):

        return PlanRepository.get_all_plans_by_user(
            db=db,
            user_id=current_user.id
        )

    @staticmethod
    def get_today_plans(
        db: Session,
        current_user: User
    ):

        return PlanRepository.get_today_plans(
            db=db,
            user_id=current_user.id,
            today=date.today()
        )

    @staticmethod
    def update_plan(
        db: Session,
        plan_id: int,
        request: PlanUpdate,
        current_user: User
    ):

        plan = PlanRepository.get_plan_by_id(
            db,
            plan_id
        )

        if not plan or plan.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plan not found."
            )

        update_data = request.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(plan, key, value)

        return PlanRepository.update_plan(
            db,
            plan
        )

    @staticmethod
    def delete_plan(
        db: Session,
        plan_id: int,
        current_user: User
    ):

        plan = PlanRepository.get_plan_by_id(
            db,
            plan_id
        )

        if not plan or plan.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Plan not found."
            )

        PlanRepository.delete_plan(
            db,
            plan
        )

        return {
            "message": "Plan deleted successfully."
        }