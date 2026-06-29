from pydantic import BaseModel


class DashboardResponse(BaseModel):
    total_problems: int
    total_learning: int
    total_plans: int
    total_revisions: int
    total_flashcards: int

    today_plans: int
    today_completed: int

    pending_revisions: int

    average_confidence: float