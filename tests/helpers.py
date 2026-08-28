from fastapi import Response
from fastapi.testclient import TestClient
from typing import BinaryIO
import json
from app.main import app
from app.database.connection import get_connection
from app.schemas.stickers import EditedSticker


client = TestClient(app)

def submit_user_for_tests(
        username: str,
        email: str,
        password: str,
    ) -> Response:

    response = client.post(
        url="/users",
        json={
            "username": username,
            "email": email,
            "password": password
        }
    )

    return response

def get_user_id_for_tests(
        username: str
    ) -> int | None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id
                FROM users
                WHERE username = %s
            ;""",
            (
                username,
            ))

            user_id: tuple[int] | None = cursor.fetchone()

    if user_id is None:
        return None

    return user_id[0]

def get_verification_token_for_tests(
        user_id: int
    ) -> str | None:

    with get_connection() as connection:
        with connection.cursor() as cursor_token:
            cursor_token.execute("""
                SELECT token
                FROM verification_tokens
                WHERE user_id = %s
            ;""",
            (
                user_id,
            ))
            token: tuple[str] | None = cursor_token.fetchone()

    if token is None:
        return None

    return token[0]

def verify_user_for_tests(
        user_id: int
    ) -> None:

    user_verification_token = get_verification_token_for_tests(user_id)
    if user_verification_token is None:
        return None

    client.get(
        url="/auth/verify",
        params={
            "token": user_verification_token
        }
    )

def authenticate_user_for_tests(
        username: str,
        password: str
    ) -> Response:

    response = client.post(
        url="/auth/login",
        json={
            "username": username,
            "password": password
        }
    )

    return response

def create_authenticated_user_for_tests(
        username: str,
        email: str,
        password: str
    ) -> dict[str, int | str] | None:

    submit_user_for_tests(
        username,
        email,
        password
    )

    user_id = get_user_id_for_tests(username)
    if user_id is None:
        return None

    verify_user_for_tests(user_id)

    authenticated_user = authenticate_user_for_tests(
        username,
        password
    )
    user_authentication_token = authenticated_user.json()["token"]

    return {
        "user_id": user_id,
        "user_authentication_token": user_authentication_token
    }

def get_user_verification_status_for_tests(
        user_id: int
    ) -> bool | None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT is_verified
                FROM users
                WHERE id = %s
            ;""",
            (
                user_id,
            ))
            is_verified: tuple[bool] | None = cursor.fetchone()

    if is_verified is None:
        return None

    return is_verified[0]

def get_user_verification_tokens_for_tests(
        user_id: int
    ) -> list[str] | None:

    with get_connection() as connection:
        with connection.cursor() as cursor_token:
            cursor_token.execute("""
                SELECT token
                FROM verification_tokens
                WHERE user_id = %s
            ;""",
            (
                user_id,
            ))
            verification_tokens: list[tuple[str]] | None = cursor_token.fetchall()

    if verification_tokens is None:
        return None

    all_verification_tokens = [token[0] for token in verification_tokens]

    return all_verification_tokens

def get_user_email_for_tests(
        user_id: int
    ) -> str | None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT email
                FROM users
                WHERE id = %s
            ;""",
            (
                user_id,
            ))
            email: tuple[str] | None = cursor.fetchone()

    if email is None:
        return None

    return email[0]

def update_user_profile_for_tests(
        user_authentication_token: str,
        new_username: str | None,
        new_email: str | None,
        new_password: str | None,
    ) -> Response:

    response = client.patch(
        url="/users/me",
        headers={
            "Authorization": f"Bearer {user_authentication_token}"
        },
        json={
            "username": new_username,
            "email": new_email,
            "password": new_password
        }
    )

    return response

def post_photo_for_tests(
        file: BinaryIO,
        filename: str,
        mime_type: str,
        stickers: list[EditedSticker],
        token: str
    ) -> Response:

    stickers_json = json.dumps([
        sticker.model_dump()
        for sticker in stickers
    ])
    response = client.post(
        url="/photos",
        headers={
            "Authorization": f"Bearer {token}"
        },
        files={
            "photo": (
                filename,
                file,
                mime_type
            )
        },
        data={
            "stickers": stickers_json
        }
    )

    return response

def get_photo_by_id_for_tests(
        id: int
    ) -> tuple[int, str] | None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    user_id,
                    filename
                FROM photos
                WHERE id = %s
            ;""",
            (
                id,
            ))
            response: tuple[int, str] | None = cursor.fetchone()

    return response

def get_photo_by_user_id_for_tests(
        user_id: int
    ) -> tuple[int] | None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT id
                FROM photos
                WHERE user_id = %s
            ;""",
            (
                user_id,
            ))
            response: tuple[int] | None = cursor.fetchone()

    return response

def clear_photos_for_tests(
    ) -> None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                DELETE FROM photos
            ;""",
        )

def get_photos_for_gallery_visualisation_for_tests(
    page: int | None = None
) -> Response:

    if page is None:
        return client.get("/photos")

    response = client.get(
        "/photos",
        params={
            "page": page
        }
    )

    return response

def get_user_by_id_for_tests(
        user_id: int
    ) -> dict[str, int | str | bool]:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT
                    id,
                    username,
                    email,
                    is_verified,
                    notifications_enabled
                FROM users
                WHERE id = %s
            ;""",
            (
                user_id,
            ))

            user: tuple[int, str, str, bool, bool] | None = cursor.fetchone()

    if user is None:
        return None

    return {
        "id": user[0],
        "username": user[1],
        "email": user[2],
        "is_verified": user[3],
        "notifications_enabled": user[4]
    }

def get_reset_token_for_tests(
        user_id: int
    ) -> str | None:

    with get_connection() as connection:
        with connection.cursor() as cursor:
            cursor.execute("""
                SELECT token
                FROM password_reset_tokens
                WHERE user_id = %s
            ;""",
            (
                user_id,
            ))
            result = cursor.fetchone()

    if result is None:
        return None

    return result[0]
