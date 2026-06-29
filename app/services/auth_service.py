from fastapi import HTTPException, status
from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token
)

from app.models.user import User
from app.repository.auth_repository import AuthRepository

from app.schemas.auth import (
    RegisterRequest,
    LoginRequest
)


class AuthService:

    @staticmethod
    def register_user(
        db: Session,
        request: RegisterRequest
    ) -> User:

        existing_user = AuthRepository.get_user_by_email(
            db,
            request.email
        )

        if existing_user:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST,
                detail="Email already registered"
            )

        user = User(
            name=request.name,
            email=request.email,
            password_hash=hash_password(request.password)
        )

        return AuthRepository.create_user(
            db,
            user
        )
    
    @staticmethod
    def login_user(
        db: Session,
        request: LoginRequest
    ):

        user = AuthRepository.get_user_by_email(
            db,
            request.email
        )

        if not user:
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        if not verify_password(
            request.password,
            user.password_hash
        ):
            raise HTTPException(
                status_code=status.HTTP_401_UNAUTHORIZED,
                detail="Invalid email or password"
            )

        access_token = create_access_token(
            {
                "sub": str(user.id)
            }
        )

        return {
            "access_token": access_token,
            "token_type": "bearer",
            "user": {
                "id": user.id,
                "name": user.name,
                "email": user.email
            }
        }