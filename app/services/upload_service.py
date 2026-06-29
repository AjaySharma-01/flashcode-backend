import pandas as pd

from sqlalchemy.orm import Session

from app.models.plan import Plan
from app.models.problem import Problem
from app.models.user import User
from app.repository.plan_repository import PlanRepository
from app.repository.problem_repository import ProblemRepository


class UploadService:

    @staticmethod
    def upload_monthly_plan(
        db: Session,
        current_user: User,
        file_path: str
    ):

        df = pd.read_csv(file_path)

        created = 0

        for _, row in df.iterrows():

            problem = ProblemRepository.get_problem_by_url(
                db,
                row["url"]
            )

            if not problem:

                problem = Problem(
                    title=row["title"],
                    url=row["url"],
                    description=row["description"],
                    difficulty=row["difficulty"],
                    platform=row["platform"]
                )

                problem = ProblemRepository.create_problem(
                    db,
                    problem
                )

            plan = Plan(
                user_id=current_user.id,
                problem_id=problem.id,
                task_date=row["task_date"],
                start_time=row["start_time"],
                end_time=row["end_time"],
                priority=row["priority"]
            )

            PlanRepository.create_plan(
                db,
                plan
            )

            created += 1

        return {
            "message": "Upload successful",
            "total_rows": len(df),
            "plans_created": created
        }