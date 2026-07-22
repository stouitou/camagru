import psycopg
from fastapi import HTTPException
from app.database.connection import get_connection
from app.repositories.users import get_user, insert_user, username_already_exists
from app.repositories.verification import insert_verification_token
from app.utils.security import hash_password
from app.utils.token import generate_verification_token
from app.schemas.users import UserCreate, UserResponse


def find_user(
        user_id: int
    ) -> UserResponse:

    with get_connection() as connection:
        user = get_user(connection, user_id)

    if user is None:
        raise HTTPException(
            status_code=404,
            detail="User does not exist."
        )

    return UserResponse(
        id=user["id"],
        username=user["username"],
        created_at=user["created_at"]
    )

def create_user(
        user: UserCreate
    ) -> UserResponse | None:

    try:
        with get_connection() as connection:
            if username_already_exists(connection, user.username):
                raise HTTPException(
                    status_code=409,
                    detail="Username already exists."
                )

            password_hash = hash_password(user.password)
            user_created = insert_user(connection, user.username, user.email, password_hash)
            if user_created is None:
                return None

            token = generate_verification_token()
            insert_verification_token(connection, user_created["id"], token)

        return UserResponse(
            id=user_created["id"],
            username=user_created["username"],
            created_at=user_created["created_at"]
        )
    
    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail="User already exists."
        )
