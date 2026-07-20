from fastapi import APIRouter
from app.schemas.users import UserLogin, UserResponse
from app.services.authentication import log_user


router = APIRouter(prefix="/auth")

@router.post("/login")
def authenticate_user(user: UserLogin) -> UserResponse | None:

    authenticated_user = log_user(user)

    return authenticated_user
