from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photos_for_gallery_visualisation_for_tests
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_comments_deletion_success(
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
    response = client.post(
        url=f"/photos/{photo['id']}/comments",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    photo_in_gallery = next(
        photo_in_gallery
        for photo_in_gallery in body
        if photo_in_gallery["filename"] == photo["filename"]    )
    assert len(photo_in_gallery["comments"]) == 1

    comment_id = photo_in_gallery["comments"][0]["id"]
    response = client.delete(
        url=f"/comments/{comment_id}",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    photo_in_gallery = next(
        photo_in_gallery
        for photo_in_gallery in body
        if photo_in_gallery["filename"] == photo["filename"]
    )
    assert photo_in_gallery["comments"] == []

def test_comments_deletion_non_existing(\
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    user = create_authenticated_user_for_tests(
        user_username,
        user_email,
        user_password
    )
    assert user is not None

    response = client.delete(
        url="/comments/999999",
        headers={
            "Authorization": f"Bearer {user['user_authentication_token']}"
        }
    )
    assert response.status_code == 404

def test_comments_deletion_other_user(
    ) -> None:

    user1_username: str = "sarah"
    user1_email: str = "sarah@gmail.com"
    user1_password: str = "My-Secret-P4ssword"

    user2_username: str = "chloe"
    user2_email: str = "chloe@gmail.com"
    user2_password: str = "mY_secreT_passw0rD"

    file_name = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content = "This is my comment."

    user1 = create_authenticated_user_for_tests(
        user1_username,
        user1_email,
        user1_password
    )
    assert user1 is not None

    user2 = create_authenticated_user_for_tests(
        user2_username,
        user2_email,
        user2_password
    )
    assert user2 is not None

    with open(f"{IMAGE_DIR}{file_name}", "rb") as file:
        response = post_photo_for_tests(
            file,
            file_name,
            "image/png",
            stickers,
            str(user1["user_authentication_token"])
        )
    assert response.status_code == 200

    photo = response.json()
    response = client.post(
        url=f"/photos/{photo['id']}/comments",
        headers={
            "Authorization": f"Bearer {user1['user_authentication_token']}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 200

    gallery = get_photos_for_gallery_visualisation_for_tests()
    assert gallery.status_code == 200

    body = gallery.json()
    photo_in_gallery = next(
        photo_in_gallery
        for photo_in_gallery in body
        if photo_in_gallery["filename"] == photo["filename"]
    )
    comment_id = photo_in_gallery["comments"][0]["id"]

    response = client.delete(
        url=f"/comments/{comment_id}",
        headers={
            "Authorization": f"Bearer {user2['user_authentication_token']}"
        }
    )
    assert response.status_code == 403

def test_comments_deletion_unauthenticated(
    ) -> None:

    response = client.delete(
        url="/comments/1"
    )
    assert response.status_code == 401
