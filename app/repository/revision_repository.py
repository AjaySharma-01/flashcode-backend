from datetime import date

from sqlalchemy.orm import Session

from app.models.revision import Revision


class RevisionRepository:

    @staticmethod
    def create_revision(
        db: Session,
        revision: Revision
    ):
        db.add(revision)
        db.commit()
        db.refresh(revision)
        return revision

    @staticmethod
    def get_revision_by_id(
        db: Session,
        revision_id: int
    ):
        return (
            db.query(Revision)
            .filter(Revision.id == revision_id)
            .first()
        )

    @staticmethod
    def get_user_revisions(
        db: Session,
        user_id: int
    ):
        return (
            db.query(Revision)
            .filter(Revision.user_id == user_id)
            .all()
        )

    @staticmethod
    def get_today_revisions(
        db: Session,
        user_id: int,
        today: date
    ):
        return (
            db.query(Revision)
            .filter(
                Revision.user_id == user_id,
                Revision.scheduled_date == today
            )
            .all()
        )

    @staticmethod
    def update_revision(
        db: Session,
        revision: Revision
    ):
        db.commit()
        db.refresh(revision)
        return revision

    @staticmethod
    def delete_revision(
        db: Session,
        revision: Revision
    ):
        db.delete(revision)
        db.commit()