import psycopg
from datetime import datetime


def insert_user(
        connection: psycopg.Connection,
        username: str,
        email: str,
        password_hash: str
    ) -> dict[str, int | str | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO users (
                username,
                email,
                password_hash
            )
            VALUES (
                %s,
                %s,
                %s
            )
            RETURNING
                id,
                username,
                created_at
        ;""",
        (
            username,
            email,
            password_hash
        ))
        answer: tuple[int, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return { "id": answer[0], "username": answer[1], "created_at": answer[2] }
