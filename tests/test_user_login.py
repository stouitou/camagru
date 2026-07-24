from app.errors import AUTHENTICATION_FAILED
from tests.helpers import client, submit_user_for_tests


def test_user_login_success(
    ) -> None:

    user_username: str = "nola"
    user_email: str = "nola@gmail.com"
    user_password: str = "my1Secret-Password"

    submit_user_for_tests(user_username, user_email, user_password)
    response = client.post(url="/auth/login", json={
        "email": user_email,
        "password": user_password
    })
    body = response.json()

    assert response.status_code == 200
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
        "email": user_email,
        "password": wrong_password
    })
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_FAILED

def test_user_login_unknown_email(
    ) -> None:

    response = client.post(url="/auth/login", json={
        "email": "lisa@gmail.com",
        "password": "lisa741*"
    })
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_FAILED

def test_user_login_missing_field(
    ) -> None:

    response = client.post(url="/auth/login", json={
        "email": "lisa@gmail.com",
    })

    assert response.status_code == 422
