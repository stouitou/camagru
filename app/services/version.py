from app.database.connection import get_connection
from app.repositories.version import get_version


def get_database_version(
    ) -> str:

    with get_connection() as connection:
        return get_version(connection)
