from datetime import date, time

from sqlalchemy import Boolean, Date, ForeignKey, String, Time
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base import TimestampMixin


class Plan(Base, TimestampMixin):
    __tablename__ = "plans"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    problem_id: Mapped[int] = mapped_column(
        ForeignKey("problems.id"),
        nullable=False
    )

    task_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    start_time: Mapped[time] = mapped_column(
        Time,
        nullable=False
    )

    end_time: Mapped[time] = mapped_column(
        Time,
        nullable=False
    )

    priority: Mapped[str] = mapped_column(
        String(20),
        default="Medium"
    )

    status: Mapped[str] = mapped_column(
        String(20),
        default="Pending"
    )

    completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    rescheduled_start_time: Mapped[time | None] = mapped_column(
        Time,
        nullable=True
    )

    rescheduled_end_time: Mapped[time | None] = mapped_column(
        Time,
        nullable=True
    )

    user = relationship("User")

    problem = relationship("Problem")