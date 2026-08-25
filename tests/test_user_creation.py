from tests.helpers import submit_user_for_tests
from app.errors import \
    USER_ALREADY_EXISTS, \
    USERNAME_WRONG_LENGTH, \
    USERNAME_FORBIDDEN_CHARACTER, \
    USERNAME_FORBIDDEN_CHARACTER_AT_START_OR_END, \
    EMAIL_BAD_FORMAT, \
    PASSWORD_BAD_LENGTH, \
    PASSWORD_BAD_FORMAT, \
    PASSWORD_NON_PRINTABLE_CHARACTER


def test_user_creation_success(
        # monkeypatch,
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    # monkeypatch.undo()

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 200
    assert user["username"] == user_username
    assert "id" in user
    assert "created_at" in user

def test_user_creation_duplication(
    ) -> None:

    user1_username: str = "sarah"
    user1_password: str = "My-Secret-P4ssword"
    user2_username: str = "sara"
    user2_password: str = "mY_secreT_passw0rD"
    users_email: str = "sarah@gmail.com"

    submit_user_for_tests(
        user1_username,
        users_email,
        user1_password
    )
    response = submit_user_for_tests(
        user2_username,
        users_email,
        user2_password
    )
    user2 = response.json()
    assert response.status_code == 409
    assert user2["detail"] == USER_ALREADY_EXISTS

def test_user_creation_bad_username_too_short(
    ) -> None:

    user_username: str = "s"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(user_username, user_email, user_password)
    user = response.json()
    assert response.status_code == 422
    assert USERNAME_WRONG_LENGTH in user["detail"][0]["msg"]

def test_user_creation_bad_username_too_long(
    ) -> None:

    user_username: str = "sarahsarahsarahsarahsarahsarahsarahsarahsarahsarahsarahsarahsarahsarahsarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert USERNAME_WRONG_LENGTH in user["detail"][0]["msg"]

def test_user_creation_bad_username_forbidden_character(
    ) -> None:

    user_username: str = "sarah@home"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"
    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert USERNAME_FORBIDDEN_CHARACTER in user["detail"][0]["msg"]

def test_user_creation_bad_username_starts_with_forbidden_character(
    ) -> None:

    user_username: str = "_sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert USERNAME_FORBIDDEN_CHARACTER_AT_START_OR_END in user["detail"][0]["msg"]

def test_user_creation_bad_username_ends_with_forbidden_character(
    ) -> None:

    user_username: str = "sarah-"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert USERNAME_FORBIDDEN_CHARACTER_AT_START_OR_END in user["detail"][0]["msg"]

def test_user_creation_bad_email_no_at(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarahgmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert EMAIL_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_email_too_many_at(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@g@mail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert EMAIL_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_email_consecutive_dots(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sar..ah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert EMAIL_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_email_empty(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = ""
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert EMAIL_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_password_too_short(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "Sh0rt-"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert PASSWORD_BAD_LENGTH in user["detail"][0]["msg"]

def test_user_creation_bad_password_no_uppercase_letter(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "no-upperc4se"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert PASSWORD_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_password_no_lowercase_letter(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "NO-LOWERC4ASE"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert PASSWORD_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_password_no_digit(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "No-digit"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert PASSWORD_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_password_no_special_character(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "NoSpecialCh4r4cter"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert PASSWORD_BAD_FORMAT in user["detail"][0]["msg"]

def test_user_creation_bad_password_non_printable_character(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "\nNo-Print4ble-Character"

    response = submit_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    user = response.json()
    assert response.status_code == 422
    assert PASSWORD_NON_PRINTABLE_CHARACTER in user["detail"][0]["msg"]

def test_user_creation_missing_field(
    ) -> None:

    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    response = submit_user_for_tests(
        None,
        user_email,
        user_password
    )
    assert response.status_code == 422
