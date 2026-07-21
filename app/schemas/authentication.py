from pydantic import BaseModel
from app.schemas.users import UserResponse


class   UserLogin(BaseModel):
    email: str
    password: str

class   UserAuthentication(BaseModel):
    token: str
    user: UserResponse
