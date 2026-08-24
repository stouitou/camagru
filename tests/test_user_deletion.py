from tests.helpers import \
    client, \
    submit_user_for_tests, \
    create_authenticated_user_for_tests, \
    get_verification_token_for_tests
from app.errors import \
    CREDENTIALS_INVALID, \
    AUTHENTICATION_REQUIRED
from app.database.connection import get_connection


def test_user_deletion_success(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )

    response = client.delete(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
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

    token = get_verification_token_for_tests(
        user["user_id"]
    )
    assert token is None

def test_user_deletion_invalid_token(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )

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
