from fastapi import APIRouter
from app.schemas.authentication import UserAuthentication, UserLogin
from app.services.authentication import log_user
from app.services.verification import verify_user_with_token


router = APIRouter(prefix="/auth")

@router.post("/login")
def authenticate_user(
        user: UserLogin
    ) -> UserAuthentication | None:

    authenticated_user = log_user(user)

    return authenticated_user

@router.get("/verify")
def verify_user_account(
        token: str
    ) -> dict[str, str]:

    verify_user_with_token(token)

    return {
        "message": "User verified"
    }
