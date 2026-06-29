from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.flashcard import (
    FlashcardCreate,
    FlashcardUpdate,
    FlashcardResponse
)
from app.services.flashcard_service import FlashcardService

router = APIRouter(
    prefix="/flashcards",
    tags=["Flashcards"]
)


@router.post("", response_model=FlashcardResponse)
def create_flashcard(
    request: FlashcardCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return FlashcardService.create_flashcard(
        db,
        request,
        current_user
    )


@router.get("", response_model=list[FlashcardResponse])
def get_all_flashcards(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return FlashcardService.get_all_flashcards(
        db,
        current_user
    )


@router.get("/{flashcard_id}", response_model=FlashcardResponse)
def get_flashcard(
    flashcard_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return FlashcardService.get_flashcard(
        db,
        flashcard_id,
        current_user
    )


@router.put("/{flashcard_id}", response_model=FlashcardResponse)
def update_flashcard(
    flashcard_id: int,
    request: FlashcardUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return FlashcardService.update_flashcard(
        db,
        flashcard_id,
        request,
        current_user
    )


@router.delete("/{flashcard_id}")
def delete_flashcard(
    flashcard_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return FlashcardService.delete_flashcard(
        db,
        flashcard_id,
        current_user
    )