from tests.helpers import client, post_photo_for_tests, create_authenticated_user_for_tests, get_photos_for_gallery_visualisation_for_tests


IMAGE_DIR = "tests/photo_publication_images/"

def test_comment_creation_success(
    ) -> None:

    user_username: str = "elisabeth"
    user_email: str = "elisabeth@gmail.com"
    user_password: str = "My-Secret-P4ssword"

    file_name: str = "test_png_success.png"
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
        url=f"/photos/{photo["id"]}/comment",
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
