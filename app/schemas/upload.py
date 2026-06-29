from pydantic import BaseModel


class UploadResponse(BaseModel):
    message: str
    total_rows: int
    plans_created: int