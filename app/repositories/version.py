import psycopg


def get_version(
        connection: psycopg.Connection
    ) -> str:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT VERSION()
        ;""")
        answer: tuple[str] = cursor.fetchone()

    return answer[0]
