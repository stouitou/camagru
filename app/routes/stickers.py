from fastapi import APIRouter
from app.schemas.stickers import GalleryStickersResponse
from app.services.stickers import show_stickers


router = APIRouter(prefix="/stickers")

@router.get("")
def display_stickers(
    ) -> list[GalleryStickersResponse]:

    return show_stickers()
