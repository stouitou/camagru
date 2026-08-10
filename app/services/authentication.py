from fastapi import HTTPException
from app.errors import AUTHENTICATION_FAILED
from app.database.connection import get_connection
from app.repositories.authentication import get_login_information
from app.utils.security import verify_password, create_access_token
from app.schemas.authentication import UserLogin, UserAuthentication
from app.schemas.users import UserResponse


def authenticate_user(
        user: UserLogin
    ) -> UserAuthentication:

    with get_connection() as connection:
        login_information = get_login_information(connection, user.email)

    if login_information is None:
        raise HTTPException(
            status_code=401,
            detail=AUTHENTICATION_FAILED
        )

    if not verify_password(user.password, str(login_information["password_hash"])):
        raise HTTPException(
            status_code=401,
            detail=AUTHENTICATION_FAILED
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
