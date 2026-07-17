from fastapi import APIRouter
from pydantic import BaseModel
from app.services.users import create_user


router = APIRouter(prefix="/users")

class   User(BaseModel):
    username: str = "Sarah"
    email: str = "sarah@gmail.com"
    password_hash: str = "fake_password_hash"

@router.post("/")
def submit_user(user: User) -> dict:

    user_id = create_user(user.username, user.email, user.password_hash)

    return {"message": f"User created with id {user_id}"}
