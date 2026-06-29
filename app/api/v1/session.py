from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.session import (
    SaveSessionRequest,
    SaveSessionResponse
)
from app.services.session_service import SessionService

router = APIRouter(
    prefix="/session",
    tags=["Session"]
)


@router.post(
    "/save",
    response_model=SaveSessionResponse
)
def save_session(
    request: SaveSessionRequest,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return SessionService.save_session(
        db=db,
        request=request,
        current_user=current_user
    )