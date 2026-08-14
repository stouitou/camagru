import psycopg
from datetime import datetime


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
