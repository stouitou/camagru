import json
from fastapi import HTTPException
from pydantic import TypeAdapter, ValidationError
from app.errors import INVALID_STICKERS
from app.schemas.stickers import EditedSticker


def parse_edited_stickers(
        stickers: str
    ) -> list[EditedSticker]:

    try:
        return TypeAdapter(
            list[EditedSticker]
        ).validate_json(stickers)

    except (json.JSONDecodeError, ValidationError):
        raise HTTPException(
            status_code=400,
            detail=INVALID_STICKERS
        )
