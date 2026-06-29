from pydantic import BaseModel


class FlashcardCreate(BaseModel):
    problem_id: int
    question: str
    answer: str
    category: str = "General"


class FlashcardUpdate(BaseModel):
    question: str | None = None
    answer: str | None = None
    category: str | None = None
    mastered: bool | None = None


class FlashcardResponse(BaseModel):
    id: int
    problem_id: int
    question: str
    answer: str
    category: str
    mastered: bool

    class Config:
        from_attributes = True