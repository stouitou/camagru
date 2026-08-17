from typing import Annotated
from fastapi import APIRouter, Depends, UploadFile, Query
from app.schemas.users import UserResponse
from app.schemas.photos import PhotoResponse, GalleryPhotoResponse
from app.services.photos import publish_photo, show_photos
from app.dependencies.authentication import get_current_user


router = APIRouter(prefix="/photos")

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

@router.get("")
def display_photos(
        page: int = Query(1, ge=1)
    ) -> list[GalleryPhotoResponse]:

    return show_photos(page)
