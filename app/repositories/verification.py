import psycopg
from datetime import datetime


def insert_verification_token(
        connection: psycopg.Connection,
        user_id: int,
        token: str,
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO verification_tokens (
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

def get_verification_token(
        connection: psycopg.Connection,
        token: str,
    ) -> dict[str, int | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                user_id,
                expires_at
            FROM verification_tokens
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

def delete_verification_token_by_token_value(
        connection: psycopg.Connection,
        token: str,
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM verification_tokens
            WHERE token = %s
        ;""",
        (
            token,
        ))

def delete_verification_token_by_user_id(
        connection: psycopg.Connection,
        user_id: int,
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM verification_tokens
            WHERE user_id = %s
        ;""",
        (
            user_id,
        ))
