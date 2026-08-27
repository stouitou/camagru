from datetime import datetime
from pydantic import \
    BaseModel, \
    Field


class   CommentCreate(BaseModel):
    content: str = Field(min_length=1)

class   CommentResponse(BaseModel):
    id: int
    username: str | None = None
    photo_id: int
    content: str
    created_at: datetime
