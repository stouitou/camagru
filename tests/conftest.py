import pytest
from app.database.connection import get_connection


@pytest.fixture(autouse=True)
def clear_database(
    ) -> None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                TRUNCATE TABLE
                    likes,
                    comments,
                    photos,
                    verification_tokens,
                    password_reset_tokens,
                    users
                RESTART IDENTITY CASCADE
            ;""")
