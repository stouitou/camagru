from datetime import datetime, timedelta
from tests.helpers import \
    client, \
    create_authenticated_user_for_tests, \
    get_reset_token_for_tests
from app.database.connection import get_connection


def test_password_reset_request_success(
        no_password_reset_notification
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.post(
        url="/auth/password-reset",
        params={
            "user_email": "sarah@gmail.com"
        }
    )
    assert response.status_code == 200

    token = get_reset_token_for_tests(user["user_id"])
    assert token is not None


def test_password_reset_request_unknown_email(
        no_password_reset_notification
    ) -> None:

    response = client.post(
        url="/auth/password-reset",
        params={
            "user_email": "unknown@gmail.com"
        }
    )
    assert response.status_code == 200


def test_password_reset_confirmation_success(
        no_password_reset_notification
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_old_password: str = "My-Secret-P4ssword"
    user_new_password = "New-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_old_password
    )
    assert user is not None

    client.post(
        url="/auth/password-reset",
        params={
            "user_email": "sarah@gmail.com"
        }
    )
    token = get_reset_token_for_tests(user["user_id"])
    assert token is not None

    response = client.post(
        url="/auth/password-reset/confirm",
        params={
            "token": token
        },
        json={
            "password": user_new_password
        }
    )
    assert response.status_code == 200


def test_password_reset_confirmation_invalid_token(
        no_password_reset_notification
    ) -> None:

    response = client.post(
        url="/auth/password-reset/confirm",
        params={
            "token": "invalid-token"
        },
        json={
            "password": "New-Secret-P4ssword"
        }
    )
    assert response.status_code == 404


def test_password_reset_confirmation_expired_token(
        no_password_reset_notification
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    client.post(
        url="/auth/password-reset",
        params={
            "user_email": "sarah@gmail.com"
        }
    )
    token = get_reset_token_for_tests(user["user_id"])
    assert token is not None

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                UPDATE password_reset_tokens
                SET expires_at = CURRENT_TIMESTAMP - INTERVAL '1 second'
                WHERE token = %s
            ;""",
            (
                token,
            ))

    response = client.post(
        url="/auth/password-reset/confirm",
        params={
            "token": token
        },
        json={
            "password": "New-Secret-P4ssword"
        }
    )
    assert response.status_code == 404
    assert get_reset_token_for_tests(user["user_id"]) is None

def test_password_reset_token_can_only_be_used_once(
        no_password_reset_notification
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_old_password: str = "My-Secret-P4ssword"
    user_new_password = "New-Secret-P4ssword"
    user_another_password = "Another-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_old_password
    )
    assert user is not None

    client.post(
        url="/auth/password-reset",
        params={
            "user_email": "sarah@gmail.com"
        }
    )
    token = get_reset_token_for_tests(user["user_id"])
    assert token is not None

    response = client.post(
        url="/auth/password-reset/confirm",
        params={
            "token": token
        },
        json={
            "password": user_new_password
        }
    )
    assert response.status_code == 200

    response = client.post(
        url="/auth/password-reset/confirm",
        params={
            "token": token
        },
        json={
            "password": user_another_password
        }
    )
    assert response.status_code == 404


def test_password_reset_invalid_password(
        no_password_reset_notification
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    client.post(
        url="/auth/password-reset",
        params={
            "user_email": "sarah@gmail.com"
        }
    )
    token = get_reset_token_for_tests(user["user_id"])
    assert token is not None

    response = client.post(
        url="/auth/password-reset/confirm",
        params={
            "token": token
        },
        json={
            "password": "weak"
        }
    )
    assert response.status_code == 422
