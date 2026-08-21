from pydantic import BaseModel
from datetime import datetime
from app.schemas.comments import CommentResponse


class   PhotoResponse(BaseModel):
    id: int
    user_id: int
    filename: str
    created_at: datetime

class   GalleryPhotoResponse(BaseModel):
    id: int
    username: str
    filename: str
    created_at: datetime
    likes: int
    comments: list[CommentResponse]
