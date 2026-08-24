from fastapi import HTTPException
from app.database.connection import get_connection
from app.repositories.comments import insert_comment, get_comments_by_photo_id, get_comment, delete_comment
from app.repositories.photos import get_photo
from app.schemas.photos import PhotoResponse
from app.schemas.comments import CommentResponse
from app.errors import PHOTO_NOT_FOUND, COMMENT_NOT_FOUND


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

def show_comments(
        photo_id: int
    ) -> list[CommentResponse]:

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

    with get_connection() as connection:
        comments_to_show = get_comments_by_photo_id(
            connection,
            photo_id
        )

    return [
        CommentResponse(
            id=comment[0],
            photo_id=comment[1],
            username=comment[2],
            content=comment[3],
            created_at=comment[4]
        )
        for comment in comments_to_show
    ]

def remove_comment(
        comment_id: int,
        user_id: int
    ) -> None:

    with get_connection() as connection:
        comment_to_remove = get_comment(connection, comment_id)

    if comment_to_remove is None:
        raise HTTPException(
            status_code=404,
            detail=COMMENT_NOT_FOUND
        )
    if comment_to_remove[1] != user_id:
        raise HTTPException(
            status_code=403,
            detail=COMMENT_NOT_FOUND
        )

    with get_connection() as connection:
        delete_comment(
            connection,
            comment_id
        )
