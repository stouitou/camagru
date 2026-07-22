from fastapi.testclient import TestClient
from app.main import app


client = TestClient(app)

def test_user_creation_success(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "sarah",
        "email": "sarah@gmail.com",
        "password": "String123#"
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
        "password": "secreT456!"
    })
    response = client.post(url="/users", json={
        "username": "kloe",
        "email": "chloe@hotmail.com",
        "password": "secrEt963)"
    })
    body = response.json()

    assert response.status_code == 409
    assert body["detail"] == "User already exists."

def test_user_creation_bad_username_too_short(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "f",
        "email": "fanny@hotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Username must be between 2 and 50 characters long" in body["detail"][0]["msg"]

def test_user_creation_bad_username_too_long(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fannyfannyfannyfannyfannyfannyfannyfannyfannyfannyfannyfanny",
        "email": "fanny@hotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Username must be between 2 and 50 characters long" in body["detail"][0]["msg"]

def test_user_creation_bad_username_forbidden_character(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny@home",
        "email": "fanny@hotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Username may only contain letters, digits, \"-\" and \"_\"." in body["detail"][0]["msg"]

def test_user_creation_bad_username_starts_with_forbidden_character(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "_fanny",
        "email": "fanny@hotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Username cannot start or end with \"-\" or \"_\"." in body["detail"][0]["msg"]

def test_user_creation_bad_username_ends_with_forbidden_character(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny-",
        "email": "fanny@hotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Username cannot start or end with \"-\" or \"_\"." in body["detail"][0]["msg"]

def test_user_creation_bad_email_no_at(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fannyhotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_email_too_many_at(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hot@mail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_email_consecutive_dots(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fan..ny@hotmail.com",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_email_empty(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "",
        "password": "secRet789+"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_password_too_short(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hotmail.com",
        "password": "eIght-1"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Password must be between 8 and 255 characters long." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_uppercase_letter(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hotmail.com",
        "password": "eight-1a"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_lowercase_letter(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hotmail.com",
        "password": "EIGHT-1A"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_digit(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hotmail.com",
        "password": "EIGHT-aA"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_special_character(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hotmail.com",
        "password": "EIGHT8aA"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_non_printable_character(
    ) -> None:

    response = client.post(url="/users", json={
        "username": "fanny",
        "email": "fanny@hotmail.com",
        "password": "\nEIGHT8*aA"
    })
    body = response.json()

    assert response.status_code == 422
    assert "Password can only contain printable characters." in body["detail"][0]["msg"]

def test_user_creation_missing_field(
    ) -> None:

    response = client.post(url="/users", json={
        "email": "camille@hotmail.fr",
        "password": "caMille1003_"
    })

    assert response.status_code == 422
