from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def submit_user_for_tests(
        username: str,
        email: str,
        password: str
    ):

    response = client.post(
        url="/users",
        json={
            "username": username,
            "email": email,
            "password": password
        }
    )

    return response
