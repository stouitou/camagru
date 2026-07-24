from app.errors import CREDENTIALS_INVALID, AUTHENTICATION_REQUIRED
from tests.helpers import client, submit_user_for_tests


def test_jwt_validation_success(
    ) -> None:

    user_username: str = "alice"
    user_email: str = "alice@gmail.com"
    user_password: str = "aLice321="

    submit_user_for_tests(user_username, user_email, user_password)

    response_login = client.post(
        url="/auth/login",
        json={
            "email": user_email,
            "password": user_password
        }
    )
    token = response_login.json()["token"]

    response = client.get(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {token}"
        }
    )
    body = response.json()

    assert response.status_code == 200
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
