from fastapi import HTTPException
from app.database.connection import get_connection
from app.repositories.comments import insert_comment
from app.repositories.photos import get_photo
from app.schemas.photos import PhotoResponse
from app.errors import PHOTO_NOT_FOUND


def add_comment(
        user_id: int,
        photo_id: int,
        content: str
    ) -> PhotoResponse:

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

        if content == "" or content.isspace():
            raise HTTPException(
                status_code=400,
            )

        insert_comment(
            connection,
            user_id,
            photo_id,
            content
        )

        return PhotoResponse(
            id=photo["id"],
            user_id=photo["user_id"],
            filename=photo["filename"],
            created_at=photo["created_at"],
        )
