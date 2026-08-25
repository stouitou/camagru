from typing import Annotated
from fastapi import APIRouter, Depends
from app.dependencies.authentication import get_current_user
from app.schemas.authentication import UserAuthentication, UserLogin
from app.schemas.users import UserResponse
from app.schemas.password_reset import PasswordReset
from app.services.authentication import authenticate_user
from app.services.password_reset import confirm_password_reset, request_password_reset
from app.services.verification import verify_user_with_token


router = APIRouter(prefix="/auth")

@router.post("/login")
def login(
        user: UserLogin
    ) -> UserAuthentication:

    authenticated_user = authenticate_user(user)

    return authenticated_user

@router.get("/verify")
def verify_user_account(
        token: str
    ) -> dict[str, str]:

    verify_user_with_token(token)

    return {
        "message": "User verified."
    }

@router.post("/password-reset")
def reset_password(
        user_email: str
    ) -> None:

    request_password_reset(user_email)

@router.post("/password-reset/confirm")
def confirm_password(
        token: str,
        new_password: PasswordReset
    ) -> dict[str, str]:

    confirm_password_reset(token, new_password.password)

    return {
        "message": "Password successfully reset."
    }
