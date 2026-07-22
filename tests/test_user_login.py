from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_user_login_success(
    ) -> None:

    client.post(url="/users", json={
        "username": "nola",
        "email": "nola@gmail.com",
        "password": "my1Secret-Password"
    })
    response = client.post(url="/auth/login", json={
        "email": "nola@gmail.com",
        "password": "my1Secret-Password"
    })
    body = response.json()

    assert response.status_code == 200
    assert "token" in body
    assert body["user"]["username"] == "nola"
    
def test_user_login_password_failure(
    ) -> None:

    client.post(url="/users", json={
        "username": "david",
        "email": "david@gmail.com",
        "password": "azertyuiop654~"
    })
    response = client.post(url="/auth/login", json={
        "email": "david@gmail.com",
        "password": "qwertyuiop456-"
    })
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == "Authentication failed."

def test_user_login_unknown_email(
    ) -> None:

    response = client.post(url="/auth/login", json={
        "email": "lisa@gmail.com",
        "password": "lisa741*"
    })
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == "Authentication failed."

def test_user_login_missing_field(
    ) -> None:

    response = client.post(url="/auth/login", json={
        "email": "lisa@gmail.com",
    })

    assert response.status_code == 422
