import psycopg


def insert_like(
        connection: psycopg.Connection,
        user_id: int,
        photo_id: int
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            INSERT INTO likes (
                user_id,
                photo_id
            )
            VALUES (
                %s,
                %s
            )
        ;""",
        (
            user_id,
            photo_id,
        ))

def get_like(
        connection: psycopg.Connection,
        user_id: int,
        photo_id: int
    ) -> int | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT id
            FROM likes
            WHERE
                user_id = %s
                AND photo_id = %s
        ;""",
        (
            user_id,
            photo_id,
        ))
        answer: tuple[int] | None = cursor.fetchone()

    if answer is None:
        return None

    return answer[0]
     

def delete_like(
        connection: psycopg.Connection,
        like_id: int
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            DELETE FROM likes
            WHERE id = %s
        ;""",
        (
            like_id,
        ))
