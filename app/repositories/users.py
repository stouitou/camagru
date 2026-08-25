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

def get_user_by_email(
        connection: psycopg.Connection,
        user_email: str
    ) -> dict[str, int | str | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                id,
                username,
                created_at
            FROM users
            WHERE email = %s
        ;""",
        (
            user_email,
        ))
        answer: tuple[int, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "username": answer[1],
        "created_at": answer[2]
    }

def get_username_by_user_id(
        connection: psycopg.Connection,
        user_id: int,
    ) -> str | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT username
            FROM users
            WHERE id = %s
        ;""",
        (
            user_id,
        ))
        answer: tuple[str] | None = cursor.fetchone()

    if answer is None:
        return None

    return answer[0]

def get_email_by_user_id(
        connection: psycopg.Connection,
        user_id: int,
    ) -> str | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT email
            FROM users
            WHERE id = %s
        ;""",
        (
            user_id,
        ))
        answer: tuple[str] | None = cursor.fetchone()

    if answer is None:
        return None

    return answer[0]

def update_user_username(
        connection: psycopg.Connection,
        user_id: int,
        user_username: str
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE users
            SET username = %s
            WHERE id = %s
        ;""",
        (
            user_username,
            user_id
        ))

def update_user_email(
        connection: psycopg.Connection,
        user_id: int,
        user_email: str
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE users
            SET email = %s
            WHERE id = %s
        ;""",
        (
            user_email,
            user_id
        ))

def update_user_password_hash(
        connection: psycopg.Connection,
        user_id: int,
        user_password_hash: str
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE users
            SET password_hash = %s
            WHERE id = %s
        ;""",
        (
            user_password_hash,
            user_id
        ))

def update_user_verification_status(
        connection: psycopg.Connection,
        user_id: int,
        verification: bool
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE users
            SET is_verified = %s
            WHERE id = %s
        ;""",
        (
            verification,
            user_id,
        ))

def delete_user(
        connection: psycopg.Connection,
        user_id: int
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM users
            WHERE id = %s
        ;""",
        (
            user_id,
        ))

def username_exists(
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

def username_exists_for_other_users(
        connection: psycopg.Connection,
        user_id: int,
        username: str,
    ) -> bool:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 1
            FROM users
            WHERE
                LOWER(username) = LOWER(%s)
                AND id != %s
        ;""",
        (
            username,
            user_id,
        ))
        answer: tuple[int] | None = cursor.fetchone()
    
    return answer is not None

def email_exists_for_other_users(
        connection: psycopg.Connection,
        user_id: int,
        user_email: str,
    ) -> bool:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT 1
            FROM users
            WHERE
                email = %s
                AND id != %s
        ;""",
        (
            user_email,
            user_id,
        ))
        answer: tuple[int] | None = cursor.fetchone()
    
    return answer is not None
