from fastapi import HTTPException
from datetime import datetime
from app.errors import PASSWORD_RESET_TOKEN_INVALID, PASSWORD_RESET_TOKEN_EXPIRED
from app.database.connection import get_connection
from app.schemas.password_reset import PasswordReset
from app.repositories.password_reset import update_user_password, insert_password_reset_token, get_password_reset_token, delete_password_reset_token_by_token_value
from app.utils.security import hash_password
from app.utils.token import generate_password_reset_token
from app.utils.email import send_password_reset_notification
from app.repositories.users import get_user_by_email


def request_password_reset(
        user_email: str
    ) -> None:

    with get_connection() as connection:
        user = get_user_by_email(connection, user_email)
        if user is not None:
            token = generate_password_reset_token()
            insert_password_reset_token(
                connection,
                user["id"],
                token
            )
            send_password_reset_notification(user_email, token)

def confirm_password_reset(
        received_token: str,
        new_password: str
    ) -> None:

    with get_connection() as connection:
        token = get_password_reset_token(connection, received_token)

    if token is None:
        raise HTTPException(
            status_code=404,
            detail=PASSWORD_RESET_TOKEN_INVALID
        )
    if token["expires_at"] < datetime.now():
        with get_connection() as connection:
            delete_password_reset_token_by_token_value(connection, received_token)
        raise HTTPException(
            status_code=404,
            detail=PASSWORD_RESET_TOKEN_EXPIRED
        )
    password_hash = hash_password(new_password)
    with get_connection() as connection:
        update_user_password(
            connection,
            token["user_id"],
            password_hash
        )
        delete_password_reset_token_by_token_value(connection, received_token)
