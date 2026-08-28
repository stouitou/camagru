from fastapi import HTTPException
import psycopg
from app.database.connection import get_connection
from app.errors import (
    PHOTO_NOT_FOUND,
    LIKE_ALREADY_EXISTS,
    LIKE_NOT_FOUND
)
from app.repositories.likes import (
    insert_like,
    get_like,
    delete_like
)
from app.repositories.photos import get_photo
from app.schemas.photos import PhotoResponse


def add_like(
        user_id: int,
        photo_id: int
    ) -> PhotoResponse:

    try:
        with get_connection() as connection:
            photo = get_photo(
                connection,
                photo_id
            )
            if photo is None:
                raise HTTPException(
                    status_code=404,
                    detail=PHOTO_NOT_FOUND
                )

            insert_like(
                connection,
                user_id,
                photo_id
            )

            return PhotoResponse(
                id=photo["id"],
                user_id=photo["user_id"],
                filename=photo["filename"],
                created_at=photo["created_at"],
            )

    except psycopg.errors.UniqueViolation:
        raise HTTPException(
            status_code=409,
            detail=LIKE_ALREADY_EXISTS
        )

def remove_like(
        user_id: int,
        photo_id: int
    ) -> None:

    with get_connection() as connection:
        photo = get_photo(
            connection,
            photo_id
        )
        if photo is None:
            raise HTTPException(
                status_code=404,
                detail=PHOTO_NOT_FOUND
            )

        like = get_like(
            connection,
            user_id,
            photo_id
        )
        if like is None:
            raise HTTPException(
                status_code=404,
                detail=LIKE_NOT_FOUND
            )

        delete_like(
            connection,
            like
        )
