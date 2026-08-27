from fastapi import \
    APIRouter, \
    Depends
from typing import Annotated
from app.dependencies.authentication import get_current_user
from app.schemas.notifications import NotificationPreference
from app.schemas.users import \
    PublicUserResponse, \
    UserCreate, \
    UserResponse, \
    UserUpdate
from app.services.notifications import update_notifications_preference
from app.services.users import \
    create_user, \
    find_user, \
    remove_user, \
    update_user


router = APIRouter(prefix="/users")

@router.post("")
def submit_user(
        user: UserCreate
    ) -> UserResponse:

    new_user: UserResponse = create_user(user)

    return new_user

@router.get("/me")
def access_me(
        current_user: Annotated[UserResponse, Depends(get_current_user)]
    ) -> UserResponse:

    return current_user

@router.get("/{user_id}")
def access_user(
        user_id: int
    ) -> PublicUserResponse:

    user = find_user(user_id)

    return PublicUserResponse(
        username=user.username
    )

@router.patch("/me")
def update_profile(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        user_new_information: UserUpdate
    ) -> UserResponse:

    user: UserResponse = update_user(
        current_user.id,
        user_new_information
    )

    return user

@router.patch("/me/notifications")
def update_notifications(
        current_user: Annotated[UserResponse, Depends(get_current_user)],
        preference: NotificationPreference
    ) -> None:

    update_notifications_preference(
        current_user.id,
        preference.enabled
    )

@router.delete("/me")
def delete_account(
        current_user: Annotated[UserResponse, Depends(get_current_user)]
    ) -> dict[str, str]:

    remove_user(current_user.id)

    return {
        "message": "Account deleted."
    }
