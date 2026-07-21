from fastapi import Depends, HTTPException
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from app.database.connection import get_connection
from app.repositories.authentication import get_login_information
from app.services.users import find_user
from app.utils.security import verify_password, create_access_token, decode_access_token
from app.schemas.authentication import UserLogin, UserAuthentication
from app.schemas.users import UserResponse


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def log_user(
        user: UserLogin
    ) -> UserAuthentication:

    with get_connection() as connection:
        login_information = get_login_information(connection, user.email)

    if login_information is None:
        raise HTTPException(
            status_code=401,
            detail="Authentication failed."
        )

    if not verify_password(user.password, str(login_information["password_hash"])):
        raise HTTPException(
            status_code=401,
            detail="Authentication failed."
        )

    token = create_access_token({ "sub": str(login_information["id"]) })

    return UserAuthentication(
        token=token,
        user=UserResponse(
            id=login_information["id"],
            username=login_information["username"],
            created_at=login_information["created_at"]
        )
    )

def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)]
    ) -> UserResponse:

    user_id: int = decode_access_token(token)
    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail="Could not validate credentials."
        )

    return find_user(user_id)
