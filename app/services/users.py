from app.database.connection import get_connection
from app.repositories.users import insert_user


def create_user(
        username: str,
        email: str,
        password_hash: str
    ) -> int | None:

    with get_connection() as connection:
        user_id = insert_user(connection, username, email, password_hash)

    return user_id
