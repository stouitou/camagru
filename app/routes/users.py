from fastapi import APIRouter
from app.schemas.users import UserCreate, UserResponse
from app.services.users import create_user


router = APIRouter(prefix="/users")

@router.post("/")
def submit_user(user: UserCreate) -> UserResponse | None:

    new_user = create_user(user)

    return new_user
