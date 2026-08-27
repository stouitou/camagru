from datetime import datetime
from pydantic import \
    BaseModel, \
    field_validator
from app.utils.validators import \
    validate_user_email, \
    validate_user_password, \
    validate_user_username


class   UserCreate(BaseModel):
    username: str
    email: str
    password: str

    @field_validator("username")
    @classmethod
    def validate_username(
            cls,
            value: str
        ) -> str:

        return validate_user_username(value)

    @field_validator("email")
    @classmethod
    def validate_email(
            cls,
            value: str
        ) -> str:

        return validate_user_email(value)

    @field_validator("password")
    @classmethod
    def validate_password(
            cls,
            value: str
        ) -> str:

        return validate_user_password(value)

class   UserUpdate(BaseModel):
    username: str | None = None
    email: str | None = None
    password: str | None = None

    @field_validator("username")
    @classmethod
    def validate_username(
            cls,
            value: str | None
        ) -> str | None:

        if value is None:
            return None

        return validate_user_username(value)

    @field_validator("email")
    @classmethod
    def validate_email(
            cls,
            value: str | None
        ) -> str | None:

        if value is None:
            return None

        return validate_user_email(value)

    @field_validator("password")
    @classmethod
    def validate_password(
            cls,
            value: str | None
        ) -> str | None:

        if value is None:
            return None

        return validate_user_password(value)

class   UserResponse(BaseModel):
    id: int
    username: str
    created_at: datetime

class   PublicUserResponse(BaseModel):
    username: str
