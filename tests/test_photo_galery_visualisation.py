from tests.helpers import \
    clear_photos_for_tests, \
    get_photos_for_gallery_visualisation_for_tests, \
    post_photo_for_tests, \
    create_authenticated_user_for_tests
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_photo_gallery_visualisation_empty(
    ) -> None:

    clear_photos_for_tests()

    gallery = get_photos_for_gallery_visualisation_for_tests()

    assert gallery.status_code == 200
    assert gallery.json() == []

def test_photo_gallery_visualisation_one_photo(
    ) -> None:

    clear_photos_for_tests()

    user_username = "pablo"
    user_email = "pablo@gmail.com"
    user_password = "My-Secret-P4ssword"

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

    published_photo = publication.json()

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    assert len(body) == 1
    assert body[0]["username"] == user_username
    assert body[0]["filename"] == published_photo["filename"]
    assert "created_at" in body[0]

def test_photo_gallery_visualisation_order(
    ) -> None:

    clear_photos_for_tests()

    user_username = "chase"
    user_email = "chase@gmail.com"
    user_password = "My-Secret-P4ssword"

    file_name_first: str = "test_png_success.png"
    file_name_second: str = "test_jpg_success.jpg"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    with open(f"{IMAGE_DIR}{file_name_first}", "rb") as file:
        first = post_photo_for_tests(
            file,
            file_name_first,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert first.status_code == 200

    with open(f"{IMAGE_DIR}{file_name_second}", "rb") as file:
        second = post_photo_for_tests(
            file,
            file_name_second,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert second.status_code == 200

    first_filename = first.json()["filename"]
    second_filename = second.json()["filename"]
    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    assert len(body) == 2
    assert body[0]["filename"] == second_filename
    assert body[1]["filename"] == first_filename

def test_photo_gallery_visualisation_multiple_users(
    ) -> None:

    clear_photos_for_tests()

    user_username_1 = "stella"
    user_email_1 = "stella@gmail.com"
    user_password_1 = "My-Secret-P4ssword"

    user_username_2 = "everest"
    user_email_2 = "everest@gmail.com"
    user_password_2 = "95Grus+1D#"

    file_name_first: str = "test_png_success.png"
    file_name_second: str = "test_jpg_success.jpg"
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

    with open(f"{IMAGE_DIR}{file_name_first}", "rb") as file:
        first = post_photo_for_tests(
            file,
            file_name_first,
            "image/png",
            stickers,
            str(user_1["user_authentication_token"])
        )
    assert first.status_code == 200

    with open(f"{IMAGE_DIR}{file_name_second}", "rb") as file:
        second = post_photo_for_tests(
            file,
            file_name_second,
            "image/png",
            stickers,
            str(user_2["user_authentication_token"])
        )
    assert second.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    assert len(body) == 2
    assert body[0]["username"] == user_username_2
    assert body[1]["username"] == user_username_1

def test_photo_gallery_visualisation_pagination_first_page(
    ) -> None:

    clear_photos_for_tests()

    user_username = "ruben"
    user_email = "ruben@gmail.com"
    user_password = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    filenames = []
    for _ in range(11):
        with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
            response = post_photo_for_tests(
                file,
                file_name,
                "image/png",
                stickers,
                str(user["user_authentication_token"])
            )
        assert response.status_code == 200

        filenames.append(response.json()["filename"])

    gallery = get_photos_for_gallery_visualisation_for_tests(1)
    assert gallery.status_code == 200

    body = gallery.json()
    assert len(body) == 10
    for photo in body:
        assert photo["filename"] in filenames

def test_photo_gallery_visualisation_pagination_second_page(
    ) -> None:

    clear_photos_for_tests()

    user_username = "pat"
    user_email = "pat@gmail.com"
    user_password = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    filenames = []
    for _ in range(11):
        with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
            response = post_photo_for_tests(
                file,
                file_name,
                "image/png",
                stickers,
                str(user["user_authentication_token"])
            )
        assert response.status_code == 200

        filenames.append(response.json()["filename"])

    gallery = get_photos_for_gallery_visualisation_for_tests(2)
    assert gallery.status_code == 200

    body = gallery.json()
    assert len(body) == 1
    assert body[0]["filename"] == filenames[0]

def test_photo_gallery_visualisation_invalid_page(
    ) -> None:

    clear_photos_for_tests()

    gallery = get_photos_for_gallery_visualisation_for_tests(0)
    assert gallery.status_code == 422
