from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.core.auth import get_current_user
from app.database.dependencies import get_db
from app.models.user import User
from app.schemas.revision import (
    RevisionCreate,
    RevisionUpdate,
    RevisionResponse
)
from app.services.revision_service import RevisionService

router = APIRouter(
    prefix="/revisions",
    tags=["Revisions"]
)


@router.post("", response_model=RevisionResponse)
def create_revision(
    request: RevisionCreate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return RevisionService.create_revision(
        db,
        request,
        current_user
    )


@router.get("", response_model=list[RevisionResponse])
def get_all_revisions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return RevisionService.get_all_revisions(
        db,
        current_user
    )


@router.get("/today", response_model=list[RevisionResponse])
def get_today_revisions(
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return RevisionService.get_today_revisions(
        db,
        current_user
    )


@router.get("/{revision_id}", response_model=RevisionResponse)
def get_revision(
    revision_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return RevisionService.get_revision(
        db,
        revision_id,
        current_user
    )


@router.put("/{revision_id}", response_model=RevisionResponse)
def update_revision(
    revision_id: int,
    request: RevisionUpdate,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return RevisionService.update_revision(
        db,
        revision_id,
        request,
        current_user
    )


@router.delete("/{revision_id}")
def delete_revision(
    revision_id: int,
    db: Session = Depends(get_db),
    current_user: User = Depends(get_current_user)
):
    return RevisionService.delete_revision(
        db,
        revision_id,
        current_user
    )