from typing import Annotated
from fastapi import APIRouter, Depends, UploadFile, Query
from app.schemas.users import UserResponse
from app.schemas.photos import PhotoResponse, GalleryPhotoResponse
from app.schemas.comments import CommentCreate, CommentResponse
from app.services.photos import publish_photo, show_photos, remove_photo
from app.services.likes import add_like, remove_like
from app.services.comments import add_comment, show_comments
from app.dependencies.authentication import get_current_user


router = APIRouter(prefix="/photos")

@router.post("/{photo_id}/like")
def like_a_photo(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        photo_id: int
    ) -> PhotoResponse:

    liked_photo = add_like(
        current_user.id,
        photo_id
    )

    return liked_photo

@router.delete("/like")
def cancel_like_of_a_photo(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        photo_id: int
    ) -> None:

    remove_like(
        current_user.id,
        photo_id
    )

@ router.get("/{photo_id}/comments")
def display_comments_of_a_photo(
        photo_id: int,
    ) -> list[CommentResponse]:

    return show_comments(photo_id)

@router.post("/{photo_id}/comments")
def comment_a_photo(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        photo_id: int,
        comment: CommentCreate
    ) -> PhotoResponse:

    commented_photo = add_comment(
        current_user.id,
        photo_id,
        comment.content
    )

    return commented_photo

@router.get("")
def display_photos(
        page: int = Query(1, ge=1)
    ) -> list[GalleryPhotoResponse]:

    return show_photos(page)

@router.post("")
def submit_photo(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        file: UploadFile
    ) -> PhotoResponse | None:

    new_photo = publish_photo(
        current_user.id,
        file.file
    )

    return new_photo

@router.delete("/{photo_id}")
def delete_photo(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        photo_id: int
    ) -> None:


    remove_photo(
        photo_id,
        current_user.id
    )
