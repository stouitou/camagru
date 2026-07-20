from passlib.hash import pbkdf2_sha256


def hash_password(password: str) -> str:

    return pbkdf2_sha256.hash(password)

def verify_password(given_password: str, stored_password_hash: str) -> bool:

    return pbkdf2_sha256.verify(given_password, stored_password_hash)
