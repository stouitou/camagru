from app.errors import USER_ALREADY_EXISTS
from tests.helpers import submit_user_for_tests


def test_user_creation_success(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "String123#"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 200
    assert body["username"] == user_username
    assert "id" in body
    assert "created_at" in body

def test_user_creation_duplication(
    ) -> None:

    user_username1: str = "chloe"
    user_password1: str = "secreT456!"
    user_username2: str = "kloe"
    user_password2: str = "secreT456789!"
    user_email: str = "chloe@gmail.com"

    submit_user_for_tests(user_username1, user_email, user_password1)
    response = submit_user_for_tests(user_username2, user_email, user_password2)
    body = response.json()

    assert response.status_code == 409
    assert body["detail"] == USER_ALREADY_EXISTS

def test_user_creation_bad_username_too_short(
    ) -> None:

    user_username: str = "f"
    user_email: str = "fanny@gmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Username must be between 2 and 50 characters long" in body["detail"][0]["msg"]

def test_user_creation_bad_username_too_long(
    ) -> None:

    user_username: str = "fannyfannyfannyfannyfannyfannyfannyfannyfannyfannyfannyfanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Username must be between 2 and 50 characters long" in body["detail"][0]["msg"]

def test_user_creation_bad_username_forbidden_character(
    ) -> None:

    user_username: str = "fanny@home"
    user_email: str = "fanny@gmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Username may only contain letters, digits, \"-\" and \"_\"." in body["detail"][0]["msg"]

def test_user_creation_bad_username_starts_with_forbidden_character(
    ) -> None:

    user_username: str = "_fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Username cannot start or end with \"-\" or \"_\"." in body["detail"][0]["msg"]

def test_user_creation_bad_username_ends_with_forbidden_character(
    ) -> None:

    user_username: str = "fanny-"
    user_email: str = "fanny@gmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Username cannot start or end with \"-\" or \"_\"." in body["detail"][0]["msg"]

def test_user_creation_bad_email_no_at(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fannyhotmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_email_too_many_at(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@hot@mail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_email_consecutive_dots(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fan..ny@hotmail.com"
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_email_empty(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = ""
    user_password: str = "secRet789+"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

def test_user_creation_bad_password_too_short(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "eIght-1"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Password must be between 8 and 255 characters long." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_uppercase_letter(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "eight-1a"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_lowercase_letter(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "EIGHT-1A"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_digit(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "EIGHT-aA"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_no_special_character(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "EIGHT8aA"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character." in body["detail"][0]["msg"]

def test_user_creation_bad_password_non_printable_character(
    ) -> None:

    user_username: str = "fanny"
    user_email: str = "fanny@gmail.com"
    user_password: str = "\nEIGHT8*aA"

    response = submit_user_for_tests(user_username, user_email, user_password)
    body = response.json()

    assert response.status_code == 422
    assert "Password can only contain printable characters." in body["detail"][0]["msg"]

def test_user_creation_missing_field(
    ) -> None:

    user_email: str = "fanny@gmail.com"
    user_password: str = "\nEIGHT8*aA"

    response = submit_user_for_tests(None, user_email, user_password)

    assert response.status_code == 422
