from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_user_creation_success(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "sarah",
        "email": "sarah@gmail.com",
        "password": "string"
    })
    body = response.json()

    assert response.status_code == 200
    assert body["username"] == "sarah"
    assert "id" in body
    assert "created_at" in body
    
def test_user_creation_duplication(
    ) -> None:

    client.post(url="/users", json={
        "username": "chloe",
        "email": "chloe@hotmail.com",
        "password": "secret"
    })
    response = client.post(url="/users", json={
        "username": "chloe",
        "email": "chloe@hotmail.com",
        "password": "secret"
    })
    body = response.json()

    assert response.status_code == 409
    assert body["detail"] == "User already exists."

def test_user_creation_missing_field(
    ) -> None:

    response = client.post(url="/users", json={
        "email": "camille@hotmail.fr",
        "password": "camille1003"
    })

    assert response.status_code == 422
