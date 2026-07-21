from typing import Annotated
from passlib.hash import pbkdf2_sha256
from datetime import datetime, timedelta, timezone
import jwt
from jwt.exceptions import InvalidTokenError
import app.config as config


def hash_password(
        password: str
    ) -> str:

    return pbkdf2_sha256.hash(password)

def verify_password(
        given_password: str,
        stored_password_hash: str
    ) -> bool:

    return pbkdf2_sha256.verify(
        given_password,
        stored_password_hash
    )

def create_access_token(
        payload: dict[str, str | int | datetime]
    ) -> str:

    to_encode = payload.copy()
    expire = datetime.now(timezone.utc) + timedelta(minutes=int(config.JWT_ACCESS_TOKEN_EXPIRE_MINUTES))
    to_encode.update({ "exp": expire })

    return jwt.encode(
        to_encode,
        config.JWT_SECRET_KEY,
        algorithm=config.JWT_ALGORITHM
    )

def decode_access_token(
        token: str
    ) -> int | None:

    try:
        payload: dict[str, str] = jwt.decode(
            token,
            config.JWT_SECRET_KEY,
            algorithms=[config.JWT_ALGORITHM]
        )
        user_id = payload["sub"]

        return int(user_id)

    except (InvalidTokenError, KeyError, ValueError):
        return None
