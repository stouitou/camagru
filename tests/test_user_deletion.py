from app.errors import CREDENTIALS_INVALID, AUTHENTICATION_REQUIRED
from tests.helpers import client, submit_user_for_tests
from app.database.connection import get_connection

def test_user_deletion_success(
    ) -> None:

    user_username: str = "esther"
    user_email: str = "esther@gmail.com"
    user_password: str = "PaSsWoRd-4-FUN"

    submit_user_for_tests(user_username, user_email, user_password)

    with get_connection() as connection:
        with connection.cursor() as cursor_user:
            cursor_user.execute("""
                SELECT id
                FROM users
                WHERE username = %s
            ;""",
            (
                user_username,
            ))
            user_id: tuple[int] | None = cursor_user.fetchone()

    assert user_id is not None

    response_login = client.post(
        url="/auth/login",
        json={
            "email": user_email,
            "password": user_password
        }
    )
    token = response_login.json()["token"]

    response = client.delete(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )
    body = response.json()

    assert response.status_code == 200
    assert body == {
        "message": "Account deleted."
    }

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT 1
                FROM users
                WHERE username = %s
            ;""",
            (
                user_username,
            ))
            answer: tuple[bool] | None = cursor.fetchone()

    assert answer is None

    with get_connection() as connection:
        with connection.cursor() as cursor_token_deletion:
            cursor_token_deletion.execute("""
                SELECT 1
                FROM verification_tokens
                WHERE user_id = %s
            ;""",
            (
                user_id[0],
            ))
            token: tuple[str] | None = cursor_token_deletion.fetchone()

    assert token is None

def test_user_deletion_invalid_token(
    ) -> None:

    user_username: str = "xavier"
    user_email: str = "xavier@gmail.com"
    user_password: str = "-4-FUNPaSsWoRd"

    submit_user_for_tests(user_username, user_email, user_password)

    response = client.delete(
        url="/users/me",
        headers={
            "Authorization": f"Bearer 9876543210"
        }
    )
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == CREDENTIALS_INVALID

def test_user_deletion_missing_header(
    ) -> None:

    response = client.delete(
        url="/users/me"
    )
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_REQUIRED
