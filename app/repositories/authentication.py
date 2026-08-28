import psycopg
from datetime import datetime


def get_login_information(
        connection: psycopg.Connection,
        user_username: str
    ) -> dict[str, int | str | bool | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                id,
                username,
                password_hash,
                is_verified,
                created_at
            FROM users
            WHERE username = %s
        ;""",
        (
            user_username,
        ))
        answer: tuple[int, str, str, bool, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "username": answer[1],
        "password_hash": answer[2],
        "is_verified": answer[3],
        "created_at": answer[4]
    }
