from pydantic import BaseModel
from datetime import datetime


class   PhotoResponse(BaseModel):
    id: int
    user_id: int
    filename: str
    created_at: datetime
