import psycopg


def get_version(connection: psycopg.Connection) -> str | None:

    with connection.cursor() as cursor:
        cursor.execute("""
            SELECT VERSION()
        """)
        answer: tuple = cursor.fetchone()

    return answer[0]
