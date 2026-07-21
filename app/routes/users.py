from typing import Annotated
from fastapi import APIRouter, Depends
from app.schemas.users import UserCreate, UserResponse, PublicUserResponse
from app.services.users import find_user, create_user
from app.dependencies.authentication import get_current_user


router = APIRouter(prefix="/users")

@router.get("/me/")
def access_me(
        current_user: Annotated[UserResponse, Depends(get_current_user)]
    ) -> UserResponse:

    return current_user

@router.get("/{user_id}/")
def access_user(
        user_id: int
    ) -> PublicUserResponse:

    user = find_user(user_id)

    return PublicUserResponse(
        username=user.username
    )

@router.post("/")
def submit_user(
        user: UserCreate
    ) -> UserResponse | None:

    new_user = create_user(user)

    return new_user
