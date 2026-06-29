from pydantic import BaseModel


class ProblemCreate(BaseModel):
    title: str
    url: str
    description: str
    difficulty: str
    platform: str = "LeetCode"


class ProblemResponse(BaseModel):
    id: int
    title: str
    url: str
    description: str
    difficulty: str
    platform: str

    class Config:
        from_attributes = True