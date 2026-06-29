from sqlalchemy import String
from sqlalchemy.orm import Mapped, mapped_column

from app.database.database import Base

class Problem(Base):
    __tablename__ = "problems"

    id: Mapped[int] = mapped_column(
        primary_key=True,
        index=True
    )

    title: Mapped[str] = mapped_column(
        String(255)
    )

    url: Mapped[str] = mapped_column(
        String(500),
        unique=True
    )

    description: Mapped[str] = mapped_column(
        String
    )

    difficulty: Mapped[str] = mapped_column(
        String(20)
    )

    platform: Mapped[str] = mapped_column(
        String(50),
        default="LeetCode"
    )