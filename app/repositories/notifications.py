import psycopg


def get_notifications_preference_status(
        connection: psycopg.Connection,
        user_id: int,
    ) -> bool | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT notifications_enabled
            FROM users
            WHERE id = %s
        ;""",
        (
            user_id,
        ))
        answer: tuple[bool] = cursor.fetchone()

    if answer is None:
        return None

    return answer[0] 

def update_notifications_preference_status(
        connection: psycopg.Connection,
        user_id: int,
        enabled: bool
    ) -> None:

    with connection.cursor() as cursor:
        cursor.execute("""
            UPDATE users
            SET notifications_enabled = %s
            WHERE id = %s
        ;""",
        (
            enabled,
            user_id
        ))
