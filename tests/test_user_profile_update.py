from tests.helpers import client, create_authenticated_user_for_tests, authenticate_user_for_tests, submit_user_for_tests, verify_user_for_tests, get_user_verification_status_for_tests, get_verification_token_for_tests, get_user_email_for_tests
from app.database.connection import get_connection


def test_user_profile_update_all_success(
    ) -> None:

    user_username: str = "julie"
    user_email: str = "julie@gmail.com"
    user_password: str = "8P5a7S4s+6W3o9R5d"

    new_username: str = "fabien"
    new_email: str = "fabien@gmail.com"
    new_password: str = "9p3A1s=2S0w7O3r9D"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": new_username,
            "email": new_email,
            "password": new_password
        }
    )
    body = response.json()
    assert response.status_code == 200
    assert body["username"] == new_username

    old_email_and_password_response = authenticate_user_for_tests(
        user_email,
        user_password
    )
    assert old_email_and_password_response is not None

    body = old_email_and_password_response.json()
    assert old_email_and_password_response.status_code == 401
    assert body["detail"] == "Authentication failed."

    old_email_and_new_password_response = authenticate_user_for_tests(
        user_email,
        new_password
    )
    assert old_email_and_new_password_response is not None

    body = old_email_and_new_password_response.json()
    assert old_email_and_new_password_response.status_code == 401
    assert body["detail"] == "Authentication failed."

    new_email_and_old_password_response = authenticate_user_for_tests(
        new_email,
        user_password
    )
    assert new_email_and_old_password_response is not None

    body = new_email_and_old_password_response.json()
    assert new_email_and_old_password_response.status_code == 401
    assert body["detail"] == "Authentication failed."

    new_email_and_password_response = authenticate_user_for_tests(
        new_email,
        new_password
    )
    assert new_email_and_password_response is not None

    body = new_email_and_password_response.json()
    assert new_email_and_password_response.status_code == 200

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": new_username,
            "email": None,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 200
    assert body["username"] == new_username

    user_verification_status = get_user_verification_status_for_tests(user["user_id"])
    assert user_verification_status is not None
    assert user_verification_status is True

def test_user_profile_update_email_success(
    ) -> None:

    user_username: str = "leo"
    user_email: str = "leo@gmail.com"
    user_password: str = "*&-21LdcinT"

    new_email: str = "leo@hotmail.com"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    first_verification_token = get_verification_token_for_tests(user["user_id"])
    assert first_verification_token is not None

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": new_email,
            "password": None
        }
    )
    assert response.status_code == 200

    user_verification_status = get_user_verification_status_for_tests(user["user_id"])
    assert user_verification_status is not None
    assert user_verification_status is False

    updated_email = get_user_email_for_tests(user["user_id"])
    assert updated_email == new_email

    with get_connection() as connection:

        with connection.cursor() as cursor_token:
            cursor_token.execute("""
                SELECT token
                FROM verification_tokens
                WHERE user_id = %s
            ;""",
            (
                user["user_id"],
            ))
            second_verification_token: tuple[str] | None = cursor_token.fetchall()

    assert len(second_verification_token) == 1
    assert second_verification_token[0][0] != first_verification_token

    old_email_response = authenticate_user_for_tests(
        user_email,
        user_password
    )
    assert old_email_response is not None

    body = old_email_response.json()
    assert old_email_response.status_code == 401
    assert body["detail"] == "Authentication failed."

    new_email_response = authenticate_user_for_tests(
        new_email,
        user_password
    )
    assert new_email_response is not None

    assert new_email_response.status_code == 200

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": None,
            "password": new_password
        }
    )
    assert response.status_code == 200

    old_password_response = authenticate_user_for_tests(
        user_email,
        user_password
    )
    assert old_password_response is not None

    body = old_password_response.json()
    assert old_password_response.status_code == 401
    assert body["detail"] == "Authentication failed."

    new_password_response = authenticate_user_for_tests(
        user_email,
        new_password
    )
    assert new_password_response is not None

    assert response.status_code == 200

def test_user_profile_update_nothing_to_change(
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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": None,
            "password": None
        }
    )
    body = response.json()

    assert response.status_code == 409
    assert body["detail"] == "Nothing to change."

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": user2_username,
            "email": None,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == "Username already exists."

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": user2_email,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == "User already exists."

def test_user_profile_update_same_username(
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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": user_username,
            "email": None,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == "Same username."

def test_user_profile_update_same_email(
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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": user_email,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 409
    assert body["detail"] == "Same email."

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": new_username,
            "email": None,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 422
    assert "Username must be between 2 and 50 characters long" in body["detail"][0]["msg"]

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": new_email,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 422
    assert "Bad email format." in body["detail"][0]["msg"]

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "username": None,
            "email": None,
            "password": new_password
        }
    )
    body = response.json()
    assert response.status_code == 422
    assert "Password must be between 8 and 255 characters long." in body["detail"][0]["msg"]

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

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer 369.258.147"
        },
        json={
            "username": new_username,
            "email": None,
            "password": None
        }
    )
    body = response.json()
    assert response.status_code == 401
    assert body["detail"] == "Could not validate credentials."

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
    assert body["detail"] == "Not authenticated"
