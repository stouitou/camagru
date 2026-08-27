from contextlib import contextmanager
import psycopg
from typing import Generator
from app.config import \
    POSTGRES_DB, \
    POSTGRES_HOST, \
    POSTGRES_PASSWORD, \
    POSTGRES_USER


@contextmanager
def get_connection(
    ) -> Generator[psycopg.Connection, None, None]:

    with psycopg.connect(
        host=POSTGRES_HOST,
        dbname=POSTGRES_DB,
        user=POSTGRES_USER,
        password=POSTGRES_PASSWORD
    ) as connection:

        yield connection
