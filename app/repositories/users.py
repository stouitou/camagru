import psycopg
from datetime import datetime


def get_user(
        connection: psycopg.Connection,
        user_id: int
    ) -> dict[str, int | str | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                id,
                username,
                created_at
            FROM users
            WHERE id = %s
        ;""",
        (
            user_id,
        ))
        answer: tuple[int, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "username": answer[1],
        "created_at": answer[2]
    }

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
            password_hash,
        ))
        answer: tuple[int, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "username": answer[1],
        "created_at": answer[2]
    }

def username_already_exists(
        connection: psycopg.Connection,
        username: str,
    ) -> bool:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 1
            FROM users
            WHERE LOWER(username) = LOWER(%s)
        ;""",
        (
            username,
        ))
        answer: tuple[int] | None = cursor.fetchone()
    
    return answer is not None
