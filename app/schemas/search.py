from pydantic import BaseModel


class SearchResult(BaseModel):
    problems: list
    learning: list
    flashcards: list