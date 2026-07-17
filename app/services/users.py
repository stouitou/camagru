import psycopg
from fastapi import HTTPException
from app.database.connection import get_connection
from app.repositories.users import insert_user
from app.utils.security import hash_password
from app.schemas.users import UserCreate, UserResponse


def create_user(
        user: UserCreate
    ) -> UserResponse | None:

    try:
        password_hash = hash_password(user.password)
        with get_connection() as connection:
            user_created = insert_user(connection, user.username, user.email, password_hash)

        if user_created is None:
            return None

        return UserResponse(
            id=user_created["id"],
            username=user_created["username"],
            created_at=user_created["created_at"]
        )
    
    except psycopg.errors.UniqueViolation:
        raise HTTPException(status_code=409, detail="User already exists.")
