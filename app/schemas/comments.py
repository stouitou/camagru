from pydantic import BaseModel
from datetime import datetime


class   CommentCreate(BaseModel):
    content: str

class   CommentResponse(BaseModel):
    id: int
    username: str
    photo_id: int
    content: str
    created_at: datetime
