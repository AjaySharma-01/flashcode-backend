from datetime import date

from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.models.learning import Learning
from app.models.revision import Revision
from app.models.user import User
from app.repository.learning_repository import LearningRepository
from app.repository.revision_repository import RevisionRepository
from app.schemas.revision import RevisionCreate, RevisionUpdate


class RevisionService:

    @staticmethod
    def create_revision(
        db: Session,
        request: RevisionCreate,
        current_user: User
    ):

        learning = LearningRepository.get_learning_by_id(
            db,
            request.learning_id
        )

        if not learning:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Learning not found."
            )

        revision = Revision(
            user_id=current_user.id,
            learning_id=request.learning_id,
            scheduled_date=request.scheduled_date
        )

        return RevisionRepository.create_revision(
            db,
            revision
        )

    @staticmethod
    def get_revision(
        db: Session,
        revision_id: int,
        current_user: User
    ):

        revision = RevisionRepository.get_revision_by_id(
            db,
            revision_id
        )

        if not revision or revision.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Revision not found."
            )

        return revision

    @staticmethod
    def get_all_revisions(
        db: Session,
        current_user: User
    ):

        return RevisionRepository.get_user_revisions(
            db,
            current_user.id
        )

    @staticmethod
    def get_today_revisions(
        db: Session,
        current_user: User
    ):

        return RevisionRepository.get_today_revisions(
            db,
            current_user.id,
            date.today()
        )

    @staticmethod
    def update_revision(
        db: Session,
        revision_id: int,
        request: RevisionUpdate,
        current_user: User
    ):

        revision = RevisionRepository.get_revision_by_id(
            db,
            revision_id
        )

        if not revision or revision.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Revision not found."
            )

        update_data = request.model_dump(exclude_unset=True)

        for key, value in update_data.items():
            setattr(revision, key, value)

        return RevisionRepository.update_revision(
            db,
            revision
        )

    @staticmethod
    def delete_revision(
        db: Session,
        revision_id: int,
        current_user: User
    ):

        revision = RevisionRepository.get_revision_by_id(
            db,
            revision_id
        )

        if not revision or revision.user_id != current_user.id:
            raise HTTPException(
                status_code=status.HTTP_404_NOT_FOUND,
                detail="Revision not found."
            )

        RevisionRepository.delete_revision(
            db,
            revision
        )

        return {
            "message": "Revision deleted successfully."
        }