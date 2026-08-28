from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photos_for_gallery_visualisation_for_tests
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_comment_creation_with_email_notification_success(
        # monkeypatch,
    ) -> None:

    user_username: str = "chloe"
    user_email: str = "chloe@gmail.com"
    user_password: str = "mY_secreT_passw0rD"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content: str = "Beautiful picture!"

    # monkeypatch.undo()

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
    photo_id = photo["id"]

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    photo_in_gallery = next(
        photo for photo in body
        if photo["filename"] == photo_filename
    )
    assert photo_in_gallery["comments"] == []

    response = client.post(
        url=f"/photos/{photo["id"]}/comments",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    commented_photo = next(
        photo
        for photo in body
        if photo["filename"] == photo_filename
    )
    assert len(commented_photo["comments"]) == 1
    assert commented_photo["comments"][0]["username"] == user_username
    assert commented_photo["comments"][0]["photo_id"] == photo_id
    assert commented_photo["comments"][0]["content"] == comment_content

def test_comment_creation_without_notification_by_email_success(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content: str = "Beautiful picture!"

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

    response = client.post(
        url=f"/photos/{photo["id"]}/comments",
        headers={
            "Authorization": f"Bearer {user["user_authentication_token"]}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    commented_photo = next(
        photo
        for photo in body
        if photo["filename"] == photo_filename
    )
    assert len(commented_photo["comments"]) == 1

def test_comment_creation_non_existing_photo(
    ) -> None:

    user_username: str = "michel"
    user_email: str = "michel@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    comment_content: str = "This photo does not exist."

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.post(
        url="/photos/999999/comments",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 404

def test_comment_creation_invalid_token(
    ) -> None:

    user_username: str = "muriel"
    user_email: str = "muriel@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content: str = "This should not work."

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
        url=f"/photos/{photo['id']}/comments",
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 401

def test_comment_creation_empty_content(
    ) -> None:

    user_username: str = "lucas"
    user_email: str = "lucas@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content: str = ""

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
        url=f"/photos/{photo['id']}/comments",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 422

def test_comment_creation_two_comments(
    ) -> None:

    user_username: str = "sophie"
    user_email: str = "sophie@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content: list[str] = [
        "First comment!",
        "Second comment!"
    ]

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
    photo_id = photo["id"]
    for content in comment_content:
        response = client.post(
            url=f"/photos/{photo['id']}/comments",
            headers={
                "Authorization": f"Bearer {user['user_authentication_token']}"
            },
            json={
                "content": content
            }
        )
        assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    commented_photo = next(
        photo
        for photo in body
        if photo_id == photo["id"]
    )
    assert len(commented_photo["comments"]) == 2
    assert commented_photo["comments"][0]["content"] == comment_content[1]
    assert commented_photo["comments"][1]["content"] == comment_content[0]

def test_comments_are_separated_between_photos(
    ) -> None:

    user_username: str = "antoine"
    user_email: str = "antoine@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content: list[str] = [
        "Comment on photo 1.",
        "Comment on photo 2."
    ]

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

    photo_1 = response.json()
    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        response = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user["user_authentication_token"])
        )
    assert response.status_code == 200

    photo_2 = response.json()
    response = client.post(
        url=f"/photos/{photo_1['id']}/comments",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "content": comment_content[0]
        }
    )
    assert response.status_code == 200

    response = client.post(
        url=f"/photos/{photo_2['id']}/comments",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "content": comment_content[1]
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    photo_1_in_gallery = next(
        photo
        for photo in body
        if photo["id"] == photo_1["id"]
    )
    photo_2_in_gallery = next(
        photo
        for photo in body
        if photo["id"] == photo_2["id"]
    )
    assert len(photo_1_in_gallery["comments"]) == 1
    assert photo_1_in_gallery["comments"][0]["content"] == comment_content[0]
    assert len(photo_2_in_gallery["comments"]) == 1
    assert photo_2_in_gallery["comments"][0]["content"] == comment_content[1]
