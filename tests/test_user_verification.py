from app.errors import \
    VERIFICATION_TOKEN_INVALID, \
    VERIFICATION_TOKEN_EXPIRED
from tests.helpers import client, submit_user_for_tests
from app.database.connection import get_connection


def test_user_verification_success(
    ) -> None:

    user_username: str = "melodie"
    user_email: str = "melodie@gmail.com"
    user_password: str = "StRiNg123#@!"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    with get_connection() as connection:
        with connection.cursor() as cursor_user:
            cursor_user.execute("""
                SELECT id
                FROM users
                WHERE username = %s
            ;""",
            (
                body["username"],
            ))
            user_id: tuple[int] | None = cursor_user.fetchone()

        with connection.cursor() as cursor_token:
            cursor_token.execute("""
                SELECT token
                FROM verification_tokens
                WHERE user_id = %s
            ;""",
            (
                user_id[0],
            ))
            token: tuple[str] | None = cursor_token.fetchone()

    response = client.get(
        url="/auth/verify",
        params=f"token={token[0]}"
        )
    body = response.json()

    assert response.status_code == 200
    assert body == {
        "message": "User verified."
    }

    with get_connection() as connection:
        with connection.cursor() as cursor_user:
            cursor_user.execute("""
                SELECT is_verified
                FROM users
                WHERE username = %s
            ;""",
            (
                user_username,
            ))
            answer: tuple[int] | None = cursor_user.fetchone()

    assert answer[0] == True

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

def test_user_verification_invalid_token(
    ) -> None:

    user_username: str = "cleo"
    user_email: str = "cleo@gmail.com"
    user_password: str = "#@!StRiNg123"

    submit_user_for_tests(user_username, user_email, user_password)

    response = client.get(url="/auth/verify", params=f"token=74108520963")
    body = response.json()

    assert response.status_code == 404
    assert body["detail"] == VERIFICATION_TOKEN_INVALID

def test_user_verification_expired_token(
    ) -> None:

    user_username: str = "pierre"
    user_email: str = "pierre@gmail.com"
    user_password: str = "StRiNg#@!123"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    with get_connection() as connection:
        with connection.cursor() as cursor_user:
            cursor_user.execute("""
                SELECT id
                FROM users
                WHERE username = %s
            ;""",
            (
                body["username"],
            ))
            user_id: tuple[int] | None = cursor_user.fetchone()

        with connection.cursor() as cursor_token_modification:
            cursor_token_modification.execute("""
                UPDATE verification_tokens
                SET expires_at = CURRENT_TIMESTAMP - INTERVAL '1 second'
                WHERE user_id = %s
            ;""",
            (
                user_id[0],
            ))

        with connection.cursor() as cursor_token:
            cursor_token.execute("""
                SELECT token
                FROM verification_tokens
                WHERE user_id = %s
            ;""",
            (
                user_id[0],
            ))
            token: tuple[str] | None = cursor_token.fetchone()

    response = client.get(url="/auth/verify", params=f"token={token[0]}")
    body = response.json()

    assert response.status_code == 404
    assert body["detail"] == VERIFICATION_TOKEN_EXPIRED
