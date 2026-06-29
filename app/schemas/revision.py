from datetime import date

from pydantic import BaseModel


class RevisionCreate(BaseModel):
    learning_id: int
    scheduled_date: date


class RevisionUpdate(BaseModel):
    completed: bool | None = None
    completed_date: date | None = None


class RevisionResponse(BaseModel):
    id: int
    learning_id: int
    revision_no: int
    scheduled_date: date
    completed_date: date | None
    completed: bool

    class Config:
        from_attributes = True