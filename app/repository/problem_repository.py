from sqlalchemy.orm import Session

from app.models.problem import Problem


class ProblemRepository:

    @staticmethod
    def create_problem(
        db: Session,
        problem: Problem
    ):
        db.add(problem)
        db.commit()
        db.refresh(problem)
        return problem

    @staticmethod
    def get_problem_by_url(
        db: Session,
        url: str
    ):
        return (
            db.query(Problem)
            .filter(Problem.url == url)
            .first()
        )

    @staticmethod
    def get_all_problems(
        db: Session
    ):
        return (
            db.query(Problem)
            .all()
        )

    @staticmethod
    def get_problem_by_id(
        db: Session,
        problem_id: int
    ):
        return (
            db.query(Problem)
            .filter(Problem.id == problem_id)
            .first()
        )

    @staticmethod
    def update_problem(
        db: Session,
        problem: Problem
    ):
        db.commit()
        db.refresh(problem)
        return problem

    @staticmethod
    def delete_problem(
        db: Session,
        problem: Problem
    ):
        db.delete(problem)
        db.commit()