from fastapi import HTTPException
from app.database.connection import get_connection
from app.errors import (
    COMMENT_NOT_FOUND,
    PHOTO_NOT_FOUND
)
from app.repositories.notifications import get_notifications_preference_status
from app.repositories.comments import (
    delete_comment,
    get_comments_by_photo_id,
    get_comment,
    insert_comment,
)
from app.repositories.photos import get_photo
from app.repositories.users import (
    get_email_by_user_id,
    get_username_by_user_id
)
from app.schemas.photos import PhotoResponse
from app.schemas.comments import CommentResponse
from app.utils.email import send_comment_notification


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

        if get_notifications_preference_status(connection, photo["user_id"]):
            recipient_email = get_email_by_user_id(connection, photo["user_id"])
            comment_sender_username = get_username_by_user_id(connection, user_id)
            send_comment_notification(recipient_email, comment_sender_username)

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

        delete_comment(
            connection,
            comment_id
        )
