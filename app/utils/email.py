import smtplib
from email.message import EmailMessage
from app.config import SMTP_HOST, SMTP_PORT,  SMTP_FROM, SMTP_USERNAME, SMTP_PASSWORD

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
