from app.database.connection import get_connection
from app.repositories.stickers import get_gallery_stickers
from app.schemas.stickers import GalleryStickersResponse


def show_stickers(
    ) -> list[GalleryStickersResponse]:

    with get_connection() as connection:
        stickers_to_show = get_gallery_stickers(
            connection
        )
        stickers = [
            GalleryStickersResponse(
                id=sticker[0],
                filename=sticker[1],
            )
            for sticker in stickers_to_show
        ]

        return stickers
    