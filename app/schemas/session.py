from datetime import date

from pydantic import BaseModel


class FlashcardItem(BaseModel):
    question: str
    answer: str
    category: str = "General"


class SaveSessionRequest(BaseModel):

    title: str
    url: str
    description: str
    difficulty: str
    platform: str = "LeetCode"

    learning_points: list[str]

    time_complexity: str
    space_complexity: str

    confidence: int
    time_taken_minutes: int

    revision_date: date | None = None

    flashcards: list[FlashcardItem] = []


class SaveSessionResponse(BaseModel):
    message: str
    problem_id: int