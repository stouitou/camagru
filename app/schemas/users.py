from pydantic import BaseModel, field_validator
from email_validator import validate_email, EmailNotValidError
from datetime import datetime


class   UserCreate(BaseModel):
    username: str
    email: str
    password: str

    @field_validator("username")
    @classmethod
    def validate_username(cls, value: str) -> str:

        if len(value) < 2 or len(value) > 50:
            raise ValueError("Username must be between 2 and 50 characters long.")
        for c in value:
            if not (c.isalnum() or c == "-" or c == "_"):
                raise ValueError("Username may only contain letters, digits, \"-\" and \"_\".")
        if (value[0] == '-' or value[0] == '_') \
            or (value[-1] == '-' or value[-1] == '_'):
            raise ValueError("Username cannot start or end with \"-\" or \"_\".")

        return value

    @field_validator("email")
    @classmethod
    def validate_email(cls, value: str) -> str:

        try:
            validate_email(value, check_deliverability=False)

            return value.lower()

        except EmailNotValidError:
            raise ValueError("Bad email format.")

    @field_validator("password")
    @classmethod
    def validate_password(cls, value: str) -> str:

        required_characters: dict[str, bool] = {
            "upper_case": False,
            "lower_case": False,
            "digit": False,
            "special": False
        }
        if len(value) < 8 or len(value) > 255:
            raise ValueError("Password must be between 8 and 255 characters long.")
        if not value.isprintable():
            raise ValueError("Password can only contain printable characters.")
        for c in value:
            if c.isupper():
                required_characters["upper_case"] = True
            elif c.islower():
                required_characters["lower_case"] = True
            elif c.isdigit():
                required_characters["digit"] = True
            else:
                required_characters["special"] = True
        for values in required_characters.values():
            if not values:
                raise ValueError(
                    "Password must contain at least one lowercase letter, one uppercase letter, one digit, and one special character."
                )

        return value

class   UserResponse(BaseModel):
    id: int
    username: str
    created_at: datetime

class   PublicUserResponse(BaseModel):
    username: str
