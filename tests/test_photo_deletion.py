from pathlib import Path
from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photo_by_id_for_tests, clear_photos_for_tests
from app.config import UPLOADED_PHOTO_DIR
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_photo_deletion_success(
    ) -> None:

    user_username: str = "felix"
    user_email: str = "felix@gmail.com"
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
        publication = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert publication.status_code == 200

    photo = publication.json()
    file_path = Path(UPLOADED_PHOTO_DIR) / photo["filename"]
    assert file_path.exists()

    response = client.delete(
        url=f"/photos/{photo["id"]}",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
    )
    assert response.status_code == 200
    assert not file_path.exists()
    assert get_photo_by_id_for_tests(photo["id"]) is None

def test_photo_deletion_non_existing(
    ) -> None:

    clear_photos_for_tests()

    user_username: str = "elio"
    user_email: str = "elio@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.delete(
        url=f"/photos/1",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
    )
    assert response.status_code == 404

def test_photo_deletion_other_user(
    ) -> None:

    user_username_1: str = "eliott"
    user_email_1: str = "eliott@gmail.com"
    user_password_1: str = "My-Secret-P4ssword"

    user_username_2: str = "mohammed"
    user_email_2: str = "mohammed@gmail.com"
    user_password_2: str = "95Grus+1D#"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user_1 = create_authenticated_user_for_tests(
        user_username_1,
        user_email_1,
        user_password_1
    )
    assert user_1 is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        publication = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user_1["user_authentication_token"])
        )
    assert publication.status_code == 200

    photo = publication.json()

    user_2 = create_authenticated_user_for_tests(
        user_username_2,
        user_email_2,
        user_password_2
    )
    assert user_2 is not None

    response = client.delete(
        url=f"/photos/{photo["id"]}",
        headers={
            "Authorization": f"Bearer {user_2["user_authentication_token"]}"
        },
    )
    assert response.status_code == 403

    file_path = Path(UPLOADED_PHOTO_DIR) / photo["filename"]
    assert file_path.exists()
    assert get_photo_by_id_for_tests(photo["id"]) is not None

def test_photo_deletion_no_header(
    ) -> None:

    user_username: str = "eliakim"
    user_email: str = "eliakim@gmail.com"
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
        publication = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert publication.status_code == 200

    photo = publication.json()
    file_path = Path(UPLOADED_PHOTO_DIR) / photo["filename"]
    assert file_path.exists()

    response = client.delete(
        url=f"/photos/{photo["id"]}",
    )
    assert response.status_code == 401
