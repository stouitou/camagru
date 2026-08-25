import smtplib
from email.message import EmailMessage
from app.config import SMTP_HOST, SMTP_PORT,  SMTP_FROM, SMTP_USERNAME, SMTP_PASSWORD, APP_URL


def send_account_verification_notification(
        recipient: str,
        token: str
    ) -> None:

    message = EmailMessage()

    message["Subject"] = "Account needs to be verified"
    message["From"] = SMTP_FROM
    message["To"] = recipient

    message.set_content(
        f"Welcome On Camagru!\n\n\
Click here to verify your account:\n\n\
{APP_URL}/users?token={token}"
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(SMTP_USERNAME, SMTP_PASSWORD)
        smtp.send_message(message)

def send_comment_notification(
        recipient: str,
        username: str
    ) -> None:

    message = EmailMessage()

    message["Subject"] = "New comment on your photo"
    message["From"] = SMTP_FROM
    message["To"] = recipient

    message.set_content(
        f"{username} commented on your photo."
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(SMTP_USERNAME, SMTP_PASSWORD)
        smtp.send_message(message)

def send_password_reset_notification(
        recipient: str,
        token: str
    ) -> None:

    message = EmailMessage()

    message["Subject"] = "Password reset"
    message["From"] = SMTP_FROM
    message["To"] = recipient

    message.set_content(
        f"Someone requested a password reset.\n\n\
Click here to choose a new password:\n\n\
{APP_URL}/auth/password-reset/confirm?token={token}"
    )

    with smtplib.SMTP(SMTP_HOST, SMTP_PORT) as smtp:
        smtp.starttls()
        smtp.login(SMTP_USERNAME, SMTP_PASSWORD)
        smtp.send_message(message)
