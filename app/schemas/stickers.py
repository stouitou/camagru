from pathlib import Path
from pydantic import BaseModel


class   Position(BaseModel):
    x: int
    y: int

class   Size(BaseModel):
    width: int
    height: int

class   GalleryStickersResponse(BaseModel):
    id: int
    filename: str

class   EditedSticker(BaseModel):
    id: int
    position: Position
    size: Size

class   StickerToCompose(BaseModel):
    file_path: Path
    position: Position
    size: Size
