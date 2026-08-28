from fastapi import HTTPException
from PIL import \
    Image, \
    UnidentifiedImageError
import os
from tempfile import SpooledTemporaryFile
from app.config import \
    PHOTO_MAX_SIZE, \
    PHOTO_MAX_WIDTH, \
    PHOTO_MAX_HEIGHT
from app.errors import \
    CORRUPTED_FILE, \
    FILE_TOO_BIG, \
    WRONG_FILE_FORMAT
from app.schemas.stickers import StickerToCompose


def validate_photo(
        temporary_file: SpooledTemporaryFile
    ) -> Image.Image:

    temporary_file.seek(0, os.SEEK_END)
    img_size = temporary_file.tell()

    if img_size > PHOTO_MAX_SIZE:
        raise HTTPException(
            status_code=400,
            detail=FILE_TOO_BIG
        )

    temporary_file.seek(0)

    try:
        img = Image.open(temporary_file)

        if img.height > PHOTO_MAX_HEIGHT or img.width > PHOTO_MAX_WIDTH:
            img.close()
            raise HTTPException(
                status_code=400,
                detail=FILE_TOO_BIG
            )

        if img.format not in ["JPEG", "PNG"]:
            img.close()
            raise HTTPException(
                status_code=400,
                detail=WRONG_FILE_FORMAT
            )

        try:
            img.load()
        except OSError:
            img.close()
            raise HTTPException(
                status_code=400,
                detail=CORRUPTED_FILE
            )

        return img

    except UnidentifiedImageError:
        raise HTTPException(
            status_code=400,
            detail=WRONG_FILE_FORMAT
        )

def create_photo(
        img: Image.Image,
        stickers: list[StickerToCompose],
) -> Image.Image:

    for sticker in stickers:
        layer = Image.open(f"{sticker.file_path}")
        layer = layer.resize((sticker.size.width, sticker.size.height))
        img.paste(
            layer,
            (sticker.position.x, sticker.position.y),
            layer
        )

    return img
