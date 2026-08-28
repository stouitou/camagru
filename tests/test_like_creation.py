from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photos_for_gallery_visualisation_for_tests
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_like_creation_success(
    ) -> None:

    user_username: str = "saskia"
    user_email: str = "saskia@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        response = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert response.status_code == 200

    photo = response.json()
    photo_filename = photo["filename"]

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()

    photo_in_gallery = next(
        photo for photo in body
        if photo["filename"] == photo_filename
    )

    assert photo_in_gallery["likes"] == 0

    response = client.post(
        url=f"/photos/{photo["id"]}/like",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()

    liked_photo = next(
        photo
        for photo in body
        if photo["filename"] == photo_filename
    )

    assert liked_photo["likes"] == 1

def test_like_creation_twice_same_user(
    ) -> None:

    user_username = "patrick"
    user_email = "patrick@gmail.com"
    user_password = "My-Secret-P4ssword"

    file_name = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        response = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert response.status_code == 200

    photo = response.json()

    response = client.post(
        url=f"/photos/{photo['id']}/like",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )
    assert response.status_code == 200

    response = client.post(
        url=f"/photos/{photo['id']}/like",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )

    assert response.status_code == 409

def test_like_creation_two_users(
    ) -> None:

    user_username_1 = "blake"
    user_email_1 = "blake@gmail.com"
    user_password_1 = "My-Secret-P4ssword"

    user_username_2 = "guilhem"
    user_email_2 = "guilhem@gmail.com"
    user_password_2 = "95Grus+1D#"

    file_name = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user_1 = create_authenticated_user_for_tests(
        user_username_1,
        user_email_1,
        user_password_1
    )
    assert user_1 is not None

    user_2 = create_authenticated_user_for_tests(
        user_username_2,
        user_email_2,
        user_password_2
    )
    assert user_2 is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        response = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user_1["user_authentication_token"])
        )
    assert response.status_code == 200

    photo = response.json()

    response = client.post(
        url=f"/photos/{photo['id']}/like",
        headers={
            "Authorization": f"Bearer {user_1['user_authentication_token']}"
        }
    )
    assert response.status_code == 200

    response = client.post(
        url=f"/photos/{photo['id']}/like",
        headers={
            "Authorization": f"Bearer {user_2['user_authentication_token']}"
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    assert body[0]["likes"] == 2

def test_like_creation_non_existing_photo(
    ) -> None:

    user_username = "morgan"
    user_email = "morgan@gmail.com"
    user_password = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.post(
        url="/photos/999999/like",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )

    assert response.status_code == 404

def test_like_creation_invalid_token(
    ) -> None:

    user_username: str = "claire"
    user_email: str = "claire@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        response = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert response.status_code == 200

    photo = response.json()
    response = client.post(
        url=f"/photos/{photo["id"]}/like"
    )
    assert response.status_code == 401
