from fastapi import (
    APIRouter,
    Depends
)
from typing import Annotated
from app.dependencies.authentication import get_current_user
from app.schemas.users import UserResponse
from app.services.comments import remove_comment


router = APIRouter()

@router.delete("/comments/{comment_id}")
def delete_comment_from_a_photo(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        comment_id: int
    ) -> None:

    remove_comment(
        comment_id,
        current_user.id
    )
