from sqlalchemy.orm import Session

from app.models.learning import Learning


class LearningRepository:

    @staticmethod
    def create_learning(
        db: Session,
        learning: Learning
    ):
        db.add(learning)
        db.commit()
        db.refresh(learning)
        return learning

    @staticmethod
    def get_learning_by_user_and_problem(
        db: Session,
        user_id: int,
        problem_id: int
    ):
        return (
            db.query(Learning)
            .filter(
                Learning.user_id == user_id,
                Learning.problem_id == problem_id
            )
            .first()
        )

    @staticmethod
    def get_learning_by_id(
        db: Session,
        learning_id: int
    ):
        return (
            db.query(Learning)
            .filter(Learning.id == learning_id)
            .first()
        )

    @staticmethod
    def get_all_learning_by_user(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Learning)
            .filter(Learning.user_id == user_id)
            .all()
        )

    @staticmethod
    def update_learning(
        db: Session,
        learning: Learning
    ):
        db.commit()
        db.refresh(learning)
        return learning

    @staticmethod
    def delete_learning(
        db: Session,
        learning: Learning
    ):
        db.delete(learning)
        db.commit()