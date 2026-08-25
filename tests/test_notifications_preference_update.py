from tests.helpers import \
    client, \
    create_authenticated_user_for_tests, \
    get_user_by_id_for_tests


def test_notifications_preference_update_disable_success(
    ) -> None:

    username = "sarah"
    email = "sarah@gmail.com"
    password = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        username,
        email,
        password
    )
    assert user is not None

    updated_user = get_user_by_id_for_tests(user["user_id"])
    assert updated_user["notifications_enabled"] is True

    response = client.patch(
        url="/users/me/notifications",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "enabled": False
        }
    )
    assert response.status_code == 200

    updated_user = get_user_by_id_for_tests(user["user_id"])
    assert updated_user["notifications_enabled"] is False

def test_notifications_preference_update_enable_success(
    ) -> None:

    username = "sarah"
    email = "sarah@gmail.com"
    password = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        username,
        email,
        password
    )
    assert user is not None

    response = client.patch(
        url="/users/me/notifications",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "enabled": False
        }
    )
    assert response.status_code == 200

    response = client.patch(
        url="/users/me/notifications",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "enabled": True
        }
    )
    assert response.status_code == 200

    updated_user = get_user_by_id_for_tests(user["user_id"])
    assert updated_user["notifications_enabled"] is True

def test_notifications_preference_update_unauthenticated() -> None:

    response = client.patch(
        url="/users/me/notifications",
        json={
            "enabled": False
        }
    )
    assert response.status_code == 401

