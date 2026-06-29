from datetime import date

from sqlalchemy import Boolean, Date, ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.database.database import Base
from app.models.base import TimestampMixin


class Revision(Base, TimestampMixin):
    __tablename__ = "revisions"

    user_id: Mapped[int] = mapped_column(
        ForeignKey("users.id"),
        nullable=False
    )

    learning_id: Mapped[int] = mapped_column(
        ForeignKey("learning.id"),
        nullable=False
    )

    revision_no: Mapped[int] = mapped_column(
        Integer,
        default=1
    )

    scheduled_date: Mapped[date] = mapped_column(
        Date,
        nullable=False
    )

    completed_date: Mapped[date | None] = mapped_column(
        Date,
        nullable=True
    )

    completed: Mapped[bool] = mapped_column(
        Boolean,
        default=False
    )

    user = relationship("User")

    learning = relationship("Learning")