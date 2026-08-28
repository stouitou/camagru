from fastapi import HTTPException
from pathlib import Path
from tempfile import SpooledTemporaryFile
import psycopg
import uuid
from app.config import (
    STICKERS_DIR,
    UPLOADED_PHOTO_DIR
)
from app.database.connection import get_connection
from app.errors import (
    PHOTO_ERROR,
    PHOTO_NOT_FOUND,
    STICKER_NOT_FOUND,
    STICKERS_REQUIRED
)
from app.repositories.comments import get_comments_by_photo_id
from app.repositories.photos import (
    delete_photo_from_database,
    get_gallery_photos,
    get_photo,
    insert_photo
)
from app.repositories.stickers import get_sticker_filename
from app.schemas.comments import CommentResponse
from app.schemas.photos import (
    GalleryPhotoResponse,
    PhotoResponse
)
from app.schemas.stickers import (
    EditedSticker,
    StickerToCompose
)
from app.utils.image import (
    create_photo,
    validate_photo
)


def prepare_stickers(
        stickers: list[EditedSticker]
    ) -> list[StickerToCompose]:

    with get_connection() as connection:
        stickers_to_compose = []

        for sticker in stickers:
            filename = get_sticker_filename(
                connection,
                sticker.id
            )

            if filename is None:
                raise HTTPException(
                    status_code=404,
                    detail=STICKER_NOT_FOUND
                )

            stickers_to_compose.append(
                StickerToCompose(
                    file_path=Path(STICKERS_DIR) / filename,
                    position=sticker.position,
                    size=sticker.size
                )
            )

        return stickers_to_compose

def publish_photo(
        user_id: int,
        temporary_file: SpooledTemporaryFile,
        stickers: list[EditedSticker]
    ) -> PhotoResponse | None:

    # if not stickers:
    #     raise HTTPException(
    #         status_code=400,
    #         detail=STICKERS_REQUIRED
    #     )
    img = validate_photo(temporary_file)
    stickers_to_compose = prepare_stickers(stickers)

    filename = uuid.uuid4().hex + ".png"
    target = Path(UPLOADED_PHOTO_DIR) / filename

    try:
        photo = create_photo(
            img,
            stickers_to_compose
        )
        photo.save(target, "PNG")

    except OSError:
        if target.exists():
            target.unlink()
        raise

    finally:
        img.close()

    try:
        with get_connection() as connection:
            photo_published = insert_photo(
                connection,
                user_id,
                filename
            )

            if photo_published is None:
                if target.exists():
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
    if target.exists():
        target.unlink()

    with get_connection() as connection:
        delete_photo_from_database(connection, photo_id)
