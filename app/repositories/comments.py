import psycopg
from datetime import datetime

def insert_comment(
        connection: psycopg.Connection,
        user_id: int,
        photo_id: int,
        content: str
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO comments (
                user_id,
                photo_id,
                content
            )
            VALUES (
                %s,
                %s,
                %s
            )
        ;""",
        (
            user_id,
            photo_id,
            content
        ))

def get_comments_by_photo_id(
        connection: psycopg.Connection,
        photo_id: int
    ) -> list[tuple[int, int, str | None, str, datetime]]:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                comments.id,
                comments.photo_id,
                users.username,
                comments.content,
                comments.created_at
            FROM comments
            LEFT JOIN users
                ON comments.user_id = users.id
            WHERE comments.photo_id = %s
            ORDER BY
                comments.created_at DESC,
                comments.id DESC
        ;""",
        (
            photo_id,
        ))
        answer: list[tuple[int, int, str | None, str, datetime]] = cursor.fetchall()

    return answer

def get_comment(
        connection: psycopg.Connection,
        comment_id: int
    ) -> tuple[int, int | None] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                comments.id,
                comments.user_id
            FROM comments
            WHERE comments.id = %s
        ;""",
        (
            comment_id,
        ))
        answer: tuple[int, int | None] | None = cursor.fetchone()

    return answer

def delete_comment(
        connection: psycopg.Connection,
        comment_id: int
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM comments
            WHERE id = %s
        ;""",
        (
            comment_id,
        ))
