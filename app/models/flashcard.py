from sqlalchemy import Boolean, ForeignKey, String, Text
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base import TimestampMixin


class Flashcard(Base, TimestampMixin):
    __tablename__ = "flashcards"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    problem_id: Mapped[int] = mapped_column(
        ForeignKey("problems.id"),
        nullable=False
    )

    question: Mapped[str] = mapped_column(
        String(500)
    )

    answer: Mapped[str] = mapped_column(
        Text
    )

    category: Mapped[str] = mapped_column(
        String(100),
        default="General"
    )

    mastered: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    user = relationship("User")

    problem = relationship("Problem")