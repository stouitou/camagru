from app.database.connection import get_connection
from app.repositories.version import fetch_version


def get_database_version(
    ) -> str:

    with get_connection() as connection:
        version = fetch_version(connection)

    return version
