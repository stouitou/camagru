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

@pytest.fixture()
def no_comment_notifications(monkeypatch):

    monkeypatch.setattr(
        "app.services.comments.send_comment_notification",
        lambda recipient, username: None
    )

@pytest.fixture()
def no_password_reset_notification(monkeypatch):

    monkeypatch.setattr(
        "app.services.password_reset.send_password_reset_notification",
        lambda recipient, token: None
    )
