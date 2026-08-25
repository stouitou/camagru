import psycopg
from datetime import datetime


def update_user_password(
        connection: psycopg.Connection,
        user_id: int,
        new_password: str
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE users
            SET password_hash = %s
            WHERE id = %s
        ;""",
        (
            new_password,
            user_id
        ))

def insert_password_reset_token(
        connection: psycopg.Connection,
        user_id: int,
        token: str,
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO password_reset_tokens (
                user_id,
                token,
                expires_at
            )
            VALUES (
                %s,
                %s,
                CURRENT_TIMESTAMP + INTERVAL '3 days'
            )
        ;""",
        (
            user_id,
            token,
        ))

def get_password_reset_token(
        connection: psycopg.Connection,
        token: str,
    ) -> dict[str, int | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                user_id,
                expires_at
            FROM password_reset_tokens
            WHERE token = %s
        ;""",
        (
            token,
        ))
        answer: tuple[int, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "user_id": answer[0],
        "expires_at": answer[1]
    }

def email_exists(
        connection: psycopg.Connection,
        user_email: str,
    ) -> bool:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 1
            FROM users
            WHERE LOWER(email) = LOWER(%s)
        ;""",
        (
            user_email,
        ))
        answer: tuple[int] | None = cursor.fetchone()
    
    return answer is not None

def delete_password_reset_token_by_token_value(
        connection: psycopg.Connection,
        token: str,
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM password_reset_tokens
            WHERE token = %s
        ;""",
        (
            token,
        ))
