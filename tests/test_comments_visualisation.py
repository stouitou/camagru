from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photos_for_gallery_visualisation_for_tests
from app.database.connection import get_connection
from app.schemas.stickers import EditedSticker


IMAGE_DIR = "tests/photo_publication_images/"

def test_comments_visualisation_success(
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

    response = client.get(
        url=f"/photos/{photo['id']}/comments"
    )
    assert response.status_code == 200

    body = response.json()
    assert len(body) == 1
    assert body[0]["photo_id"] == photo["id"]
    assert body[0]["username"] == user_username
    assert body[0]["content"] == comment_content
    assert "created_at" in body[0]

def test_comments_visualisation_empty(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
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
    response = client.get(
        url=f"/photos/{photo['id']}/comments"
    )
    assert response.status_code == 200
    assert response.json() == []

def test_comments_visualisation_multiple(
    ) -> None:

    user_username: str = "sarah"
    user_email: str = "sarah@gmail.com"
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

    response = client.get(
        url=f"/photos/{photo['id']}/comments"
    )
    assert response.status_code == 200

    body = response.json()
    assert len(body) == 2
    assert body[0]["content"] == comment_content[1]
    assert body[1]["content"] == comment_content[0]

def test_comments_visualisation_non_existing_photo(
    ) -> None:

    response = client.get(
        url="/photos/999999/comments"
    )
    assert response.status_code == 404

def test_comments_visualisation_deleted_user(
    ) -> None:

    user1_username: str = "sarah"
    user1_email: str = "sarah@gmail.com"
    user1_password: str = "My-Secret-P4ssword"

    user2_username: str = "chloe"
    user2_email: str = "chloe@gmail.com"
    user2_password: str = "mY_secreT_passw0rD"

    file_name = "test_png_success.png"
    stickers: list[EditedSticker] = []
    comment_content = "Comment from a deleted user."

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
            "Authorization": f"Bearer {user2['user_authentication_token']}"
        },
        json={
            "content": comment_content
        }
    )
    assert response.status_code == 200

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute(
                """
                DELETE FROM users
                WHERE id = %s
                """,
            (
                user2["user_id"],
            ))
    response = client.get(
        url=f"/photos/{photo['id']}/comments"
    )
    assert response.status_code == 200

    body = response.json()
    assert len(body) == 1
    assert body[0]["photo_id"] == photo["id"]
    assert body[0]["username"] is None
    assert body[0]["content"] == comment_content
