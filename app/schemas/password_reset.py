from pydantic import \
    BaseModel, \
    field_validator
from app.utils.validators import validate_user_password


class   PasswordReset(BaseModel):
    password: str

    @field_validator("password")
    @classmethod
    def validate_password(
            cls,
            value: str
        ) -> str:

        return validate_user_password(value)
