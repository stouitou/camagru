from fastapi import HTTPException
from app.database.connection import get_connection
from app.repositories.authentication import get_login_information
from app.utils.security import verify_password
from app.schemas.users import UserLogin, UserResponse


def log_user(
        user: UserLogin
    ) -> UserResponse | None:

    with get_connection() as connection:
        login_information = get_login_information(connection, user.email)

    if login_information is None:
        raise HTTPException(status_code=401, detail="Authentication failed")

    if not verify_password(user.password, str(login_information["password_hash"])):
        raise HTTPException(status_code=401, detail="Authentication failed")

    return UserResponse(
        id=login_information["id"],
        username=login_information["username"],
        created_at=login_information["created_at"]
    )
