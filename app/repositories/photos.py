import psycopg
from datetime import datetime
from app.config import PHOTOS_PER_PAGE


def insert_photo(
        connection: psycopg.Connection,
        user_id: int,
        filename: str
    ) -> dict[str, int | str | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO photos (
                user_id,
                filename
            )
            VALUES (
                %s,
                %s
            )
            RETURNING
                id,
                user_id,
                filename,
                created_at
        ;""",
        (
            user_id,
            filename,
        ))
        answer: tuple[int, int, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "user_id": answer[1],
        "filename": answer[2],
        "created_at": answer[3]
    }

def get_photo(
        connection: psycopg.Connection,
        photo_id: int
    ) -> dict[str, int | str | datetime] | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                id,
                user_id,
                filename,
                created_at
            FROM photos
            WHERE id = %s
        ;""",
        (
            photo_id,
        ))
        answer: tuple[int, int, str, datetime] | None = cursor.fetchone()

    if answer is None:
        return None

    return {
        "id": answer[0],
        "user_id": answer[1],
        "filename": answer[2],
        "created_at": answer[3]
    }

def get_gallery_photos(
        connection: psycopg.Connection,
        page: int
    ) -> list[tuple[int, str, str, datetime, int]]:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                photos.id,
                users.username,
                photos.filename,
                photos.created_at,
                COUNT(likes.id) AS likes
            FROM photos
            JOIN users
                ON photos.user_id = users.id
            LEFT JOIN likes
                ON photos.id = likes.photo_id
            GROUP BY
                photos.id,
                users.username,
                photos.filename,
                photos.created_at
            ORDER BY
                photos.created_at DESC,
                photos.id DESC
            LIMIT %s
            OFFSET %s
        ;""",
        (
            PHOTOS_PER_PAGE,
            (page - 1) * PHOTOS_PER_PAGE
        ))
        answer: list[tuple[int, str, str, datetime, int]] = cursor.fetchall()

    return answer

def delete_photo_from_database(
        connection: psycopg.Connection,
        photo_id: int
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM photos
            WHERE id = %s
        ;""",
        (
            photo_id,
        ))
