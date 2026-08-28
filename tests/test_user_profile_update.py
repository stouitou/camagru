from tests.helpers import \
    client, \
    create_authenticated_user_for_tests, \
    authenticate_user_for_tests, \
    submit_user_for_tests, \
    verify_user_for_tests, \
    get_user_verification_status_for_tests, \
    get_verification_token_for_tests, \
    get_user_email_for_tests, \
    update_user_profile_for_tests, \
    get_user_id_for_tests, \
    get_user_verification_tokens_for_tests
from app.errors import \
    USER_ALREADY_EXISTS, \
    USERNAME_ALREADY_EXISTS, \
    AUTHENTICATION_FAILED, \
    NOTHING_TO_UPDATE, \
    USERNAME_UNCHANGED, \
    EMAIL_UNCHANGED, \
    CREDENTIALS_INVALID, \
    AUTHENTICATION_REQUIRED, \
    USERNAME_WRONG_LENGTH, \
    EMAIL_BAD_FORMAT, \
    PASSWORD_BAD_LENGTH


def test_user_profile_update_all_success(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    new_username = "chloe"
    new_email = "chloe@gmail.com"
    new_password = "mY_secreT_passw0rD"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    token = str(user["user_authentication_token"])
    user_id = int(user["user_id"])

    response = update_user_profile_for_tests(
        token,
        new_username,
        new_email,
        new_password
    )
    assert response.status_code == 200

    body = response.json()
    assert body["username"] == new_username
    assert get_user_email_for_tests(user_id) == new_email
    assert get_user_verification_status_for_tests(user_id) is False

    response = authenticate_user_for_tests(
        new_username,
        new_password
    )
    assert response.status_code == 401
    assert response.json()["detail"] == AUTHENTICATION_FAILED

def test_user_profile_update_username_success(
    ) -> None:

    user_username: str = "marie"
    user_email: str = "marie@gmail.com"
    user_password: str = "&(Grpass53)"

    new_username: str = "remy"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    verify_user_for_tests(user["user_id"])

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        new_username,
        None,
        None
    )
    body = response.json()
    assert response.status_code == 200
    assert body["username"] == new_username

    user_verification_status = get_user_verification_status_for_tests(user["user_id"])
    assert user_verification_status is not None
    assert user_verification_status is True

def test_user_profile_update_email_success(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"
    new_email = "leo@hotmail.com"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    token = str(user["user_authentication_token"])
    user_id = int(user["user_id"])
    response = authenticate_user_for_tests(
        user_username,
        user_password
    )
    assert response.status_code == 200

    response = update_user_profile_for_tests(
        token,
        None,
        new_email,
        None
    )
    assert response.status_code == 200
    assert get_user_email_for_tests(user_id) == new_email
    assert get_user_verification_status_for_tests(user_id) is False

    response = authenticate_user_for_tests(
        user_username,
        user_password
    )
    assert response.status_code == 401
    assert response.json()["detail"] == AUTHENTICATION_FAILED

def test_user_profile_update_password_success(
    ) -> None:

    user_username: str = "nina"
    user_email: str = "nina@gmail.com"
    user_password: str = "Old_password-1"

    new_password: str = "New_password-2"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        None,
        None,
        new_password
    )
    assert response.status_code == 200

    old_password_response = authenticate_user_for_tests(
        user_username,
        user_password
    )
    assert old_password_response is not None

    body = old_password_response.json()
    assert old_password_response.status_code == 401
    assert body["detail"] == AUTHENTICATION_FAILED

    new_password_response = authenticate_user_for_tests(
        user_username,
        new_password
    )
    assert new_password_response is not None
    assert new_password_response.status_code == 200

def test_user_profile_update_NOTHING_TO_UPDATE(
    ) -> None:

    user_username: str = "romain"
    user_email: str = "romain@gmail.com"
    user_password: str = "98reva-FLow75"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        None,
        None,
        None
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == NOTHING_TO_UPDATE

def test_user_profile_update_username_already_exists(
    ) -> None:

    user1_username: str = "bob"
    user1_email: str = "bob@gmail.com"
    user1_password: str = "retg/hb5SA$Lper"

    user2_username: str = "rob"
    user2_email: str = "rob@gmail.com"
    user2_password: str = "Pvhi8/gSlE$Mnio"

    submit_user_for_tests(
        user2_username,
        user2_email,
        user2_password
    )

    user = create_authenticated_user_for_tests(
        user1_username,
        user1_email,
        user1_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        user2_username,
        None,
        None
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == USERNAME_ALREADY_EXISTS

def test_user_profile_update_email_already_exists(
    ) -> None:

    user1_username: str = "nick"
    user1_email: str = "nick@gmail.com"
    user1_password: str = "retg#hb5SA@Lper"

    user2_username: str = "dick"
    user2_email: str = "dick@gmail.com"
    user2_password: str = "TreY#plOu@2re"

    submit_user_for_tests(
        user2_username,
        user2_email,
        user2_password
    )

    user = create_authenticated_user_for_tests(
        user1_username,
        user1_email,
        user1_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        None,
        user2_email,
        None
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == USER_ALREADY_EXISTS

def test_user_profile_update_username_unchanged(
    ) -> None:

    user_username: str = "vincent"
    user_email: str = "vincent@gmail.com"
    user_password: str = "rew=Poi95"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        user_username,
        None,
        None
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == USERNAME_UNCHANGED

def test_user_profile_update_email_unchanged(
    ) -> None:

    user_username: str = "freddy"
    user_email: str = "freddy@gmail.com"
    user_password: str = "J5g3FprE!@#"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        None,
        user_email,
        None
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == EMAIL_UNCHANGED

def test_user_profile_update_bad_username(
    ) -> None:

    user_username: str = "mireille"
    user_email: str = "mireille@gmail.com"
    user_password: str = "**GhopEs123"
    new_username: str = "M"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        new_username,
        None,
        None
    )
    body = response.json()
    assert response.status_code == 422
    assert USERNAME_WRONG_LENGTH in body["detail"][0]["msg"]

def test_user_profile_update_bad_email(
    ) -> None:

    user_username: str = "lola"
    user_email: str = "lola@gmail.com"
    user_password: str = "*54GhopEs123"
    new_email: str = "lola@gmail."

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        None,
        new_email,
        None
    )
    body = response.json()
    assert response.status_code == 422
    assert EMAIL_BAD_FORMAT in body["detail"][0]["msg"]

def test_user_profile_update_bad_password(
    ) -> None:

    user_username: str = "lola"
    user_email: str = "lola@gmail.com"
    user_password: str = "*54GhopEs123"
    new_password: str = "simple"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        user["user_authentication_token"],
        None,
        None,
        new_password
    )
    body = response.json()
    assert response.status_code == 422
    assert PASSWORD_BAD_LENGTH in body["detail"][0]["msg"]

def test_user_profile_update_invalid_token(
    ) -> None:

    user_username: str = "jean"
    user_email: str = "jean@gmail.com"
    user_password: str = "(pFk19T&2hjt"
    new_username: str = "adrian"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = update_user_profile_for_tests(
        "invalid_token",
        new_username,
        None,
        None
    )
    body = response.json()
    assert response.status_code == 401
    assert body["detail"] == CREDENTIALS_INVALID

def test_user_profile_update_missing_header(
    ) -> None:

    user_username: str = "maeva"
    user_email: str = "maeva@gmail.com"
    user_password: str = "(pRefk19T&"
    new_username: str = "sandie"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.patch(
        url="/users/me",
        json={
            "username": new_username,
            "email": None,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 401
    assert body["detail"] == AUTHENTICATION_REQUIRED
