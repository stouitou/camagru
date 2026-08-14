import psycopg
from fastapi import HTTPException
import uuid
from PIL import Image, UnidentifiedImageError
from pathlib import Path
from tempfile import SpooledTemporaryFile
from app.errors import FILE_TOO_BIG, WRONG_FILE_FORMAT, CORRUPTED_FILE
from app.database.connection import get_connection
from app.repositories.photos import insert_photo
from app.schemas.photos import PhotoResponse


def publish_photo(
        user_id: int,
        temporary_file: SpooledTemporaryFile
    ) -> PhotoResponse | None:

    filename = uuid.uuid4().hex + ".png"
    target = Path("app/static/upload") / filename

    temporary_file.read()
    img_size = temporary_file.tell()
    if img_size > 5000000:
        raise HTTPException(
            status_code=400,
            detail=FILE_TOO_BIG
        )
    temporary_file.seek(0)

    try:
        with Image.open(temporary_file) as img:
            if img.height > 768 or img.width > 1024:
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
        raise
