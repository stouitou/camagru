import psycopg


def get_gallery_stickers(
        connection: psycopg.Connection
    ) -> list[tuple[int, str]]:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT
                id,
                filename
            FROM stickers
        ;""")
        answer: list[tuple[int, str]] = cursor.fetchall()

    return answer

def get_sticker_filename(
        connection: psycopg.Connection,
        sticker_id: int
    ) -> str | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT filename
            FROM stickers
            WHERE id = %s
        ;""",
        (
            sticker_id,
        ))
        answer: tuple[str] | None = cursor.fetchone()

    if answer is None:
        return None

    return answer[0]
