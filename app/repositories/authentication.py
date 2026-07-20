import psycopg
from datetime import datetime


def get_login_information(
        connection: psycopg.Connection,
        user_email: str
    ) -> dict[str, int | str | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                id,
                username,
                password_hash,
                created_at
            FROM users
            WHERE email = %s
        ;""",
        (
            user_email,
        ))
        answer: tuple[int, str, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "username": answer[1],
        "password_hash": answer[2],
        "created_at": answer[3]
    }
