from email_validator import validate_email, EmailNotValidError
from app.errors import \
    USERNAME_WRONG_LENGTH, \
    USERNAME_FORBIDDEN_CHARACTER

def validate_user_username(value: str) -> str:

    if len(value) < 2 or len(value) > 50:
        raise ValueError(USERNAME_WRONG_LENGTH)
    for c in value:
        if not (c.isalnum() or c == "-" or c == "_"):
            raise ValueError(USERNAME_FORBIDDEN_CHARACTER)
    if (value[0] == '-' or value[0] == '_') \
        or (value[-1] == '-' or value[-1] == '_'):
        raise ValueError("Username cannot start or end with \"-\" or \"_\".")

    return value

def validate_user_email(value: str) -> str:

    try:
        validate_email(value, check_deliverability=False)

        return value.lower()

    except EmailNotValidError:
        raise ValueError("Bad email format.")

def validate_user_password(value: str) -> str:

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
