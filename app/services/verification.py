import psycopg
from fastapi import HTTPException
from datetime import datetime
from app.database.connection import get_connection
from app.repositories.verification import get_verification_token, delete_verification_token, verify_user


def verify_user_with_token(
        received_token: str
    ) -> None:

    with get_connection() as connection:
        token: dict[str, int | datetime] | None = get_verification_token(connection, received_token)

        if token is None:
            raise HTTPException(
                status_code=404,
                detail="Invalid token."
            )
        if token["expires_at"] < datetime.now():
            delete_verification_token(connection, received_token)
            raise HTTPException(
                status_code=404,
                detail="Invalid token."
            )

        verify_user(connection, token["user_id"])
        delete_verification_token(connection, received_token)
