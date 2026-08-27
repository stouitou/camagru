from fastapi import \
    Depends, \
    HTTPException
from fastapi.security import OAuth2PasswordBearer
from typing import Annotated
from app.errors import CREDENTIALS_INVALID
from app.schemas.users import UserResponse
from app.services.users import find_user
from app.utils.security import decode_access_token


oauth2_scheme = OAuth2PasswordBearer(tokenUrl="/auth/login")

def get_current_user(
        token: Annotated[str, Depends(oauth2_scheme)]
    ) -> UserResponse:

    user_id: int | None = decode_access_token(token)
    if user_id is None:
        raise HTTPException(
            status_code=401,
            detail=CREDENTIALS_INVALID
        )

    return find_user(user_id)
