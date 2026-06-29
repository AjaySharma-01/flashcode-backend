from pydantic import BaseModel
from datetime import date


class LearningCreate(BaseModel):
    problem_id: int
    learning_points: list[str]
    time_complexity: str
    space_complexity: str
    confidence: int
    time_taken_minutes: int
    revision_date: date | None = None


class LearningResponse(BaseModel):
    id: int
    problem_id: int
    learning_points: list[str]
    time_complexity: str
    space_complexity: str
    confidence: int
    time_taken_minutes: int
    revision_date: date | None
    revision_count: int
    active: bool

    class Config:
        from_attributes = True