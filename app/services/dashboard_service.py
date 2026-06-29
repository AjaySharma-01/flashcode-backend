from sqlalchemy.orm import Session

from app.models.user import User
from app.repository.dashboard_repository import DashboardRepository


class DashboardService:

    @staticmethod
    def get_dashboard(
        db: Session,
        current_user: User
    ):

        return DashboardRepository.get_dashboard(
            db=db,
            user_id=current_user.id
        )