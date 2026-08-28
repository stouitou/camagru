from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photos_for_gallery_visualisation_for_tests
from app.errors import PHOTO_NOT_FOUND, LIKE_NOT_FOUND
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_like_cancelation_success(
    ) -> None:

    user_username: str = "patricia"
    user_email: str = "patricia@gmail.com"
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

    response = client.delete(
        url="/photos/like",
        params={
            "photo_id": photo["id"]
        },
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
    assert liked_photo["likes"] == 0

def test_like_cancelation_non_existing_like(
    ) -> None:

    user_username = "jennifer"
    user_email = "jennifer@gmail.com"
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
    response = client.delete(
        url="/photos/like",
        params={
            "photo_id": photo["id"]
        },
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )

    assert response.status_code == 404

def test_like_cancelation_non_existing_photo(
    ) -> None:

    user_username = "matt"
    user_email = "matt@gmail.com"
    user_password = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.delete(
        url="/photos/like",
        params={
            "photo_id": 999999
        },
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )
    assert response.status_code == 404
    assert response.json()["detail"] == PHOTO_NOT_FOUND

def test_like_cancelation_unauthenticated(
    ) -> None:

    response = client.delete(
        url="/photos/like",
        params={
            "photo_id": 1
        }
    )
    assert response.status_code == 401

def test_like_cancelation_other_user(
    ) -> None:

    user_username_1 = "rachel"
    user_email_1 = "rachel@gmail.com"
    user_password_1 = "My-Secret-P4ssword"

    user_username_2 = "monica"
    user_email_2 = "monica@gmail.com"
    user_password_2 = "95Grus+1D#"

    file_name = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user_1 = create_authenticated_user_for_tests(
        user_username_1,
        user_email_1,
        user_password_1
    )
    assert user_1 is not None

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
    photo_filename = photo["filename"]

    response = client.post(
        url=f"/photos/{photo['id']}/like",
        headers={
            "Authorization": f"Bearer {user_1['user_authentication_token']}"
        }
    )
    assert response.status_code == 200

    user_2 = create_authenticated_user_for_tests(
        user_username_2,
        user_email_2,
        user_password_2
    )
    assert user_2 is not None

    response = client.delete(
        url="/photos/like",
        params={
            "photo_id": photo["id"]
        },
        headers={
            "Authorization": f"Bearer {user_2['user_authentication_token']}"
        }
    )

    assert response.status_code == 404

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    liked_photo = next(
        photo
        for photo in body
        if photo["filename"] == photo_filename
    )
    assert liked_photo["likes"] == 1
