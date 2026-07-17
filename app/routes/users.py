from fastapi import APIRouter
from app.schemas.users import UserCreate, UserResponse
from app.services.users import find_user, create_user


router = APIRouter(prefix="/users")

@router.get("/{user_id}")
def access_user(user_id: int) -> UserResponse:

    user = find_user(user_id)

    return user

@router.post("/")
def submit_user(user: UserCreate) -> UserResponse | None:

    new_user = create_user(user)

    return new_user
