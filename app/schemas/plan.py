from datetime import date, time

from pydantic import BaseModel


class PlanCreate(BaseModel):
    problem_id: int
    task_date: date
    start_time: time
    end_time: time
    priority: str = "Medium"


class PlanUpdate(BaseModel):
    task_date: date | None = None
    start_time: time | None = None
    end_time: time | None = None
    priority: str | None = None
    status: str | None = None
    completed: bool | None = None
    rescheduled_start_time: time | None = None
    rescheduled_end_time: time | None = None


class PlanResponse(BaseModel):
    id: int
    problem_id: int
    task_date: date
    start_time: time
    end_time: time
    priority: str
    status: str
    completed: bool
    rescheduled_start_time: time | None
    rescheduled_end_time: time | None

    class Config:
        from_attributes = True