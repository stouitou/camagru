import secrets


def generate_verification_token(
    ) -> str:

    return secrets.token_urlsafe(32)

def generate_password_reset_token(
    ) -> str:

    return secrets.token_urlsafe(32)
