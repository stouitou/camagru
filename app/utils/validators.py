from email_validator import \
    EmailNotValidError, \
    validate_email
from app.errors import \
    EMAIL_BAD_FORMAT, \
    PASSWORD_BAD_FORMAT, \
    PASSWORD_BAD_LENGTH, \
    PASSWORD_NON_PRINTABLE_CHARACTER, \
    USERNAME_FORBIDDEN_CHARACTER, \
    USERNAME_FORBIDDEN_CHARACTER_AT_START_OR_END, \
    USERNAME_WRONG_LENGTH

def validate_user_username(
        value: str
    ) -> str:

    if len(value) < 2 \
        or len(value) > 50:
        raise ValueError(USERNAME_WRONG_LENGTH)

    for c in value:
        if not (c.isalnum() \
            or c == "-" \
            or c == "_"):
            raise ValueError(USERNAME_FORBIDDEN_CHARACTER)

    if (value[0] == '-' or value[0] == '_') \
        or (value[-1] == '-' or value[-1] == '_'):
        raise ValueError(USERNAME_FORBIDDEN_CHARACTER_AT_START_OR_END)

    return value

def validate_user_email(
        value: str
    ) -> str:

    try:
        validate_email(
            value,
            check_deliverability=False
        )

        return value.lower()

    except EmailNotValidError:
        raise ValueError(EMAIL_BAD_FORMAT)

def validate_user_password(
        value: str
    ) -> str:

    required_characters: dict[str, bool] = {
        "upper_case": False,
        "lower_case": False,
        "digit": False,
        "special": False
    }

    if len(value) < 8 \
        or len(value) > 255:
        raise ValueError(PASSWORD_BAD_LENGTH)

    if not value.isprintable():
        raise ValueError(PASSWORD_NON_PRINTABLE_CHARACTER)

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
            raise ValueError(PASSWORD_BAD_FORMAT)

    return value
