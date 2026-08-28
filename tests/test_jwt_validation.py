from app.errors import CREDENTIALS_INVALID, AUTHENTICATION_REQUIRED
from tests.helpers import (
    client,
    create_authenticated_user_for_tests
)


def test_jwt_validation_success(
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

    response = client.get(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )
    assert response.status_code == 200

    body = response.json()
    assert body["username"] == user_username

def test_jwt_validation_invalid_token(
    ) -> None:

    response = client.get(
        url="/users/me",
        headers={
            "Authorization": f"Bearer 123456789"
        }
    )
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == CREDENTIALS_INVALID

def test_jwt_validation_missing_header(
    ) -> None:

    response = client.get(
        url="/users/me"
    )
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_REQUIRED
