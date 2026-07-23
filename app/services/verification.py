from fastapi import HTTPException
from datetime import datetime
from app.database.connection import get_connection
from app.repositories.verification import get_verification_token, delete_verification_token_by_token_value
from app.repositories.users import update_user_verification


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
            delete_verification_token_by_token_value(connection, received_token)
            raise HTTPException(
                status_code=404,
                detail="Invalid token."
            )

        update_user_verification(connection, token["user_id"], True)
        delete_verification_token_by_token_value(connection, received_token)
