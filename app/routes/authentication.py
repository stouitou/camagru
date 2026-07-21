from fastapi import APIRouter
from app.schemas.authentication import UserAuthentication, UserLogin
from app.services.authentication import log_user
from app.services.authentication import get_current_user


router = APIRouter(prefix="/auth")

@router.post("/login/")
def authenticate_user(user: UserLogin) -> UserAuthentication | None:

    authenticated_user = log_user(user)

    return authenticated_user
