import psycopg
from fastapi import HTTPException
import uuid
from PIL import Image, UnidentifiedImageError
from pathlib import Path
import os
from tempfile import SpooledTemporaryFile
from app.config import PHOTO_MAX_SIZE, PHOTO_MAX_WIDTH, PHOTO_MAX_HEIGHT, UPLOADED_PHOTO_DIR
from app.errors import FILE_TOO_BIG, WRONG_FILE_FORMAT, CORRUPTED_FILE, PHOTO_ERROR, PHOTO_NOT_FOUND
from app.database.connection import get_connection
from app.repositories.photos import insert_photo, get_gallery_photos, get_photo, delete_photo_from_database
from app.repositories.comments import get_comments_by_photo_id
from app.schemas.photos import PhotoResponse, GalleryPhotoResponse
from app.schemas.comments import CommentResponse


def publish_photo(
        user_id: int,
        temporary_file: SpooledTemporaryFile
    ) -> PhotoResponse | None:

    temporary_file.seek(0, os.SEEK_END)
    img_size = temporary_file.tell()
    if img_size > PHOTO_MAX_SIZE:
        raise HTTPException(
            status_code=400,
            detail=FILE_TOO_BIG
        )
    temporary_file.seek(0)

    try:
        with Image.open(temporary_file) as img:
            if img.height > PHOTO_MAX_HEIGHT or img.width > PHOTO_MAX_WIDTH:
                raise HTTPException(
                    status_code=400,
                    detail=FILE_TOO_BIG
                )
            img_format = img.format
            if not img_format in ["JPEG", "PNG"]:
                raise HTTPException(
                    status_code=400,
                    detail=WRONG_FILE_FORMAT
                )

            try:
                img.load()

            except OSError:
                raise HTTPException(
                    status_code=400,
                    detail=CORRUPTED_FILE
                )

            try:
                filename = uuid.uuid4().hex + ".png"
                target = Path(UPLOADED_PHOTO_DIR) / filename
                img.save(target, "PNG")

            except OSError:
                if target.exists():
                    target.unlink()
                raise

    except UnidentifiedImageError:
        raise HTTPException(
            status_code=400,
            detail=WRONG_FILE_FORMAT
        )

    try:
        with get_connection() as connection:
            photo_published = insert_photo(
                connection,
                user_id,
                filename
            )
            if photo_published is None:
                target.unlink()
                return None

        return PhotoResponse(
            id=photo_published["id"],
            user_id=photo_published["user_id"],
            filename=photo_published["filename"],
            created_at=photo_published["created_at"],
        )

    except psycopg.Error:
        if target.exists():
            target.unlink()
        raise HTTPException(
            status_code=500,
            detail=PHOTO_ERROR
        )

def show_photos(
        page: int
    ) -> list[GalleryPhotoResponse]:

    with get_connection() as connection:
        photos_to_show = get_gallery_photos(
            connection,
            page
        )
        photos = []
        for photo in photos_to_show:
            comments_to_show = get_comments_by_photo_id(
                connection,
                photo[0]
            )
            comments = [
                CommentResponse(
                    id=comment[0],
                    photo_id=comment[1],
                    username=comment[2],
                    content=comment[3],
                    created_at=comment[4]
                )
                for comment in comments_to_show
            ]
            photos.append(
                GalleryPhotoResponse(
                    id=photo[0],
                    username=photo[1],
                    filename=photo[2],
                    created_at=photo[3],
                    likes=photo[4],
                    comments=comments
                )
            )

        return photos

def remove_photo(
        photo_id: int,
        user_id: int
    ) -> None:

    with get_connection() as connection:
        photo_to_remove = get_photo(connection, photo_id)

    if photo_to_remove is None:
        raise HTTPException(
            status_code=404,
            detail=PHOTO_NOT_FOUND
        )
    if photo_to_remove["user_id"] != user_id:
        raise HTTPException(
            status_code=403,
            detail=PHOTO_NOT_FOUND
        )

    target = Path(UPLOADED_PHOTO_DIR) / photo_to_remove["filename"]
    target.unlink()

    with get_connection() as connection:
        delete_photo_from_database(connection, photo_id)
