from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base
from app.models.base import TimestampMixin

class User(Base, TimestampMixin):
    __tablename__ = "users"

    name: Mapped[str] = mapped_column(String(100))

    email: Mapped[str] = mapped_column(
        String(255),
        unique=True,
        index=True
    )

    password_hash: Mapped[str] = mapped_column(String(255))

    avatar_url: Mapped[str | None] = mapped_column(
        String(500),
        nullable=True
    )
    role: Mapped[str] = mapped_column(
        String(20),
        default="user"
    )

