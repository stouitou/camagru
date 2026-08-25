from app.database.connection import get_connection
from app.repositories.notifications import update_notifications_preference_status


def update_notifications_preference(
        user_id: int,
        enabled: bool
    ) -> None:

    with get_connection() as connection:
        update_notifications_preference_status(
            connection,
            user_id,
            enabled
        )
