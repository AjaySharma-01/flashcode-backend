from sqlalchemy.orm import Session

from app.models.user import User
from app.repository.search_repository import SearchRepository


class SearchService:

    @staticmethod
    def search(
        db: Session,
        current_user: User,
        query: str
    ):

        return SearchRepository.search(
            db=db,
            user_id=current_user.id,
            query=query
        )