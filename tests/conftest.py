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

@pytest.fixture(autouse=True)
def no_account_verification_notifications(monkeypatch):

    monkeypatch.setattr(
        "app.services.users.send_account_verification_notification",
        lambda recipient, token: None
    )

@pytest.fixture(autouse=True)
def no_comment_notifications(monkeypatch):

    monkeypatch.setattr(
        "app.services.comments.send_comment_notification",
        lambda recipient, username: None
    )

@pytest.fixture(autouse=True)
def no_password_reset_notification(monkeypatch):

    monkeypatch.setattr(
        "app.services.password_reset.send_password_reset_notification",
        lambda recipient, token: None
    )
