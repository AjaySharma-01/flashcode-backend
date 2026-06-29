from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.dependencies import get_db

from app.schemas.auth import (
    RegisterRequest,
    LoginRequest,
    AuthResponse
)

from app.services.auth_service import AuthService

router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)

from app.core.auth import get_current_user
from app.models.user import User


@router.post("/register")
def register(
    request: RegisterRequest,
    db: Session = Depends(get_db)
):
    user = AuthService.register_user(
        db=db,
        request=request
    )

    return {
        "message": "User registered successfully",
        "user_id": user.id,
        "email": user.email
    }

@router.post(
    "/login",
    response_model=AuthResponse
)
def login(
    request: LoginRequest,
    db: Session = Depends(get_db)
):

    return AuthService.login_user(
        db=db,
        request=request
    )

@router.get("/me")
def get_me(
    current_user: User = Depends(get_current_user)
):
    return {
        "id": current_user.id,
        "name": current_user.name,
        "email": current_user.email,
        "role": current_user.role
    }