from sqlalchemy import Boolean, ForeignKey, Integer, JSON, String
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base import TimestampMixin

from datetime import date
from sqlalchemy import Date


class Learning(Base, TimestampMixin):
    __tablename__ = "learning"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    problem_id: Mapped[int] = mapped_column(
        ForeignKey("problems.id"),
        nullable=False
    )

    learning_points: Mapped[list] = mapped_column(
        JSON,
        nullable=False
    )

    time_complexity: Mapped[str] = mapped_column(
        String(50)
    )

    space_complexity: Mapped[str] = mapped_column(
        String(50)
    )

    confidence: Mapped[int] = mapped_column(
        Integer
    )

    time_taken_minutes: Mapped[int] = mapped_column(
        Integer
    )

    revision_date: Mapped[date | None] = mapped_column(
    Date,
    nullable=True
    )

    revision_count: Mapped[int] = mapped_column(
        Integer,
        default=0
    )

    active: Mapped[bool] = mapped_column(
        Boolean,
        default=True
    )

    user = relationship("User")

    problem = relationship("Problem")