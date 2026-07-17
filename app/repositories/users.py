import psycopg


def insert_user(
        connection: psycopg.Connection,
        user_username: str,
        user_email: str,
        user_password_hash: str
    ) -> int | None:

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
            RETURNING id
        ;""",
        (
            user_username,
            user_email,
            user_password_hash
        ))
        answer: tuple[int] | None = cursor.fetchone()

    if answer is None:
        return None

    return answer[0]
