from pathlib import Path
from PIL import Image
from tests.helpers import create_authenticated_user_for_tests, post_photo_for_tests, get_photo_by_id_for_tests, get_photo_by_user_id_for_tests
from app.config import UPLOADED_PHOTO_DIR
from app.errors import FILE_TOO_BIG, WRONG_FILE_FORMAT


def test_photo_publication_png_success(
    ) -> None:

    user_username: str = "mathilde"
    user_email: str = "mathilde@gmail.com"
    user_password: str = "95Grus+1D#"

    file_name: str = "test_png_success.png"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    new_photo = post_photo_for_tests(
        file_name,
        "image/png",
        str(user["user_authentication_token"])
    )
    body = new_photo.json()
    assert new_photo.status_code == 200
    assert "id" in body
    assert body["user_id"] == user["user_id"]
    assert body["filename"] != file_name

    file_path = Path(UPLOADED_PHOTO_DIR) / body["filename"]
    assert file_path.exists()

    with Image.open(file_path) as img:
        img.load()
        assert img.format == "PNG"

    photo = get_photo_by_id_for_tests(
        body["id"]
    )
    assert photo is not None
    assert photo[0] == user["user_id"]
    assert photo[1] == body["filename"]

def test_photo_publication_jpg_success(
    ) -> None:

    user_username: str = "mathis"
    user_email: str = "mathis@gmail.com"
    user_password: str = "F756deP-fS23#"

    file_name: str = "test_jpg_success.jpg"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    new_photo = post_photo_for_tests(
        file_name,
        "image/jpeg",
        str(user["user_authentication_token"])
    )
    body = new_photo.json()
    assert new_photo.status_code == 200
    assert "id" in body
    assert body["user_id"] == user["user_id"]
    assert body["filename"] != file_name

    file_path = Path("app/static/upload") / body["filename"]
    assert file_path.exists()

    with Image.open(file_path) as img:
        img.load()
        assert img.format == "PNG"

    photo = get_photo_by_id_for_tests(
        body["id"]
    )
    assert photo is not None
    assert photo[0] == user["user_id"]
    assert photo[1] == body["filename"]

def test_photo_publication_png_too_large(
    ) -> None:

    user_username: str = "manon"
    user_email: str = "manon@gmail.com"
    user_password: str = "%thD)0pW**"

    file_name: str = "test_too_large.png"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    new_photo = post_photo_for_tests(
        file_name,
        "image/png",
        str(user["user_authentication_token"])
    )
    body = new_photo.json()
    assert new_photo.status_code == 400
    assert body["detail"] == FILE_TOO_BIG

    photo = get_photo_by_user_id_for_tests(
        int(user["user_id"])
    )
    assert photo is None

def test_photo_publication_png_bad_format(
    ) -> None:

    user_username: str = "marion"
    user_email: str = "marion@gmail.com"
    user_password: str = "fSnjo6~qD$p_LMN"

    file_name: str = "test_bad_format.gif"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    new_photo = post_photo_for_tests(
        file_name,
        "image/gif",
        str(user["user_authentication_token"])
    )
    body = new_photo.json()
    assert new_photo.status_code == 400
    assert body["detail"] == WRONG_FILE_FORMAT

    photo = get_photo_by_user_id_for_tests(
        int(user["user_id"])
    )
    assert photo is None
