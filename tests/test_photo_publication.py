from pathlib import Path
from PIL import Image
import tempfile
from tests.helpers import \
    create_authenticated_user_for_tests, \
    post_photo_for_tests, \
    get_photo_by_id_for_tests, \
    get_photo_by_user_id_for_tests
from app.config import \
    PHOTO_MAX_SIZE, \
    UPLOADED_PHOTO_DIR
from app.errors import \
    FILE_TOO_BIG, CORRUPTED_FILE, \
    WRONG_FILE_FORMAT, \
    CREDENTIALS_INVALID
from app.schemas.stickers import \
    EditedSticker, \
    Position, \
    Size


IMAGE_DIR = "tests/photo_publication_images/"

def test_photo_publication_png_no_sticker_success(
    ) -> None:

    user_username: str = "mathilde"
    user_email: str = "mathilde@gmail.com"
    user_password: str = "95Grus+1D#"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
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

def test_photo_publication_jpg_no_sticker_success(
    ) -> None:

    user_username: str = "mathis"
    user_email: str = "mathis@gmail.com"
    user_password: str = "F756deP-fS23#"

    file_name: str = "test_jpg_success.jpg"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/jpeg",
            stickers,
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

def test_photo_publication_png_one_sticker_success(
    ) -> None:

    user_username: str = "mathilde"
    user_email: str = "mathilde@gmail.com"
    user_password: str = "95Grus+1D#"

    file_name: str = "human_head_photo.png"
    stickers: list[EditedSticker] = [
        EditedSticker(
            id=1,
            position=Position(
                x=220,
                y=470
            ),
            size=Size(
                width=300,
                height=100
            )
        )
    ]

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    body = new_photo.json()
    assert new_photo.status_code == 200
    assert "id" in body
    assert body["user_id"] == user["user_id"]
    assert body["filename"] != file_name

    file_path = Path(UPLOADED_PHOTO_DIR) / body["filename"]
    assert file_path.exists()

    with Image.open(file_path) as result:
        result.load()
        assert result.format == "PNG"

        with Image.open(f"{IMAGE_DIR}{file_name}") as original:
            original.load()
            assert result.size == original.size

            expected = Image.open(f"{IMAGE_DIR}{"test_create_image_one_sticker.png"}")
            assert result.tobytes() == expected.tobytes()

    photo = get_photo_by_id_for_tests(
        body["id"]
    )
    assert photo is not None
    assert photo[0] == user["user_id"]
    assert photo[1] == body["filename"]

def test_photo_publication_jpg_multiple_stickers_success(
    ) -> None:

    user_username: str = "mathis"
    user_email: str = "mathis@gmail.com"
    user_password: str = "F756deP-fS23#"

    file_name: str = "human_head_photo.jpg"
    stickers: list[EditedSticker] = [
        EditedSticker(
            id=1,
            position=Position(
                x=220,
                y=470
            ),
            size=Size(
                width=300,
                height=100
            )
        ),
        EditedSticker(
            id=3,
            position=Position(
                x=200,
                y=300
            ),
            size=Size(
                width=350,
                height=160
            )
        )
    ]

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/jpeg",
            stickers,
            str(user["user_authentication_token"])
        )
    body = new_photo.json()
    assert new_photo.status_code == 200
    assert "id" in body
    assert body["user_id"] == user["user_id"]
    assert body["filename"] != file_name

    file_path = Path(UPLOADED_PHOTO_DIR) / body["filename"]
    assert file_path.exists()

    with Image.open(file_path) as result:
        result.load()
        assert result.format == "PNG"

        with Image.open(f"{IMAGE_DIR}{file_name}") as original:
            original.load()
            assert result.size == original.size

            expected = Image.open(f"{IMAGE_DIR}{"test_create_image_multiple_stickers.png"}")
            assert result.tobytes() == expected.tobytes()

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
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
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
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/gif",
            stickers,
            str(user["user_authentication_token"])
        )
    body = new_photo.json()
    assert new_photo.status_code == 400
    assert body["detail"] == WRONG_FILE_FORMAT

    photo = get_photo_by_user_id_for_tests(
        int(user["user_id"])
    )
    assert photo is None

def test_photo_publication_false_png(
    ) -> None:

    user_username: str = "matthew"
    user_email: str = "matthew@gmail.com"
    user_password: str = "g/Frue=]gB74l"

    file_name: str = "test_false_png.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    body = new_photo.json()
    assert new_photo.status_code == 400
    assert body["detail"] == WRONG_FILE_FORMAT

    photo = get_photo_by_user_id_for_tests(
        int(user["user_id"])
    )
    assert photo is None

def test_photo_publication_false_png(
    ) -> None:

    user_username: str = "mathias"
    user_email: str = "mathias@gmail.com"
    user_password: str = "*xs6d@lMdUR0++?"

    file_name: str = "test_too_big.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with tempfile.NamedTemporaryFile(suffix=".png") as temporary_file:
        temporary_file.write(b"x" * (PHOTO_MAX_SIZE + 1))
        temporary_file.seek(0)

        new_photo = post_photo_for_tests(
            temporary_file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    body = new_photo.json()
    assert new_photo.status_code == 400
    assert body["detail"] == FILE_TOO_BIG

    photo = get_photo_by_user_id_for_tests(
        int(user["user_id"])
    )
    assert photo is None

def test_photo_publication_corrupted_png(
    ) -> None:

    user_username: str = "mary"
    user_email: str = "mary@gmail.com"
    user_password: str = "yAxOP##flUsq~428113"

    png_success_file: str = "test_png_success.png"
    file_name: str = "test_corrupted_png.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{png_success_file}", "rb") as original_file:
        original_data = original_file.read()
    corrupted_data = original_data[:len(original_data) // 2]

    with tempfile.NamedTemporaryFile(suffix=".png") as temporary_file:
        temporary_file.write(corrupted_data)
        temporary_file.seek(0)

        new_photo = post_photo_for_tests(
            temporary_file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    body = new_photo.json()
    assert new_photo.status_code == 400
    assert body["detail"] == CORRUPTED_FILE

    photo = get_photo_by_user_id_for_tests(
        int(user["user_id"])
    )
    assert photo is None

def test_photo_publication_invalid_token(
    ) -> None:

    user_username: str = "maya"
    user_email: str = "maya@gmail.com"
    user_password: str = "PregFui-&1235"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        new_photo = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            None
        )
    body = new_photo.json()
    assert new_photo.status_code == 401
    assert body["detail"] == CREDENTIALS_INVALID

    photo = get_photo_by_user_id_for_tests(
        user["user_id"]
    )
    assert photo is None
