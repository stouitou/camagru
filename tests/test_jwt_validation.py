from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_jwt_validation_success(
    ) -> None:

    client.post(url="/users", json={
        "username": "alice",
        "email": "alice@gmail.com",
        "password": "aLice321="
    })
    response_login = client.post(url="/auth/login", json={
        "email": "alice@gmail.com",
        "password": "aLice321="
    })
    token = response_login.json()["token"]

    response = client.get(url="/users/me", headers={"Authorization": f"Bearer {token}"})
    body = response.json()

    assert response.status_code == 200
    assert body["username"] == "alice"

def test_jwt_validation_wrong_token(
    ) -> None:

    response = client.get(url="/users/me", headers={"Authorization": f"Bearer 123456789"})
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == "Could not validate credentials."

def test_jwt_validation_missing_header(
    ) -> None:

    response = client.get(url="/users/me")
    body = response.json()

    assert response.status_code == 401
    assert body["detail"] == "Not authenticated"
