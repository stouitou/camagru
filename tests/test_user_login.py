from app.errors import AUTHENTICATION_FAILED
from tests.helpers import (
    authenticate_user_for_tests,
    client,
    get_user_id_for_tests,
    submit_user_for_tests,
    verify_user_for_tests
)


def test_user_login_success(
) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert response.status_code == 200

    user_id = get_user_id_for_tests(user_username)
    assert user_id is not None

    verify_user_for_tests(user_id)
    response = authenticate_user_for_tests(
        user_username,
        user_password
    )
    assert response.status_code == 200

    body = response.json()
    assert "token" in body
    assert body["user"]["username"] == user_username
    
def test_user_login_password_failure(
    ) -> None:

    user_username: str = "david"
    user_email: str = "david@gmail.com"
    user_password: str = "azertyuiop654~"
    wrong_password: str = "qwertyuiop456-"

    submit_user_for_tests(user_username, user_email, user_password)
    response = client.post(url="/auth/login", json={
        "username": user_username,
        "password": wrong_password
    })
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_FAILED

def test_user_login_unknown_username(
    ) -> None:

    response = client.post(url="/auth/login", json={
        "username": "lisa@gmail.com",
        "password": "lisa741*"
    })
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_FAILED

def test_user_login_missing_field(
    ) -> None:

    response = client.post(url="/auth/login", json={
        "username": "lisa",
    })

    assert response.status_code == 422

def test_login_unverified_user(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.post(
        url="/auth/login",
        json={
            "username": user_username,
            "password": user_password
        }
    )
    assert response.status_code == 401
    assert response.json()["detail"] == AUTHENTICATION_FAILED
